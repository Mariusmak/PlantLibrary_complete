# ADMIN-UX — what an administrator needs, and the pages

Session ADMIN-UX, 2026-12-24, for the operator's order of about 23:15 ("an admin section, e.g. as dashboard").
This file is one of three: `PROPOSAL.md` (ADMIN-LEAD) decides and plans; `areas/server.md` (ADMIN-SERVER) says how
the Server delivers it; this file says what the administrator and the user see and do.

Read at superproject `db69410`; working trees: Server `fae6bbf`, SharedContracts `3cf15ea` (its gitlink is
`1a475b8`), Dashboard `45e3051`, PyApp `1f47bad` (gitlink `60ae11d`), AndroidApp `e5e71ca`, Workspace `4d63c08`.
Design Configuration `1.23.1`. Nothing was built, started or changed.

Marks: **◆** changes product behaviour, security, privacy or a contract; the operator can veto it.
"[S]" marks a thing the page needs from the Server that does not exist today (section 11 lists them).

Contents: 1 what stands already · 2 choices · 3 research · 4 the work · 5 the section · 6 the pages ·
7 dangerous acts · 8 for the user · 9 what the design system lacks · 10 what a web page cannot do ·
11 what the pages need from the Server · 12 order of building, as the pages see it · 13 where this file and
`areas/server.md` differ.

## 1. What stands already

Read at the source. None of it is planned a second time here.

| What | Where | What it means for the admin section |
|---|---|---|
| No administrator exists | `deploy/household/realm-plantlibrary.json` has no role; `app/api/deps.py` knows garden roles only | The role is new. Today "admin" is whoever holds the Keycloak admin password from `.env` |
| A user is `oidc_subject`, `email`, `display_name` | `app/db/models/user.py` | No state, no quota, no last seen, no role on the user. Email and name are copied once at first sign-in and never refreshed (`docs/guide/SV-AUTH-01_auth_design.md` line 32): a change in Keycloak does not arrive |
| A device has `last_seen_at`, and nothing writes it | `app/db/models/garden.py` line 74; no write in `app/` | Product gap `P-8` of the Dashboard's information model ("no device list in V1") is still open. "Last online" needs it closed first |
| A photo has `file_size_bytes` | `app/db/models/media.py` | Space per garden can be summed. A photo has no uploader, so space per *uploading* user cannot |
| The Server checks a token by itself | `SV-AUTH-01`: bearer tokens by key set, kept five minutes; the browser session is the Server's own cookie, 12 hours, ended only by its own sign-out | **Disabling a user in Keycloak does not lock them out of PlantLibrary at once.** A browser stays in for up to 12 hours, an app until its token runs out. This decides choice UX-7 |
| Registration is off, password reset is off, no mail | realm file lines 5 and 8; `SETUP_GUIDE.md` section 6: members are added in Keycloak's console | A household admin works in Keycloak's console today, with the bootstrap password |
| Health and metrics | `GET /health`, `/health/ready` (database revision against the code), `/metrics` (kept private by Caddy) | The Server page starts from these |
| Backup and restore are host scripts | `deploy/backup/backup.sh`, `restore.sh`; guide section 8 | The web page can only report them. Settings says so today: "Backup and restore run on the server." (`MS-20`) |
| "Admin review" is a page already | `PG-10`, `/admin-review`: conflicts, stale data, broken pictures, failed jobs of **one garden**, for its members | A name collision. See UX-1 |
| Members of a garden: list, add by e-mail, change role, remove; a user created on the first valid token | runbook line `SV2-P01`, contract `SC2-P03`, web `WD2-P02` (slice `F5-S5`) | Sharing is planned there, and by FEAT-PL-ORDER point 8 (which changes "add by e-mail" to an invitation link). Not designed again here. The admin pages only *count* members |
| Self-registration; several gardens, shared and switched | FEAT-PL-ORDER points 8 and 9 (`features_2026-12-24/PL-order/DESIGN.md`, which appeared at 23:33 and was read then: point 8 several gardens, point 9 accounts) | Built on, not designed again. What it fixes for these pages: three ways in (`invitation`, the default; `approval`; `open`) and the switch `owners_may_invite_new_people`; an invitation is a **link that names no person**, one use, 7 days, from a garden's owner or from the administrator; the account is made on the product's own page `/join`; no mail and no confirmation of an address; a forgotten password is a **one-time reset link** made by the administrator (`/reset`, 24 hours); "Close my account" with 30 days; a garden may have several owners, and its last owner can neither leave nor be lowered. It leaves to the admin area: the administrator's invitation, the list of waiting accounts, the switch. They are in 6.2 |
| Phone width on the web: sidebar as a drawer, tables as cards | `WD2-P03` (slice `F5-S6`), wave 4, after a design step | The admin's bad day happens on a phone browser. See UX-17: two admin pages must not wait for it |
| CSV of the loaded lists | `WD1-P04` (slice `F5-S3`) | The users and activity tables reuse that pattern |
| The household Caddy serves the web app with a content security policy | `SV1-P04` (slice `F6-S1`, `WD-10`) | Done in the tree. A static help page for "the server does not answer" can ride on it (section 10) |
| Pictures in the object store: own photos, reference pictures, thumbnails in three widths, plan backgrounds | `R-5`, `R-6`, `SV1-P05`, `SVGP2-P01` | These are the kinds of space on the Storage page |
| The frost warning's job | `R-22`, `SV2-P03` | One more line on the Server page when it is built |
| Settings on the web shows no device list, no storage, no server version | `PageContract_Settings.md` (web) assertions 6 and 9 | Section 8 amends that contract: a device list and "your space" come to Settings |
| HTTPS on the phone stays strict | `R-9` | A phone that does not trust the certificate never reaches the Server. No admin page can see it (section 10) |
| **"The host looks after itself"**: a backup service in the compose with a status file, a weekly restore check, `GET /host/status`, `last_seen_at` written, a page "Host" in Settings, one backup line in every member's Settings, no version check | FEAT-PL-IDEAS feature `N6`, slices `N6-S1` to `N6-S4`, choices `PI-18` to `PI-20` (`features_2026-12-24/PL-ideas/FEATURES.md` line 335) | **The same ground, planned a few minutes earlier.** Taken over, not planned twice: N6's page "Host" *is* this proposal's page **Server** (6.7), inside Administration instead of Settings; its backup status file feeds the overview's backup line; its members' line stands in section 8. One conflict, for the lead: `PI-19` names host admins by e-mail in the Server's environment and wants no Keycloak role; UX-4 wants a named account with a role. The pages work with either; with `PI-19` the act "Make administrator" falls away and the page says "Administrators are named in the server's `.env` file" |

Two things should come **earlier**:

- **`last_seen_at` is written** (`P-8`; in `N6-S3`). ADMIN-LEAD found that sync carries no device id today, so it is
  more than one line; `areas/server.md` says how. Every week it waits is a week of history the admin pages lack.
- **`N6-S1`, the backup service with its status file.** Without it the overview's most important line reads "Backup:
  not known".

## 2. Choices

Each is the option I recommend, with its reason. The lead may overrule any of them in `PROPOSAL.md`.

| Id | Choice | Reason |
|---|---|---|
| UX-1 ◆ | The section is called **Administration**, lives under `/admin` in the Dashboard, and has its own navigation inside the same shell. Gardeners who are administrators get one entry in their sidebar. "Admin review" is renamed **Review** (route kept, `/admin-review` still opens it) | Two entries that start with "Admin" side by side mislead; the old one is about a garden's data, the new one about the server and its people |
| UX-2 ◆ | **The web is the only place for administration.** No admin section in the desktop app or on the phone. What a web page cannot do (section 10) needs the server's own machine, so it becomes a host command, not a desktop feature | The desktop app talks to the same API as the browser and has no more reach. One place to build, test and secure. The phone and desktop get only what a *user* must see (section 8) |
| UX-3 ◆ | **Numbers, never content.** An administrator sees accounts, devices, times, counts and sizes. Never plant names, notes, places or photos of a garden they are not a member of. No "sign in as this user". A garden's name is shown, because gardens cannot be told apart without it. The Administration says once, plainly, that whoever runs the machine can technically reach everything on it | The Immich rule. It keeps a server with strangers on it acceptable, and it costs a household nothing: they are members of each other's gardens anyway |
| UX-4 ◆ | An administrator is a **named account with a role**, never a shared password. A separate admin account is recommended above some ten users and not forced. The last administrator cannot be blocked, removed or lose the role. A dangerous act asks for a fresh sign-in (older than ten minutes: sign in again) | Vaultwarden's one shared token gives no names in a log and no second factor. An account can have Keycloak's passkey or one-time code |
| UX-5 ◆ | **"Last seen"** is the newest authenticated request of any of the user's devices, kept per device, shown as "2 hours ago" with the exact time on demand. "Last sync" of a device is shown beside it, apart. PlantLibrary's own pages store and show **no IP address** | The complaint heard most (Home Assistant, Immich, Keycloak) is a missing or undefined "last active"; Nextcloud's ignored syncing clients. IP addresses add little in a household and are personal data; Keycloak has them for the rare case |
| UX-6 ◆ | **Every byte stands in exactly one row.** A garden's space counts to its owner. Reference pictures of species belong to nobody and are one row, "Shared". A **quota stops new photos only**: plants, tasks and notes always sync | Parts must sum to the whole (`Pattern_screen_anatomy` rule 7). Refusing records would break offline-first and strand changes on a phone |
| UX-7 ◆ | **Block is one act** that disables the Keycloak account, ends its sessions and makes the Server refuse the account at once. The same for "sign out everywhere" and for one device | Proved at the source (section 1): Keycloak alone leaves a browser in for up to 12 hours. A link to Keycloak is not good enough for a lost phone |
| UX-8 ◆ | **Leaving has a waiting time.** Removing an account closes it at once and removes its data after 30 days (the number of `areas/server.md` and of PL-order; I had 14); until then it can be restored. It is refused while the user is the only owner of a garden that has other members. "Remove now" exists for an account already waiting, with the e-mail typed. The dialog says that backups keep the data until they rotate | Immich's and Mastodon's pattern; Nextcloud's and Jellyfin's immediate delete is what users regret. Forgejo and GitLab refuse while shared things have no other owner |
| UX-9 ◆ | **Only the user downloads their own data.** The administrator sees that an export exists, its size and state, and cannot open it | It follows from UX-3. An export an admin can fetch is "sign in as this user" by another door |
| UX-10 ◆ | Name, e-mail, password and second factor are **Keycloak's**. The admin pages show them read-only with "Managed in the sign-in service". Two acts on them are in the page all the same: **a reset link** for a forgotten password (PL-order point 9: one use, 24 hours, the person sets the new password themselves), and **taking a lost second factor away**. A user changes their own password in Keycloak's account pages | Grafana's "Synced via …" pattern. I first wanted links to Keycloak's console only; `areas/server.md` 7.1 closes that console to the outside (it is published today), so a link would work at home only, and without mail there is no other way to help from elsewhere. `server.md` 6.2 offers a temporary password shown once instead; I take PL-order's link: the administrator never sees a password, and the old one keeps working until the link is used, so a false request locks nobody out. Mealie does the same |
| UX-11 ◆ | **Notices**: one kind from the administrator to everybody (a banner on web, desktop and phone), and automatic ones to one user (space nearly full, signed out by the administrator, removal scheduled, export ready). No free chat. A user is told of every administrator's act on their account | An admin of a household walks to the kitchen; an admin of 300 needs one line everyone sees. Telling the user what was done to their account is the counterweight to UX-3's power |
| UX-12 | The overview has **one "Needs you" list**: each line a state word, one sentence with its number, one act. A line can be put aside for seven days. The count shows on the sidebar entry | Home Assistant's Repairs. It is the answer to "is all well, and what needs me?" |
| UX-13 ◆ | The web **does not update, restore or check the internet for a new version**. It shows the running versions and the last backup that the backup script reported | Mealie's web restore breaks installs; a container that replaces itself needs the Docker socket, which is root on the machine; a version check calls out and needs a public release, which is the operator's alone |
| UX-14 | A rule lives **on the page whose numbers it changes** (default quota on Storage, registration on Users). No "admin settings" page. A value that comes from the server's `.env` is shown read-only and says so | Vaultwarden's panel silently overrides the environment and its maintainers advise against using it for settings |
| UX-15 | **One design for 5 and for 500.** Paging, search and filters are the Server's work from the first day; the overview lists the people itself up to eight users. Bulk acts and CSV come in a later slice | Immich and Jellyfin have no search and fall over at 100 users; filtering after paging hid users in Nextcloud |
| UX-16 ◆ | **Every act of an administrator is written down**: who, when, what, on whom, the result. All administrators can read it; nobody can edit it. It holds no names (they are looked up when it is shown), so it can be kept for good | Immich's most-asked missing piece. With two administrators it answers "who blocked her?" |
| UX-17 | **Overview and the user page are drawn for a 360 px window first.** Tables keep their most important columns and hide the rest; cards wait for `F5-S6` | The lost phone is reported while the administrator is out, with a phone in the hand |
| UX-18 | Sizes are decimal (kB, MB, GB), one decimal below 10, none above. Times in tables are relative up to seven days, then a date; the exact time is in the tooltip and the accessible name | One rule, written once, instead of one per page. The design system has none today (section 9) |

## 3. Research: how the good self-hosted products do it

Read on 2026-12-24 by three research subagents from the products' documentation and, where the documentation names
no column or dialog, from their public source. Product versions are those the pages named that day. The claims that
carry a choice here were fetched a second time and are marked **(checked)** with the sentence found. Dialog wording
came through a summarising fetch: it shows the pattern and is not to be copied letter by letter.

### 3.1 Product by product

| Product (version read) | Pages an administrator has | Numbers about a user | Acts on a user | What its users miss or complain about |
|---|---|---|---|---|
| **Immich** (v4.0.1, docs of 2026-12-21) | Users · Job queues · Settings · Maintenance (untracked and missing files, database dumps) · Server stats · Backups · External libraries | Server stats: per user photos and videos (count and size), usage against quota in percent. User page: storage meter (warning at 80 %, danger at 95 %), devices, created. **No last seen** | Create, reset password (a random one, changed at next sign-in), quota, delete, restore. No "disable". Delete: "The user account will immediately become disabled and their library and all associated data will be removed after 7 days by default" **(checked)**; a checkbox deletes at once and then asks for the e-mail typed | No audit log (discussion 22416, 2025-09-26); no log view (3484, 2023-07-31); no recent activity (11312, 2024-07-23); a deleted user still listed after three weeks because the purge failed and only the log said so (7963, 2024-03-13); usage showed the whole share, not the library (issue 25409, 2026-01-21). The admin cannot see others' photos in the interface, the machine's owner can on disk (14180, 2024-11-17) |
| **Nextcloud** (35 / 36) | Overview (setup and security warnings, version) · Logging · System · Support (system report) · Basic settings (background jobs, mail) · Sharing · Security · Administration privileges · Accounts (apart) and more | Accounts: name, e-mail, groups, quota used with a bar (warning above 80 %); **last login is an optional column, off by default** **(checked)**; storage location | Create, disable ("will no longer be able to access their Nextcloud account until you re-enable it" **(checked)**), quota, new password, wipe devices, delete: "deletes the account and all their data immediately" **(checked)**, files shared with others included. Impersonate is an add-on | Deleted users' objects stayed in the object store, and a re-created name could reach them (issue 9690, 2018 to 2021); last login ignored desktop clients (45983, 2024-06-19); the list looked empty when a page held only disabled users (44503, 2024-03-27, fixed 2026-12-01); devices can be removed only one by one (8720, 2018). Quota leaves out trash and versions **(checked)**, so the disk holds more than the sum |
| **Jellyfin** (12.4) | Dashboard (version, live sessions, activity, alerts, storage paths with used/total bars) · Users (cards) · Devices · Activity · Logs · Scheduled tasks · Backups · API keys | A card per user with "last activity". Devices: last active, device, app and version, user. No storage per user | Create, disable (ends connections at once), set password, make administrator, sessions limit, delete ("Are you sure you wish to delete this user?", no consequence named) | Activity shows too little (forum, 2024-05-22, 2025-12-06); deleting a user spins forever (2026-06-01); a re-created user got old statistics back (2025-01-08); bulk edit asked for |
| **Home Assistant** (2026.12.3) | Settings › System: Updates · Repairs · Logs · Backups · Storage · Network · Hardware. The menu lines carry live facts: age of the last backup, disk used and free. People/Users apart | Users: name, username, group, active, local only. **No last login, no sessions** | Create, activate/deactivate, admin on/off, delete ("This user will be permanently deleted."). The owner cannot be demoted or deleted. No invite | "Add last login / last time active to users" (community, 2024-12-04); "can't see who logged in" (2026-11-08); a 28 GB restore ran over a day without progress (2025-12-27) |
| **Vaultwarden** (1.38.0) | `/admin`: Settings · Users · Organizations · Diagnostics. Protected by one token, apart from user accounts; 20-minute sessions | Users: badges (Disabled, 2FA, Invited, Verified), created, **last active**, entries, attachments (count and size), organizations. Organizations: users, entries, attachment size | Invite by e-mail (token valid 120 h), resend, disable ("This will also deauthorize their sessions."), deauthorize sessions, remove 2FA, delete with the e-mail typed; refused for the last owner of an organization | No second factor on `/admin` (PR 7444, 2026-07-19, open); the token in clear text in the config (issue 2135, 2021); a maintainer advises to use the panel to look, not to set (issue 5497, 2025-01-29); "last active" moves on token refresh and overstates use; the list loads everybody, no paging |
| **Paperless-ngx** (v3.6.3) | Settings · Configuration · Users & groups · Tasks (a red badge when one needs attention) · Logs · a System status dialog | Username, name, groups. Nothing else | Create with password, active/admin switches, groups and permissions, disable 2FA, delete ("permanently delete this user account … cannot be undone"; the documents stay with no owner and the dialog does not say so) | The Logs page froze the browser for 30 s on 126 MB of logs (issue 11230, 2025-10-30); a new user without one permission could not load the interface at all (7032, 2024-06-19) |
| **Mealie** (v3.33.0) | Admin: Site settings (checks, a copyable bug report) · Users · Households · Groups · Backups · Maintenance (size per directory, clean-ups with counts) | Username, name, e-mail, group, household, sign-in method, admin. No last login in the model | Create, unlock, generate a password-reset link to copy or mail, single-use invite link, delete (recipes pass to another member of the household since v3.32.0) | Web restore replaced the database, failed on the files and left them out of step (issue 9006, 2026-11-05, open); locked out after a restore (8044, 2026-08-10); user deletion fails on a foreign key (7529, 2026-04-24) |
| **Grafana** (13.x) | Administration: General (Stats and license, Settings as a read-only view of the configuration) · Users and access (Users, Teams, Service accounts) · Authentication | Users: login, e-mail, name, role, **last active** ("Never" in grey), origin badge, disabled tag. Stats: total users, active in 30 days, sessions | Edit (fields from an outside sign-in read "Synced via …" instead of Edit), disable ("prevents a user from signing in … does not delete the account"), delete, sessions with "Force logout" per row and from all devices | A role locked by the sign-in provider without saying why (community, 2025-04-10); demoting the last admin through single sign-on blocks the login (issue 93499, 2024-09-19) |
| **Keycloak** (guide 26.8.4; the household installs **26.0**) | Per realm: Users · Sessions · Events · Realm settings · Authentication · Clients … Account Console for the user: personal info, signing in (password, one-time code, passkey), device activity, applications | Users list: username, e-mail, last name, first name; labels "disabled", "temporarily locked". **No last-login column** **(checked** in the console's source). A session row: user, type, started, last access, IP address, clients | Enable/disable, set a password (temporary or not), delete a credential, sign out, impersonate, delete. "Unlock users" in the list clears **every** lock. "Clicking Sign out all active sessions does not revoke outstanding access tokens. Outstanding tokens must expire naturally." **(checked)** Offline tokens are revoked per user "in the Consents tab" **(checked)** | "Last login" as a column was declined by a maintainer (discussion 34077, 2024-10-18) and became Workflows in 26.6; events are not stored by default (guide; read once); master-realm confusion (issues 38932, 34379); a lost admin password needs `kc.sh bootstrap-admin` with every node stopped **(checked)**; "overkill for a homelab" |
| **Mastodon / Gitea** (for some hundred users) | Mastodon: accounts with filters active · pending · disabled · suspended; sign-up modes "anyone", "approval required", "nobody"; announcements; a dashboard with pending counts and space. Gitea: user list with filters and **last login or "never logged in"** | | Mastodon: approve and reject apart, with the applicant's reason; suspension keeps data 30 days, the notice names the day, the user can still fetch an archive | |

Sources (all opened 2026-12-24): docs.immich.app/administration/user-management and /system-settings;
github.com/immich-app/immich discussions 22416, 11312, 3484, 7963, 14180 and issue 25409;
docs.nextcloud.com/server/latest/admin_manual/configuration_user/user_configuration.html and
/user_manual/en/session_management.html; github.com/nextcloud/server issues 9690, 44503, 45983, 8720;
jellyfin.org/docs/general/server/users/ and the `jellyfin-web` source; forum.jellyfin.org;
home-assistant.io/integrations/repairs/, /docs/authentication/, /common-tasks/general/backups/ and the frontend
source; community.home-assistant.io threads 804824, 1033188, 967002; github.com/dani-garcia/vaultwarden wiki
"Enabling admin page", its admin templates, issues 1245, 2135, 5497, PR 7444; github.com/paperless-ngx/paperless-ngx
PR 5743, issue 11230, discussion 7032; github.com/mealie-recipes/mealie issues 9006, 8044, 7529, PR 9249;
grafana.com/docs/grafana/latest/administration/ and the admin source; keycloak.org/docs/latest/server_admin/,
keycloak.org/server/bootstrap-admin-recovery, github.com/keycloak/keycloak discussion 34077 and issues 39888, 38932,
34379; docs.joinmastodon.org/admin/moderation/; docs.gitlab.com/user/profile/account/delete_account;
gdpr-info.eu/art-12-gdpr/ and /art-20-gdpr/. Not reached: Reddit; docs.paperless-ngx.com (its source was read
instead); the Keycloak guide's chapters on events and brute force in a second fetch.

### 3.2 What to copy

1. **One "needs you" list** with a severity, a sentence and a fix; a count in the navigation; putting a line aside
   (Home Assistant Repairs; Nextcloud's setup warnings rank errors first).
2. **Live facts on the way in**: age of the last backup and disk used stand on the menu line itself (Home Assistant).
3. **One table: person, last active, items, space, quota in percent** (Vaultwarden, Immich's Server stats, Grafana).
4. **A page per user** with a storage meter and the devices (Immich); sessions with "sign out" per row and for all
   (Grafana, Keycloak's device activity, Home Assistant's token list).
5. **Delete is: closed now, removed after a waiting time, restore until then; the e-mail typed only for "at once"**
   (Immich). The notice names the day (Mastodon).
6. **Refuse to remove the last owner of a shared thing**, and list those things with "hand over" beside each
   (Vaultwarden, Forgejo, GitLab; Mealie hands recipes to another household member).
7. **A status view per part of the server** with "copy for support", secrets masked, shown before it is copied
   (Vaultwarden Diagnostics, Paperless System status, Mealie Site settings).
8. **Fields owned by the sign-in service are read-only and say where to change them** (Grafana).
9. **A single-use invitation link to copy** when there is no mail (Mealie; Vaultwarden's expires after 120 h).
10. **Dialog buttons name the act and the person**: "Delete Kim's account" (Nextcloud).

### 3.3 What to avoid

1. No "last seen", or one that ignores syncing apps (Home Assistant, Paperless, Mealie, Immich, Keycloak; Nextcloud
   45983).
2. Removing the account row and leaving the objects in the store; freeing a name so that old data comes back
   (Nextcloud 9690, Jellyfin). A purge that fails where only a log sees it (Immich 7963).
3. "Are you sure?" with no consequence; a dialog that hides what happens to shared data (Jellyfin, Paperless).
4. Restore from the web page (Mealie 9006, 8044; Home Assistant's day-long restore).
5. A shared admin secret; settings in the web page that silently override the server's files (Vaultwarden).
6. Whole log files drawn in the browser (Paperless 11230).
7. Showing the disk's usage as the library's usage, or a quota that silently leaves data out (Immich 25409,
   Nextcloud).
8. Acts that hit everybody next to acts on one person (Keycloak's "Unlock users", "Sign out all active sessions").
9. Letting the last administrator be demoted or locked out (Grafana 93499).
10. Believing "disabled" in the sign-in service is immediate when the application checks tokens by itself (the
    Keycloak guide, checked; and PlantLibrary's own Server, section 1).

### 3.4 What fits a household, what a server with some hundred users

| | Household, 3 to 10 people | Some hundred users |
|---|---|---|
| Who the administrator is | One of the gardeners, a few minutes a month | One or two people who may not garden here at all; a separate account |
| Finding a person | All on one screen; the overview lists them | Search, filters with counts, paging, sort by last seen and by space |
| Adding a person | "Invite a person": copy the link, send it by messenger. No mail server. Garden owners invite too | The same, or `approval` and `open` (PL-order point 9); the count of waiting accounts on the overview |
| Space | No limits; one glance at the disk | A default quota, per-user overrides, top growth, a trend |
| Privacy between admin and user | They share gardens; little to hide | UX-3 is what makes strangers trust the server; the activity log; a privacy line at registration |
| Notices | Rare: "update on Saturday" | The main tool: maintenance, limits, rules |
| Second administrator | Not needed; one hint that there is no second one | Needed; the log names who did what; later a read-only "support" role |
| Sign-in trouble | Keycloak's console for the password is fine | The reason must stand on the user's page; nobody clicks through Keycloak 20 times a week |
| Leaving | A talk, then two clicks | Self-service with a waiting time, a receipt, and the one-month answer time of the GDPR in mind |
| What nobody needs at either size | Groups of users, fine-grained admin permissions, impersonation, a log viewer, a job scheduler in the browser | the same, until proven otherwise |

Jellyfin, Immich, Home Assistant, Mealie and Vaultwarden are sized for the household and show it: cards or one
unpaged list. Nextcloud, Grafana, Keycloak, Mastodon and Gitea carry hundreds: filters first, then the table. The
design below takes the household's calm overview from the first group and the table from the second.

## 4. The work

### 4.1 A day

**Household.** Nothing. The administrator opens the Dashboard to look at their plants. The sidebar entry
"Administration" carries no count, so they do not open it. A count ("2") is the whole daily surface: they open the
overview, read two lines, act or put them aside. Target: under one minute on a day with a count, zero otherwise.

**Some hundred users.** Five minutes. The overview's "Needs you": registrations waiting (mode `approval`), accounts
locked after many wrong passwords, a failed removal or export, the disk above 80 %, a job kind that keeps failing.
Then, if they like, the newest lines of Activity to see what the other administrator did.

### 4.2 A week

| They ask | Where | Household | Hundreds |
|---|---|---|---|
| Did the backup run? | Overview, Server | the one line that matters most | the same |
| Is the disk filling? | Overview tile, Storage | a glance | trend and "largest growth this week" |
| Who has not come back? | Users, sorted by last seen | curiosity | invitations never used, accounts idle for a year (listed, never removed by a machine) |
| Which devices are too old for the server? | Devices | before an update | the same, with a notice to their owners |
| Did all jobs run? | Server › Background work | rare | failed thumbnails, enrichment, weather |
| Anything odd? | Activity | rare | sign-in locks, many refusals from one device |

### 4.3 Now and then

Add a person. Hand a garden to a new owner. Let a person go. Update the server and restore from a backup (both on
the server's machine, section 10). Give a second person the administrator role.

### 4.4 Bad days

For each: what they look for first, what they must be able to do, and where Keycloak's console is good enough.

**B1. A user cannot sign in.**
- *Look first:* Users › the person. The header says the state in one word: Active, Never signed in,
  Waiting for approval, Locked (too many attempts, until 21:40), Blocked, Leaving. Below, the
  block "Sign-in": last time it worked and from which kind of client; wrong attempts since [S].
- *If the page shows nothing wrong:* the trouble is on the device. A phone that does not trust the certificate or
  has a wrong address never reaches the Server (`R-9`); the page says so in one line: "No sign-in attempt from this
  account reached the server since …".
- *Must be able to:* unlock **this one** account; make a reset link; unblock; see that Keycloak itself
  is up (Server page).
- *Also in the page (UX-10):* "Make a reset link…": one use, 24 hours, to copy and send; "Take the second factor
  away…".
- *Keycloak's console is not good enough:* finding the reason needs three places there (user, sessions, events),
  events are off unless switched on, and the console will not be reachable from outside the house
  (`areas/server.md` 7.1).

**B2. The disk is full.**
- *Look first:* the overview said so at 80 % and at 90 %. Storage: what holds the space, who grew this week, what
  can be freed without asking anybody.
- *Must be able to:* clean up unfinished uploads; delete expired exports; finish removals that are already waiting
  ("Remove now"); pause photo uploads for everybody, with a notice; set quotas.
- *The page protects before it happens* ◆: with less than 5 GB free the Server takes no more photos from anybody
  and says so on every client (`areas/server.md` AS-D9; a fixed amount, not a percentage, which would leave 2 GB on
  a small disk and waste 200 GB on a large one). Records still sync. The database never dies of photos.
- *Cannot:* enlarge the disk, see what else on the machine eats it, prune backups (section 10). When the disk is
  truly full the page itself may not load.
- *Keycloak:* no part.

**B3. A phone does not sync.**
- *Look first:* the phone's own Sync page (it exists: `PageContract_Sync`, Android). It knows what waits and why.
- *Then:* Devices › that phone: last seen, last sync, the last refusal with its reason in words (app too old for
  this server; signed out; account blocked; space full, photos only; server error) [S], app version.
- *Must be able to:* sign that device out so that it signs in afresh; send the owner a notice. No more.
- *User side:* "Copy report" on the phone's Sync page: versions, times, counts, the last error; no plant, no name of
  a place. The user sends it to the administrator by any way they like.
- *Cannot:* see the phone's waiting changes, start a sync, see a request that never arrived.
- *Keycloak:* no part. Whether the phone's sign-in still lives stands in the device's State.

**B4. Somebody uploads 200 GB.**
- *Look first:* the overview: "Space grew by 23 GB since yesterday. Kim's garden 'Allotment'." Storage, sorted by
  growth. With photos of 3 to 8 MB this is 30,000 pictures: more likely an app in a loop than a person.
- *Must be able to:* pause that person's photo uploads (one click, undone by one click); set their quota; see
  the device that sends them (Devices, "photos today") [S]; tell them (the pause sends an automatic notice).
- *Must not:* delete their photos. The administrator cannot see them (UX-3); the owner does it, or the account
  goes.
- *Before it happens:* a default quota; a largest size for one photo; a count of uploads per device and day that
  raises a line on the overview [S].
- *Keycloak:* no part.

**B5. An update went wrong.**
- *If the page loads, look first:* Server. Checks in a list; versions side by side ("Server 1.5.0 · Web app 1.4.2:
  the web app is older than the server", they are installed apart, `SETUP_GUIDE.md` section 4); database revision
  against the code; the worker's last finished job; devices too old for the new contract.
- *Must be able to:* retry failed jobs; put up a notice ("Update the app"); copy the server report for whoever
  helps.
- *If the page does not load:* nothing here helps. The static page "The server does not answer" names the three
  host commands (section 10).
- *Cannot:* roll back, restore, restart a container, read its log.
- *Keycloak:* its own update is part of the same host work; the realm file is read on the first start only.

**B6. A user wants to leave with all their data.**
- *Look first:* nothing, when self-service works: the user goes to Settings › Your data, downloads, then removes
  the account (section 8).
- *The administrator sees:* on the user's page, "Export ready, 1.2 GB, until 31 Dec" and "Leaving: data removed on
  23 Jan". Gardens that block the leaving, each with "Hand over…".
- *Must be able to:* start the removal for somebody who cannot; hand a garden to another member; restore within the
  30 days; show afterwards that it is done (Activity: "Removed Kim Example: 3 gardens, 1,204 photos, 2.1 GB").
- *Cannot:* take the data out of backups (they rotate out in about four weeks), out of other members' shared
  gardens, or off the user's own devices. The dialog says all three.
- *Keycloak is not good enough:* its own "Delete account" removes "All your data in Keycloak" (checked) and
  nothing in PlantLibrary, and does not send the user back. It must stay switched off; PlantLibrary's removal ends
  by deleting the Keycloak user itself.

**B7. A lost phone.**
- *Who acts:* the user, from any browser: Settings › Devices › "Sign out and block this device". The administrator
  when the user cannot.
- *Look first:* the user's devices: which one, last seen when.
- *Must be able to:* block that one device at once (UX-7); sign out everything when in doubt. On its next contact
  the app is refused and erases its copy of the gardens ◆.
- *Honest limit:* nothing reaches a phone that is off or offline. Until then its copy is protected by the phone's
  own lock only. The dialog says so.
- *Afterwards:* a reset link for a new password (UX-10), if the phone's browser may have held a session.

**B8. A wrong registration.** A typing error in the e-mail, a stranger on a server that is reachable from outside,
a second account of the same person.
- With PL-order's default (`invitation`) the usual case is a link that went to the wrong person or was passed on.
- *Look first:* the overview: "1 registration waits" or "2 new accounts this week". Users, filter "New"; each new
  account says whose invitation it used [S].
- *Must be able to:* reject or remove an account that holds nothing (short dialog, at once: there is nothing to
  lose); block; withdraw open invitations; change how people get in (by invitation, with approval, open) and
  whether garden owners may invite new people.
- *Two accounts of one person:* no merge. Add the second account as owner of the gardens, then let the first one go.
- *Keycloak:* no part. Its own registration stays off in every mode (PL-order point 9); the switch is the Server's.
  No address is ever confirmed, because nothing sends mail: the page never calls an e-mail "confirmed".

**More bad days, one line each.**
- *The administrator has lost their own access:* host only (`kc.sh bootstrap-admin` with Keycloak stopped; a host
  command that grants the PlantLibrary role again). The overview warns once while there is only one administrator.
- *The certificate runs out:* a line on the overview 14 days before [S]; renewing is Caddy's.
- *The backup has silently stopped:* the line "No backup reported for 9 days" is why UX-13 wants the script to
  report.
- *Keycloak is down:* nobody new signs in; apps keep working offline and sync later. The Server page says it, if the
  administrator's own session still lives.

### 4.5 Where Keycloak's console is good enough

| Act | Verdict | Why |
|---|---|---|
| A new password for somebody who forgot theirs | **Own page**: a one-time reset link (UX-10) | The console will be closed to the outside; no mail in a household |
| Take a lost one-time code or passkey away | **Own page** | Same reason |
| A user changes their own password, second factor, name, e-mail | **Link** to Keycloak's Account Console, straight to the act and back (`kc_action`) | It is built, themed once, and safe |
| A user looks at their browser sessions with IP addresses | **Link** to Account Console › Device activity | PlantLibrary shows devices, not IP addresses (UX-5) |
| See who exists, who is active, who was last seen | **Own page** | Keycloak has no last-seen and no space; it knows nothing of gardens |
| Invite a person | **Own page**: a link to copy (PL-order's invitation) | Keycloak needs five steps and the realm's admin password |
| Approve or reject a registration (mode `approval`) | **Own page** | Keycloak has no approval queue |
| Block, unblock | **Own page** (UX-7) | Keycloak alone is not immediate |
| Sign out everywhere, sign out one device | **Own page** | Same; and Keycloak's "sign out all" beside it hits the whole realm |
| Unlock one account after wrong passwords | **Own page** | Keycloak's list button unlocks everybody |
| Make somebody an administrator | **Own page** | So that the last-administrator rule and the log hold |
| Remove a user | **Own page only** | Keycloak's delete leaves every garden and photo behind |
| Realm settings, sign-in flows, clients, impersonation | **Neither linked nor shown** | Dangerous and never part of the daily work. The guide keeps describing them for the install |

So the administrator's daily work needs Keycloak's own console for nothing. That is wanted: `areas/server.md` 7.1
closes that console to the outside, and the bootstrap password from `.env` stays a thing of the install. The one
link that remains is the *user's*: Keycloak's account pages (password, second factor, browser sessions), which stay
reachable.

## 5. The section

### 5.1 Map

```
/admin                    Overview      Is all well, and what needs me?
/admin/users              Users         Who is registered, when were they last here, how much space do they take?
/admin/users/:id          User          Everything about one person, and every act on them
/admin/gardens            Gardens       Which gardens exist, who owns them, which have no owner?
/admin/storage            Storage       What fills the disk, who grows, what can be freed, the limits
/admin/devices            Devices       Which apps talk to this server, how old are they, which one fails?
/admin/server             Server        Does every part run, which versions, which jobs failed, the last backup
/admin/notices            Notices       What do I tell everybody?
/admin/activity           Activity      Who did what, and when?
```

Nine pages, eight destinations. A household needs four of them (Overview, Users with User, Storage, Server); section
12 builds those first. There is no page for settings (UX-14), none for logs (UX-13 and 6.7), none for backups
(they are a line on Overview and Server).

### 5.2 The shell inside Administration

The Dashboard's shell stays: sidebar, status block, toolbar, banner, toasts (`Pattern_screen_anatomy` § Web). Inside
`/admin` three of its regions hold other things. This is an amendment of the pattern, not a second shell.

| Shell region | In a garden (today) | Inside Administration |
|---|---|---|
| `SH.R1` Sidebar | the garden's destinations, Settings last | first "← {garden}" (back to where they came from; absent for an account without a garden); then the group "Administration" with the eight destinations in the order of 5.1 |
| `SH.R4` Garden and role | the garden's name, the role | absent |
| `SH.R5` Connection | Connected / Connection lost; open conflicts | "Server: Running" or "Server: needs you" (a link to Overview), and Connected / Connection lost |
| `SH.R6` Identity | the name | the name and the word "Administrator" |
| `SH.R8` Toolbar | destination label; "Search your plants"; Refresh; quick switcher | "Administration › {page}"; **"Find a user"** (name or e-mail, to Users `?q=`); Refresh; the quick switcher lists the eight pages |
| `SH.R9` Add plant | the primary | absent |
| `SH.R10` Banner | connection lost | the same |

In the **garden's** shell an administrator gets one more entry, "Administration", in the group of Settings, above it.
It carries the count of "Needs you" lines when that is above zero ("Administration, 2 things need you" as its
accessible name) and nothing otherwise (rule 18: a badge says what is not normal). For everyone else the entry does
not exist, and every `/admin` route shows the Dashboard's ordinary "page not found" (rule 5: absent, never disabled).

An account that is an administrator and has no garden lands on `/admin` after sign-in and is never sent to "Create
your garden" ◆.

### 5.3 Rules of every page in the section

1. **Anatomy.** One `<h1>`, one fact line, at most one primary action, then sections (`C-15`). The fact line always
   ends with when the numbers were taken: "checked 14:02". Refresh in the toolbar reloads the page's queries.
2. **States** (`C-17`). Loading: skeletons per region, never a blank page. Error: inside its region with Retry; the
   other regions stay; the last good numbers stay with "Loaded at {time}". Empty: the region stays with its
   message, the drawing `nothing-here` and the act that fills it. Connection lost: the shell's banner; every act is
   disabled with "Changes are off while the connection is lost."
3. **Numbers.** A count names its thing and agrees with it ("1 user", "5 users"). Parts sum to their whole. Sizes
   and times follow UX-18. A number that could not be measured reads "Not known", never 0.
4. **Names.** A person is their name with the e-mail below it; a device is the name the user gave it. No id is ever
   a label (rule 8). A long name wraps; an e-mail truncates in the middle with the whole in tooltip and accessible
   name.
5. **State words.** One vocabulary (6.2). In a table the state is plain text in its own column; on the person's own
   page it is a badge (`C-16`), once.
6. **Acts.** A table row has at most one visible act and a "More" menu. Every act that changes something follows
   `Pattern_write_surface`: a side panel for a form, a dialog for a dangerous act (section 7), a toast for the
   result. Every act is written to Activity (UX-16). An act the administrator may not take on themselves or on the
   last administrator is shown disabled with its reason as text (rule 9).
7. **The address holds the view.** Search, filters, sort and page number are in the query, so a view can be
   bookmarked, sent to the other administrator and survives Refresh.
8. **Tables** (`C-03`). The table scrolls inside its region, never the page. Sorting, filtering and paging happen on
   the Server; the footer says "1 to 50 of 312 users". 50 rows a page. With one page there is no pager.
9. **Privacy** (UX-3). No page of the section shows a plant, a note, a place or a picture. The Overview's foot
   carries one line: "These pages show accounts, devices and sizes, never what is in a garden. Whoever runs the
   machine this server is on can reach all of its data."
10. **Narrow.** Down to 640 px as the pattern says: one column, tables scroll in their region. Overview and User
    are also drawn at 360 px (UX-17).

## 6. The pages

Each page: purpose · regions in order · wireframe · columns, filters, acts · states · 5 and 500 users · narrow.
Region ids are local (`R1` …); the page contracts will give them their `PG-` numbers.

### 6.1 Overview — `/admin`

**Purpose.** "Is all well, and what needs me?" at one look. The first line answers the first half in words. The
first region answers the second half. Everything below is for the curious.

**Regions.**

| Region | Holds |
|---|---|
| `R1` Header | "Overview". Fact line, one of: "All is well · checked 14:02" / "1 thing needs you · checked 14:02" / "3 things need you · …" / "The server could not be checked · last checked 13:02". No primary action |
| `R2` Needs you | The list of 6.1.1. Each line: a state word with its icon (Urgent, Warning, Waiting, Note), one sentence with its number, the time since when, one act, and "Put aside" in a menu. Sorted Urgent first, then oldest first. Foot: "Put aside: 1 line · Show". Empty: "Nothing needs you." |
| `R3` Four tiles | Server · Users · Space · Devices. Each a `C-15` card that is one link to its page: a headline number or word and at most three facts. No chart except the space meter |
| `R4` Users | Only while the server has **eight users or fewer**: every user in a small table, Name · Last seen · Devices · Space, a row opens the user. Above eight it gives way to `R5` |
| `R5` This week | Only above eight users: four counts as sentences, each a link to the filtered Users list: "3 new users", "41 of 312 users seen this week", "2 accounts blocked", "1 account leaving on 23 Jan" |
| `R6` Lately | The five newest lines of Activity; "All activity" |
| `R7` Foot | The privacy line of 5.3 rule 9; "No second administrator: if you lose your sign-in, only the server's machine can help. Make a second administrator" while there is one administrator, until put aside |

**Wireframe, 1440 px, a household with a bad week.**

```
┌ PlantLibrary ───────┐┌ Administration › Overview        [ Find a user        ] [Refresh] [⌘K] ┐
│ ← Hillside allotment││                                                                         │
│                     ││  Overview                                                               │
│ ADMINISTRATION      ││  2 things need you · checked 14:02                                      │
│ ▌Overview        2  ││                                                                         │
│  Users              ││ ┌ Needs you ───────────────────────────────────────────────────────────┐│
│  Gardens            ││ │ ▲ Urgent   The photo disk is 91 % full: 4.2 GB are free.              ││
│  Storage            ││ │            since yesterday 22:10                       [Open Storage] ⋮││
│  Devices            ││ │ ▲ Warning  No backup was reported for 9 days. The last one: 15 Dec.   ││
│  Server             ││ │            since 17 Dec                                [What to do]   ⋮││
│  Notices            ││ │                                              Put aside: 1 line · Show ││
│  Activity           ││ └──────────────────────────────────────────────────────────────────────┘│
│                     ││ ┌ Server ────────┐┌ Users ─────────┐┌ Space ─────────┐┌ Devices ───────┐│
│                     ││ │ Running        ││ 5 users        ││ 109 GB of 120  ││ 9 devices      ││
│ ─────────────────── ││ │ 11 of 12 checks││ 4 seen this    ││ ▓▓▓▓▓▓▓▓▓░ 91 %││ 8 seen this    ││
│ Server: needs you   ││ │ pass           ││ week           ││ +23 GB this    ││ week           ││
│ Connected           ││ │ Version 1.4.0  ││ 1 never signed ││ week           ││ 1 too old for  ││
│ Alex Example        ││ │ since 21 Dec   ││ in             ││                ││ this server    ││
│ Administrator       ││ └────────────────┘└────────────────┘└────────────────┘└────────────────┘│
│ Sign out            ││ ┌ Users ──────────────────────────────────────────────── All users → ──┐│
└─────────────────────┘│ │ Name                     Last seen         Devices   Space            ││
                       │ │ Alex Example             now               3          21.4 GB         ││
                       │ │ Kim Example              2 hours ago       2          84.0 GB         ││
                       │ │ Sam Example              3 days ago        2           2.6 GB         ││
                       │ │ Robin Example            41 days ago       1           0.2 GB         ││
                       │ │ Jo Example               Never signed in   0           0              ││
                       │ └──────────────────────────────────────────────────────────────────────┘│
                       │ ┌ Lately ──────────────────────────────────────────── All activity → ──┐│
                       │ │ Today 09:12   Alex Example set Kim Example's quota to 20 GB.          ││
                       │ │ Mon 18:40     Sam Example signed out and blocked the device "Pixel 8".││
                       │ └──────────────────────────────────────────────────────────────────────┘│
                       │  These pages show accounts, devices and sizes, never what is in a garden.│
                       └─────────────────────────────────────────────────────────────────────────┘
```

**The same at 360 px** (the bad day, on a phone's browser).

```
┌──────────────────────────────┐
│ ☰  Administration › Overview │
├──────────────────────────────┤
│ Overview                     │
│ 2 things need you · 14:02    │
│ ┌ Needs you ───────────────┐ │
│ │ ▲ Urgent                 │ │
│ │ The photo disk is 91 %   │ │
│ │ full: 4.2 GB are free.   │ │
│ │ [Open Storage]         ⋮ │ │
│ │ ▲ Warning                │ │
│ │ No backup was reported   │ │
│ │ for 9 days.              │ │
│ │ [What to do]           ⋮ │ │
│ └──────────────────────────┘ │
│ [ Find a user              ] │
│ ┌ Server ──────────────────┐ │
│ │ Running · 11 of 12 pass  │ │
│ └──────────────────────────┘ │
│ ┌ Users ───────────────────┐ │
│ │ 5 users · 4 seen this wk │ │
│ └──────────────────────────┘ │
│  …Space, Devices, Users,     │
│  Lately, one below the other │
└──────────────────────────────┘
```

At 360 px the tiles shrink to one line each, "Find a user" stands in the page (the lost phone starts there), and the
users' table keeps Name and Last seen.

#### 6.1.1 What can stand under "Needs you"

The whole list. Nothing else may raise the count. "Since" is when the condition began; a line leaves by itself when
its condition ends.

| Word | Sentence (example) | Condition | Its act |
|---|---|---|---|
| Urgent | A part of the server does not answer: the photo store. | a check of 6.7 fails | Open Server |
| Urgent | The photo disk is 91 % full: 4.2 GB are free. | 90 % and more [S] | Open Storage |
| Urgent | Photo uploads are paused: less than 5 GB are free. | the Server paused them (B2) | Open Storage |
| Urgent | The database is older than the server's code. | revision differs (`/health/ready`) | What to do |
| Warning | The photo disk is 82 % full. | 80 % and more | Open Storage |
| Warning | No backup was reported for 9 days. | older than 2 days (`N6`) | What to do |
| Warning | The last restore check failed on Sunday. | `N6-S2` | What to do |
| Warning | Backup: not known. Nothing reports backups to this server. | no status file at all | What to do |
| Warning | 14 thumbnails failed since Tuesday. | a job kind with failures in 24 h above its limit [S] | Open Server |
| Warning | Removing Kim Example's data failed. | a removal or export job failed [S] | Open the user |
| Warning | The certificate runs out in 9 days. | under 14 days [S] | What to do |
| Warning | The web app (1.4.2) is older than the server (1.5.0). | builds differ [S] | What to do |
| Warning | Space grew by 23 GB since yesterday: Kim Example's garden "Allotment". | growth of a day above 10 % of the free space [S] | Open Storage |
| Warning | "Pixel 8" of Kim Example sent 4,100 photos today. | uploads of a device above the day's limit [S] | Open the device |
| Waiting | 2 registrations wait for approval. | mode `approval` (PL-order point 9) | Review |
| Waiting | Kim Example is at 100 % of their space. | at or above the quota | Open the user |
| Waiting | The garden "Old allotment" has no owner. | no owner left | Open Gardens |
| Note | 3 devices are too old for this server. | below the oldest version that may sync [S] | Open Devices |
| Note | Sam Example was locked after 30 wrong passwords. | a permanent lock; temporary locks raise nothing | Open the user |
| Note | No second administrator. | one administrator | Open Users |

"What to do" opens a side panel with three to six sentences and, where the fix is on the machine, the command to
copy. "Put aside" hides a line for seven days or until it gets worse (Warning to Urgent), whichever comes first;
Urgent lines cannot be put aside.

**States.** Loading: skeleton lines in `R2`, skeleton tiles. Could not check: the header's fourth fact line, and
`R2` reads "The server could not be checked. Retry"; tiles keep their last numbers with "Loaded at 13:02". A fresh
install: "Nothing needs you.", one user, "Backup: not known" as the first warning. **Full:** `R2` shows at most
eight lines, then "Show all 14".

**5 and 500.** At 5 the page is the whole Administration for most visits. At 500 `R4` is gone, `R5` counts, and the
tiles carry "312 users · 41 seen this week · 2 waiting".

### 6.2 Users — `/admin/users`

**Purpose.** Who is registered, when were they last here, how much space do they take, who needs something?

**Regions.**

| Region | Holds |
|---|---|
| `R1` Header | "Users". Fact line: "312 users · 41 seen this week · 2 wait for approval · checked 14:02". Primary action: **"Invite a person…"** |
| `R2` How people get in | Two lines, PL-order's two settings: "New people: by invitation only." / "…ask, and wait for your yes." / "…register themselves." [Change…] · "Garden owners may invite new people: Yes" [Change…]. Then "Open invitations: 3" as a disclosure: Made by · For (the server / the garden "Allotment", as editor) · Until · [Withdraw]. An invitation names no person, so it is not a row of the table below. On an install without HTTPS: "Registration is off on this server: it needs HTTPS." |
| `R3` Filter bar | Search "Name or e-mail"; State (with counts); "Last seen": any · this week · not for 30 days · not for 90 days · not for a year · never; Role: administrators; Space: above 80 % of their quota. "Clear filters". Shown from nine users on; below that only the State chips that are not empty |
| `R4` Table | see below |
| `R5` Foot | "1 to 50 of 312 users" and the pager; "Download this list as CSV" (later slice) |

**Columns.**

| Column | Holds | Sort | Stays when narrow |
|---|---|---|---|
| Name | the name, below it the e-mail; "Administrator" as a word after the name | A to Z (default up to 25 users) | yes |
| State | one word of the table below; plain text | grouped | yes, under the name |
| Last seen | "2 hours ago", "3 Dec", "Never signed in" | newest first (default above 25 users) | yes |
| Devices | a count | — | no |
| Gardens | "owns 2 · in 1 more" | — | no |
| Space | "14.0 GB"; with a quota "14.0 GB of 20 GB · 70 %" | largest first | from 900 px |
| Since | the day the account was made | newest first | no |
| ⋮ | Open · Sign out everywhere… · Block… / Unblock · Set quota… | | yes |

**State words** (one list for the whole section; the icon is of `assets/status-icons/`).

| Word | Means | Family · icon | Badge on the user's page |
|---|---|---|---|
| Active | has signed in and may | — | none (the normal state) |
| Never signed in | the account was made and nobody signed in with it yet | neutral · `neutral` | yes |
| Waiting for approval | registered in mode `approval`, not let in yet | info · `waiting` | yes |
| Locked | too many wrong passwords; until a time, or until unlocked | warning · `warning` | yes, with the time |
| Blocked | an administrator blocked the account | neutral · `key` | yes, with who and when |
| Leaving | closed; data removed on a day | info · `waiting` | yes, with the day |
| Removal failed | the waiting time is over and the data is still there | error · `error` | yes |

**Invite a person** (side panel). Nothing to fill in: PL-order's invitation names no person. The panel shows the
result at once, not a toast: "Whoever opens this link can make one account on this server, until 31 Dec. Send it
to the person yourself: this server sends no e-mail." with the link, "Copy link" and its QR code, and "They choose
their own name and password. You see the new account here as soon as it exists." The same panel lists the open
invitations with "Withdraw". The link's rules (one use, 7 days, the token never in a log) are PL-order's.

**States.** Loading: eight skeleton rows. Empty by filter: the drawing `nothing-found`, "No user matches. Clear
filters". Error: in the table's region, filters stay. **Full:** 500 users are ten pages; the search answers within
the same table; a filter's count stands on its chip, so an empty page cannot hide people (the Nextcloud fault).

**5 and 500.** At 5: no filter bar, no pager, one screen; "Invite a person…" is the only control that matters. At 500:
the default sort is "last seen, newest first", the filter chips with counts are the way in ("Waiting for approval 2",
"Locked 1", "Leaving 1"), and the search is in the toolbar on every page.

**Narrow.** At 640 px: Name with State under it, Last seen, ⋮. Space joins from 900 px. A row is one tap target that
opens the user.

### 6.3 User — `/admin/users/:id`

**Purpose.** Everything about one person, and every act on them, on one page. This is where every bad day about a
person ends up.

**Regions, in order.** The order is the order of urgency: state, sign-in, devices, space, then the rest.

| Region | Holds | Acts |
|---|---|---|
| `R0` Return | "Users › Kim Example" | |
| `R1` Header | The name; the e-mail; the state badge when not Active; "Administrator" when so. Fact line: "User since 3 Mar 2026 · last seen 2 hours ago · checked 14:02". No primary action | |
| `R2` Needs you | Only the overview's lines about this person | each line's own act |
| `R3` Sign-in | State in a sentence ("Kim can sign in." / "Locked until 21:40 after 5 wrong passwords." / "Blocked by Alex Example on 12 Dec."); last sign-in that worked: when, which kind of client; wrong passwords since [S]; the methods as words ("Password · one-time code") [S] | Unlock · Make a reset link… · Take the second factor away… |
| `R4` Devices | Table: Device (name; Phone / Desktop / Web browser) · App version · Last seen · Last sync · State (Signed in · Signed out · Blocked · Too old for this server · Refused: the reason). Empty: "No device has signed in." | per row "Sign out…"; in the region's head "Sign out everywhere…" |
| `R5` Space | The meter: "14.0 GB of 20 GB · 70 %" or "14.0 GB · no limit". Table by garden they own: Garden · Photos (count) · Size · Change in 30 days. One line: "Member of 1 more garden. Its space counts to its owner." Uploads: "On" / "Paused by Alex Example on 12 Dec" | Set quota… · Pause photo uploads / Allow photo uploads |
| `R6` Gardens | Table: Garden · Their role · Members · Last change. A garden where they are the only owner and others are members carries "Must be handed over before Kim can leave." | Hand over… |
| `R7` Their data | Export: "None." / "Being prepared since 13:50." / "Ready, 1.2 GB, until 31 Dec." / "Ran out on 31 Dec." / "Failed: Retry". Removal: "None." / "Leaving: asked by Kim on 24 Dec. Data removed on 23 Jan." / "Removal failed on 23 Jan: Retry" | Restore the account · Remove now… · Retry |
| `R8` Account | Name, e-mail, role; each read-only with "Managed in the sign-in service: the user changes them in their own sign-in account." "Came by Alex Example's invitation on 3 Mar 2026" [S] | Make administrator… / Remove the administrator role… |
| `R9` History | The ten newest lines of Activity about this person; "All activity about Kim Example" | |
| `R10` Account acts | Three outline buttons in one row, each with its consequence as a sentence beside it: Block… ("Kim cannot sign in or sync until you unblock. Nothing is deleted.") · Sign out everywhere… ("Every device must sign in again. Nothing is deleted.") · Remove this user… ("Closes the account now and removes its data on {date}.") | section 7 |

**Wireframe, 1440 px.**

```
 Users › Kim Example
 Kim Example                                                          [Locked until 21:40]
 kim@example.com
 User since 3 Mar 2026 · last seen 2 hours ago · checked 14:02

┌ Sign-in ──────────────────────────────────────────────────────────────────────────────────┐
│ Locked until 21:40 after 5 wrong passwords.                                  [Unlock]      │
│ Last sign-in that worked   today 11:58, phone app                                          │
│ Signs in with              Password                                                        │
│ [Make a reset link…]   [Take the second factor away…]                                      │
└───────────────────────────────────────────────────────────────────────────────────────────┘
┌ Devices ───────────────────────────────────────────────────────── [Sign out everywhere…] ─┐
│ Device              App       Last seen      Last sync      State                          │
│ Pixel 8 · Phone     1.3.0     2 hours ago    2 hours ago    Signed in            [Sign out…]│
│ Study PC · Desktop  1.4.0     3 days ago     3 days ago     Signed in            [Sign out…]│
│ Web browser         —         12 Dec         —              Signed out                     │
└───────────────────────────────────────────────────────────────────────────────────────────┘
┌ Space ─────────────────────────────────────┐┌ Gardens ───────────────────────────────────┐
│ 14.0 GB of 20 GB · 70 %                     ││ Garden       Role    Members  Last change   │
│ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░                        ││ Allotment    Owner   3        today         │
│ Garden      Photos   Size     30 days       ││   Must be handed over before Kim can leave. │
│ Allotment   2,310    13.1 GB  +1.2 GB       ││                               [Hand over…]  │
│ Balcony       164     0.9 GB  0             ││ Balcony      Owner   1        2 Dec         │
│ Member of 1 more garden. Its space counts   ││ Hillside     Editor  4        yesterday     │
│ to its owner.                               ││                                             │
│ Photo uploads: On                           ││                                             │
│ [Set quota…] [Pause photo uploads]          ││                                             │
└─────────────────────────────────────────────┘└─────────────────────────────────────────────┘
┌ Their data ────────────────────────────────┐┌ Account ───────────────────────────────────┐
│ Export    None.                             ││ Name     Kim Example                        │
│ Removal   None.                             ││ E-mail   kim@example.com                    │
│                                             ││ Role     User            [Make administrator…]│
│                                             ││ Managed in the sign-in service.             │
└─────────────────────────────────────────────┘└─────────────────────────────────────────────┘
┌ History ──────────────────────────────────────────────── All activity about Kim Example → ┐
│ Today 09:12   Alex Example set the quota to 20 GB.                                         │
│ 3 Mar 2026    Kim Example made the account with Alex Example's invitation.                 │
└───────────────────────────────────────────────────────────────────────────────────────────┘
┌ Account acts ─────────────────────────────────────────────────────────────────────────────┐
│ [Block…]               Kim cannot sign in or sync until you unblock. Nothing is deleted.   │
│ [Sign out everywhere…] Every device must sign in again. Nothing is deleted.                │
│ [Remove this user…]    Closes the account now and removes its data on 23 Jan.               │
└───────────────────────────────────────────────────────────────────────────────────────────┘
```

**At 360 px** every region is full width, in the order above; "Account acts" moves up to stand directly after
Devices, so that Block and Sign out everywhere are two scrolls from the top. The Devices table becomes one block
per device: name and kind, "last seen 2 hours ago · app 1.3.0", the state, the button.

**States.** Loading: skeleton per region. A region whose source fails keeps the others: when the sign-in service
does not answer, `R3` and `R8` read "The sign-in service did not answer. Retry", and Block, Unlock and the invitation
are disabled with that reason. Not found: "No such user" with "All users". Own page: Block, Remove and "Remove the
administrator role" are disabled: "You cannot do this to your own account." Last administrator: "Kim is the only
administrator." **Leaving:** `R1` carries "Leaving: data removed on 23 Jan"; every act except Restore, Remove now and
Hand over is gone. **Full:** a user with 30 devices or 40 gardens: each table shows ten rows and "Show all 30".

**5 and 500.** The same page. At 500 the links from the filtered list and from "Find a user" land here; "History"
matters because another administrator may have acted.

### 6.4 Gardens — `/admin/gardens`

**Purpose.** Which gardens exist, who owns them, how large are they, and which have nobody? It exists because
sharing (PL-order point 8) makes a garden outlive a person. A garden can have several owners there; its space counts to the longest-standing one (`areas/server.md` 4.1), and the Owner column names that one first.

| Region | Holds |
|---|---|
| `R1` Header | "Gardens". Fact line: "418 gardens · 37 shared · 1 without an owner · checked 14:02". No primary action: gardens are made by their users |
| `R2` Filter bar | Search "Garden or owner"; State: all · shared · one member · without an owner · leaving; "Last change": any · not for a year |
| `R3` Table | Garden (name) · Owner (name, "and 1 more" with two owners) · Members · Plants (count) · Photos (count) · Space · Last change · State (— / No owner / Leaving on a day) · ⋮ |
| `R4` Foot | "1 to 50 of 418 gardens", pager |

**Acts.** "Set an owner…" on a garden without one: choose among its members, or any user when it has none (dialog,
section 7). "Hand over…" from one owner to another member (the same panel as on the user's page). Open the owner.
There is **no "Open garden"**: the administrator is not a member (UX-3). Where they are, the row says "You are a
member" and links to the garden like any other of theirs.

**States.** Empty: "No garden yet. A user creates one after their first sign-in." By filter: `nothing-found`.
**5 and 500.** At 5 users this is seven rows and rarely opened; it is built with the sharing slices, not before. At
500 "without an owner" and "not changed for a year" are the two filters that pay for the page.
**Narrow.** Garden with owner under it, Space, ⋮.

### 6.5 Storage — `/admin/storage`

**Purpose.** What fills the disk, who grows, what can be freed without asking anybody, and what the limits are.

**Regions.**

| Region | Holds |
|---|---|
| `R1` Header | "Storage". Fact line: "109 GB of 120 GB used · 11 GB free · measured 14:00, every hour". No primary action |
| `R2` The disk | One meter for the whole, then one stacked bar of what PlantLibrary holds, with its table beside it (the chart is never the only way to the numbers): Users' photos · Reference pictures of species ("Shared") · Database · Exports waiting to be fetched · Everything else on this disk · Free. Each row: size, share, change in 30 days. "Everything else" is the disk's used space minus what PlantLibrary can count; when the disk's size is not known the row and the meter read "Not known" and the bar shows PlantLibrary's parts only |
| `R3` Over time | One line chart: used space per day; a select "30 days · 90 days · a year". Under it one sentence, only with 30 days of numbers and real growth: "At this rate the disk is full in about 5 months." A table of the same numbers per week behind "Show as table" |
| `R4` Who | Two views by a tab: **By user** (default) and **By garden**. By user: Name · Space · Share of all photos · Quota · Used % · Change in 7 days · Photos. By garden: Garden · Owner · Space · Change in 7 days · Photos. Sort: largest first; "largest growth first" as the second. The last row is "Shared: reference pictures" so that the column sums to `R2`'s photo rows |
| `R5` Can be freed | A short list, each line with its count, its size and one act: "Unfinished uploads older than a day: 312, 1.4 GB" [Clean up…] · "Exports that ran out: 2, 3.1 GB" [Delete…] · "Accounts that are leaving: 1, 2.1 GB, removed on 23 Jan" [Open the user] · "Reference pictures no plant uses any more: 840, 0.6 GB" [Remove…]. Empty: "Nothing to free." |
| `R6` Limits | "Space per user: no limit" / "5 GB" [Change…] · "Largest photo: 25 MB. Set in the server's `.env` file." (read-only) · "Photo uploads: On" / "Paused for everybody by Alex Example on 24 Dec" [Pause for everybody…] / [Allow again] · "At 80 % and 90 % of the disk you are warned. With less than 5 GB free, photo uploads pause by themselves." |

**Wireframe, 1440 px.**

```
 Storage
 109 GB of 120 GB used · 11 GB free · measured 14:00, every hour

┌ The disk ─────────────────────────────────────────────────────────────────────────────────┐
│ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░░░  91 % used                              │
│ ████████████████████████▒▒▒▒▒▒▒░░░▓▓▓▓▓▓▓▓▓                                               │
│                                            Size      Share    30 days                      │
│ █ Users' photos                            86.3 GB    72 %    +24.1 GB                     │
│ ▒ Reference pictures (shared)               9.8 GB     8 %    +0.2 GB                      │
│ ░ Database                                  1.1 GB     1 %    +0.1 GB                      │
│ ░ Exports waiting                           3.1 GB     3 %    +3.1 GB                      │
│ ▓ Everything else on this disk              8.7 GB     7 %    —                            │
│   Free                                     11.0 GB     9 %                                 │
└───────────────────────────────────────────────────────────────────────────────────────────┘
┌ Over time ────────────────── [30 days ▾] ┐┌ Can be freed ───────────────────────────────┐
│        ╭─────                             ││ Unfinished uploads older than a day          │
│   ╭────╯                                  ││   312 · 1.4 GB                 [Clean up…]   │
│───╯                                       ││ Exports that ran out                         │
│ 25 Nov          10 Dec          24 Dec    ││   2 · 3.1 GB                   [Delete…]     │
│ At this rate the disk is full in about    ││ Accounts that are leaving                    │
│ 2 weeks.               Show as table      ││   1 · 2.1 GB · removed on 23 Jan [Open]       │
└───────────────────────────────────────────┘└──────────────────────────────────────────────┘
┌ Who ──────────────────────────────────────────────────────────────────────────────────────┐
│ [By user] [By garden]                                              Sort: largest first ▾   │
│ Name             Space      Share   Quota    Used    7 days      Photos                    │
│ Kim Example      84.0 GB    87 %    20 GB    420 %   +23.0 GB    14,902                    │
│ Alex Example     21.4 GB    22 %    no limit   —     +0.9 GB      3,811                    │
│ Sam Example       2.6 GB     3 %    no limit   —     0              402                    │
│ …                                                                                          │
│ Shared: reference pictures  9.8 GB                   +0.2 GB      6,120                    │
└───────────────────────────────────────────────────────────────────────────────────────────┘
┌ Limits ───────────────────────────────────────────────────────────────────────────────────┐
│ Space per user      No limit                                              [Change…]        │
│ Largest photo       25 MB. Set in the server's .env file.                                  │
│ Photo uploads       On                                           [Pause for everybody…]    │
│ At 80 % and 90 % you are warned. With less than 5 GB free, photo uploads pause by themselves.│
└───────────────────────────────────────────────────────────────────────────────────────────┘
```

(In the wireframe Kim is over a quota that was set after the photos were there: nothing is deleted by a quota; the
row says 420 % and new photos are refused.)

**Acts.** Change the default quota (side panel: "No limit" or a number in GB; "Applies to everyone without their own
limit: 309 users. 4 of them are above it already and can add no photos until they are below."). Set one user's quota
(from the row's ⋮ or the user's page). Pause and allow uploads. The three clean-ups (section 7).

**States.** Loading: skeleton bar and rows. No numbers yet (first hour after the install): "Space is measured every
hour. First numbers at 15:00." The trend with under seven days of numbers: "The line starts on 24 Dec." (as
Statistics says "History starts here."). Error per region. **Full:** above 90 % `R1`'s fact line carries the word
"Urgent" and `R5` moves above `R3`.

**5 and 500.** At 5: `R4` is five rows; `R3` is the region that teaches something. At 500: `R4` is paged and "largest
growth first" is the sort that finds the 200 GB; `R6`'s default quota is the main tool.

**Narrow.** One column; `R4` keeps Name, Space, 7 days.

### 6.6 Devices — `/admin/devices`

**Purpose.** Which apps talk to this server, how old they are, and which one is in trouble. It answers "may I update
the server?" and "why does that phone not sync?" for the whole server; one person's devices are on their page.

| Region | Holds |
|---|---|
| `R1` Header | "Devices". Fact line: "41 devices of 23 users · this server needs app version 1.4 or newer: 3 are older · checked 14:02" [S] |
| `R2` Filter bar | Search "User or device"; Kind: phone · desktop · web browser; State: too old for this server · refused lately · not seen for 30 days · not seen for a year · blocked |
| `R3` Table | Device (name, kind) · User · App version · Last seen · Last sync · Photos today (only when above 100) · State · ⋮ |
| `R4` Foot | count and pager |

**State of a device**, one word and, where it helps, its reason: Signed in · Signed out · Blocked · Too old for this
server · Refused: space full (photos only) · Refused: the account is blocked · Refused: server error. The reason is
the newest refusal of the last seven days [S]; a refusal older than that is history, not a state.

**Acts.** Sign out… and "Sign out and block…" (section 7). "Forget this device" for one not seen for a year: the row
goes; "It appears again the next time somebody signs in with it."

**States.** Empty: "No device has signed in yet." **5 and 500.** At 5 it is a dozen rows on one screen. At 500 the
filter "too old for this server" before an update is the reason the page exists; from it "Tell their owners…" opens
the notice panel of 6.8 with those users chosen (later slice). **Narrow.** Device with user under it, Last seen,
State.

### 6.7 Server — `/admin/server`

**Purpose.** Does every part run, which versions, what failed, when was the last backup. It is feature `N6`'s page
"Host", moved here. Its values are reported sizes, times and words: never a path's content, a secret or a member's
data (`N6`).

| Region | Holds |
|---|---|
| `R1` Header | "Server". Fact line: "Running · 11 of 12 checks pass · up since 21 Dec 09:14 · checked 14:02". No primary action |
| `R2` Checks | A list, failing ones first. Each line: the part, a word (OK · Needs you · Failing · Not known), one sentence, and at most one act |
| `R3` Backup | "Last backup: today 03:00, 412 MB, to 2 places." · "Restore last checked: Sunday, passed." (`N6-S1`, `N6-S2`) · "Backups are made and restored on the server's machine." with "How to restore" (the guide's commands, to copy). No button starts or restores anything (UX-13, `SYS-GOAL-DEFER-005`) |
| `R4` Versions | Server (version, revision, built on) · Database revision · Contract · Web app build · Sign-in service · Oldest app version that may sync. One line: "Updates are installed on the server's machine" with "How to update". No check for a newer version |
| `R5` Background work | Table by kind of job: Thumbnails · Plant data · Reference pictures · Exports · Removals · Weather (`R-22`, when built): Waiting · Running · Failed in 24 hours · Last finished. Per kind "Retry failed". A failed job opens as a row: when, the reason in words, "a photo in the garden Allotment" (never its name or picture) |
| `R6` Errors lately | Groups, not lines: what went wrong in words · how often in 24 hours · last time · "new since the update" where so. "The full log is on the server's machine: `docker compose logs api`." No log viewer (Paperless 11230; a log holds e-mail addresses) |
| `R7` Addresses and settings | Read-only: the web address, the sign-in address, the photo address, HTTPS on or off, mail configured or not, new users (the mode), the administrator's contact line shown to users [Change…]. Each file value: "Set in the server's `.env` file." Never a secret, a key or a password |
| `R8` Help | "Copy the server report": versions, the checks' words, counts of users, devices and jobs, sizes. No name, no e-mail, no address. The report is shown in a panel before it is copied |

**The checks of `R2`.**

| Part | OK reads | Needs you / Failing reads | Act |
|---|---|---|---|
| Programme (API) | Answers | — (if it did not, this page would not load) | |
| Database | Answers; its revision matches the code | "Is older than the code: the update did not finish." | What to do |
| Photo store | Answers; 11 GB free | "Does not answer." / "91 % full." | Open Storage |
| Sign-in service | Answers | "Does not answer: nobody new can sign in." | What to do |
| Background worker | Last job finished 2 minutes ago | "No job finished for 3 hours; 214 wait." | What to do |
| Web app | The same build as the server | "Older than the server (1.4.2, server 1.5.0)." | How to install |
| Certificate | Valid until 3 Mar | "Runs out in 9 days." / "Not known: this server is reached without HTTPS." | What to do |
| Backup | Today 03:00 | "None reported for 9 days." / "Not known." | What to do |
| Restore check | Sunday, passed | "Failed on Sunday." | What to do |
| Mail | Configured / "Not configured: invitations are links you send yourself." (a state, not a fault) | "Could not send since Tuesday." | Send a test |
| Clock | Server and this browser agree | "Differ by 6 minutes: sign-in can fail." | |
| Plant data providers | 5 of 5 ready | "GBIF does not answer." | Open Sources & imports |

**Wireframe, 1440 px.**

```
 Server
 Running · 11 of 12 checks pass · up since 21 Dec 09:14 · checked 14:02

┌ Checks ───────────────────────────────────────────────────────────────────────────────────┐
│ ▲ Backup              Needs you   None reported for 9 days. The last one: 15 Dec 03:00.    │
│                                                                            [What to do]    │
│ ✓ Database            OK          Answers; its revision matches the code.                  │
│ ✓ Photo store         OK          Answers; 11 GB free.                                     │
│ ✓ Sign-in service     OK          Answers.                                                 │
│ ✓ Background worker   OK          Last job finished 2 minutes ago.                         │
│ ✓ Web app             OK          The same build as the server.                            │
│ – Mail                Not configured   Invitations are links you send yourself.            │
│   … 5 more, all OK                                                          Show all       │
└───────────────────────────────────────────────────────────────────────────────────────────┘
┌ Backup ─────────────────────────────────────┐┌ Versions ──────────────────────────────────┐
│ Last backup      15 Dec 03:00, 398 MB       ││ Server            1.4.0 (fae6bbf), 21 Dec   │
│ Restore checked  Sunday, passed             ││ Database          0014                      │
│ Backups are made and restored on the        ││ Contract          1.9.0                     │
│ server's machine.        How to restore     ││ Web app           1.4.0                     │
└─────────────────────────────────────────────┘│ Sign-in service   Keycloak 26.0             │
┌ Background work ────────────────────────────┐│ Oldest app that may sync   1.3              │
│ Kind          Waiting Running Failed  Last  ││ Updates are installed on the server's       │
│ Thumbnails    0       0       14     13:58  ││ machine.                     How to update  │
│                              [Retry failed] │└─────────────────────────────────────────────┘
│ Plant data    2       1       0      14:01  │┌ Errors lately ─────────────────────────────┐
│ Exports       0       0       0      12 Dec ││ A thumbnail could not be made   14 · 13:58  │
│ Removals      0       0       0      —      ││ A provider did not answer        3 · 09:12  │
└─────────────────────────────────────────────┘└─────────────────────────────────────────────┘
┌ Addresses and settings ───────────────────────────────────────────────────────────────────┐
│ Web address       https://garden.example        Set in the server's .env file.             │
│ New users         By invitation only            Change on Users                            │
│ Your contact line "Alex, 0170 …" is shown to users who are blocked or out of space. [Change…]│
└───────────────────────────────────────────────────────────────────────────────────────────┘
                                                                    [Copy the server report]
```

**States.** Loading: skeleton lines. A check that cannot be made: "Not known" with why, never "OK". The page while
the Server is down does not exist: section 10. **5 and 500.** The same page; at 500 `R5` and `R6` are read daily.
For more (request rates, timings) the Server's `/metrics` is there for a Grafana of the administrator's own; these
pages do not rebuild Grafana. **Narrow.** One column; `R2`'s act moves under its sentence.

**Later, not in the first slices ◆:** "Pause the server for maintenance…": the Server takes no writes, every client
says "The server is paused for maintenance. Your changes stay on this device." and syncs afterwards. Offline-first
makes this cheap for users; it is worth having before the first update with hundreds of users, and not before.

### 6.8 Notices — `/admin/notices`

**Purpose.** Tell everybody one thing, and see what the server told people by itself.

| Region | Holds |
|---|---|
| `R1` Header | "Notices". Fact line: "1 notice shows now · checked 14:02". Primary action: **"New notice…"** |
| `R2` Showing now | Table: Text · Kind (Information / Warning) · For (Everybody / 3 users) · Since · Until · By · ⋮ (Edit… · End now…) |
| `R3` Planned | The same columns for notices whose start lies ahead |
| `R4` Past | The 30 newest ended ones; "Use again…" |
| `R5` Sent by the server | Read-only: the automatic notices of the last 30 days, grouped: "Your space is nearly full: 4 users" · "Signed out by the administrator: 1 user" · "Your account is leaving: 1 user" · "Your export is ready: 1 user" |

**New notice** (side panel). Kind: Information or Warning. Text: one sentence, 160 characters at most, and an
optional second paragraph of 400. From: now, or a day and time. Until: a day and time, or "until I end it". For:
Everybody (first slice); chosen users (later). Three starting texts: "The server is updated on {day} from {time} to
{time}. Your changes stay on your device and sync afterwards." · "Photo uploads are paused. Photos stay on your
device and upload later." · "Please update the app: this server needs version {v} or newer." Below the form a
preview of the banner as web, desktop and phone show it. "Show notice" is the primary.

**What users see** is section 8. An Information notice can be closed per device; a Warning stays until it ends.
A notice reaches a device at its next contact with the Server, and the panel says so: "People who are offline see
it when they next sync."

**States.** Empty: "No notice yet. A notice is one sentence that everybody sees on the web, the desktop and the
phone." **5 and 500.** At 5 the page is used twice a year. At 500 it is the administrator's voice; "For: chosen
users" and "Tell their owners…" from Devices matter then. **Narrow.** Text and Until; the panel is full width.

### 6.9 Activity — `/admin/activity`

**Purpose.** Who did what, when, to whom, and did it work. The memory of the section and the answer to "who blocked
her?".

| Region | Holds |
|---|---|
| `R1` Header | "Activity". Fact line: "Kept for good, without names · checked 14:02". No primary action |
| `R2` Filter bar | Search "User"; By: any administrator · one of them · the server itself · users (their own requests); About: users · space · devices · notices · server · sign-in; Time: 7 days · 30 days · a year · from/to |
| `R3` Table | Time · Who · What (a whole sentence) · Result (Done · Failed: the reason) |
| `R4` Foot | count, pager; "Download as CSV" (later) |

**What is written down.** Every act of an administrator in this section, with its outcome. What users ask for
themselves about their account: export asked, removal asked, removal taken back, a device signed out. What the
server does by itself: uploads paused at 5 GB free, a removal carried out with its counts ("Removed Kim Example: 3
gardens, 1,204 photos, 2.1 GB"), an export deleted when it ran out, a lock after wrong passwords. Sign-ins to the
Administration. **Not** written down: ordinary sign-ins and syncs of users (that is "last seen", a state, not a
history) and anything inside a garden.

A line names people by the name they had then; a removed person stays as "a removed user" ◆, so that the log does
not keep what the removal took away.

**States.** Empty: "Nothing has happened yet." **5 and 500.** At 5: a diary. At 500: filter by administrator and by
user; this is also the list a user's own "what was done to my account" reads from (section 8). **Narrow.** Time and
What; the result as a word at the sentence's end.

## 7. Dangerous acts: the wording and the confirmation

The rules are `Pattern_write_surface`'s: the button that opens the dialog is an outline button; the dialog's title
is the verb and the object; the body names the consequence with its counts and the safer way; Cancel stands first
and has the focus; the confirming button repeats the verb and names the person (research 3.2, point 10). Three
things are added for this section ◆:

1. **What is not lost is said as plainly as what is.** "Nothing is deleted." is a sentence of its own.
2. **An act that cannot be taken back asks for the e-mail typed.** Only one does: "Remove now". Everything else can
   be undone and says how.
3. **A fresh sign-in.** For the acts marked F below, a session older than ten minutes signs in again first
   (UX-4). The dialog opens afterwards with what was chosen.

| Act | Title | Body | Buttons | F | Undone by |
|---|---|---|---|---|---|
| Sign out one device | Sign out "Pixel 8"? | Kim Example must sign in again on this phone. Changes that have not synced stay on the phone and sync after the sign-in. Nothing is deleted. | Cancel · Sign out "Pixel 8" | | signing in |
| Sign out and block a device | Block "Pixel 8"? | This phone is refused from now on, even with the right password. The next time it reaches the server, the app erases its copy of Kim's gardens. Changes that never synced are lost with it. A phone that is off or offline is not reached until then. — *Safer:* Sign out only. | Cancel · Sign out only · Block "Pixel 8" | F | "Allow this device again" on the user's page; erased data comes back by sync, lost changes do not |
| Sign out everywhere | Sign out Kim Example everywhere? | All 3 devices and every browser must sign in again. Changes that have not synced stay on each device. Nothing is deleted. | Cancel · Sign out Kim Example everywhere | | signing in |
| Block | Block Kim Example? | Kim cannot sign in or sync until you unblock. Their 3 devices are signed out now. Gardens Kim shares stay as they are for the other members. Nothing is deleted. Kim is told why at their next try: "This account is blocked. Ask {contact}." | Cancel · Block Kim Example | F | Unblock |
| Unlock | no dialog | toast: "Kim Example can try to sign in again." | | | |
| Make a reset link | Make a link for a new password for Kim Example? | Whoever opens the link can set a new password for Kim, once, within 24 hours. Send it only to Kim, by a way you trust. Kim's present password works until the link is used; then every device of Kim must sign in again. | Cancel · Make the link | F | "Withdraw" on the user's page |
| — its result | A link for Kim Example | the link [Copy] and its QR code — "Valid until tomorrow 14:05, for one use. It is shown only now." | Done | | |
| Take the second factor away | Take Kim Example's second factor away? | Kim signs in with the password alone until they set up a new one-time code or passkey. Kim's devices are signed out. Do this only when you are sure it is Kim who asks. | Cancel · Take the second factor away | F | Kim sets a new one |
| Set a quota below the use | Set Kim Example's space to 20 GB? | Kim uses 84.0 GB. Nothing is deleted. Kim can add no new photos until they are below 20 GB. Plants, tasks and notes keep syncing. Kim is told. | Cancel · Set to 20 GB | | a higher value |
| Pause one user's uploads | no dialog | toast with Undo: "Photo uploads paused for Kim Example. Kim is told." | | | Undo, or "Allow photo uploads" |
| Pause uploads for everybody | Pause photo uploads for everybody? | Nobody can add photos until you allow it again. Photos taken meanwhile stay on each device and upload later. Plants, tasks and notes keep syncing. A notice tells everybody. | Cancel · Pause photo uploads | | Allow again |
| Clean up unfinished uploads | Clean up 312 unfinished uploads? | These are uploads that began more than a day ago and never finished: 1.4 GB. No photo that a user can see is touched. A device that still holds such a photo sends it again. | Cancel · Clean up 312 uploads | | not needed |
| Delete exports that ran out | Delete 2 exports that ran out? | 3.1 GB. Their owners could not fetch them any more. They can ask for a new export at any time. | Cancel · Delete 2 exports | | a new export |
| Remove unused reference pictures | Remove 840 reference pictures? | No plant on this server uses them any more: 0.6 GB. If a plant of that species is added again, its picture is fetched again. No photo of a user is touched. | Cancel · Remove 840 pictures | | fetched again |
| Hand a garden over | Hand "Allotment" over to Sam Example? | Sam becomes the owner. Kim stays a member as editor. The garden's 13.1 GB count to Sam from now on (Sam: 2.6 GB of 20 GB; afterwards 15.7 GB). Both are told. | Cancel · Hand over to Sam Example | | handing back |
| Set an owner for a garden without one | Make Sam Example the owner of "Old allotment"? | The garden has no owner since 3 Dec. Its 0.8 GB count to Sam from now on. Sam is told. | Cancel · Make Sam Example the owner | | hand over |
| Make an administrator | Make Kim Example an administrator? | Kim will see every account, device and size on this server and can block and remove users, you included. Kim will not see inside other people's gardens. Kim is told. | Cancel · Make Kim Example an administrator | F | Remove the role |
| Remove the administrator role | Remove the administrator role from Kim Example? | Kim keeps the account and the gardens and loses the Administration. | Cancel · Remove the role from Kim Example | F | Make administrator |
| Reject a registration (mode `approval`) | Reject kim@example.com? | The registration is removed. Nothing else exists for it. The address can register again. | Cancel · Reject kim@example.com | | registering again |
| Remove a user | Remove Kim Example? | **Now:** the account is closed and Kim's 3 devices are signed out. **On 23 Jan:** Kim's 2 gardens with 2,474 photos (14.0 GB) are removed for good. Until then you can restore everything. — Kim has no export. Only Kim can download their data; ask them first. — In the garden "Hillside" Kim is a member: what Kim wrote there stays with that garden. — Backups keep the data until they rotate out, about four weeks after 23 Jan. Data on Kim's own devices is not touched. | Cancel · Remove Kim Example | F | "Restore the account" until 23 Jan |
| — the same, refused | Kim Example cannot be removed yet | Kim is the only owner of "Allotment", which 2 other people use. Hand it over first, or its members lose it. | Close · Hand over "Allotment"… | | |
| — the same, for an account with nothing | Remove Jo Example? | Jo never signed in and holds no garden. The account is removed now. | Cancel · Remove Jo Example | | adding them again |
| Restore the account | no dialog | toast: "Kim Example's account is open again. Nothing was removed." | | | Remove |
| Remove now | Remove Kim Example's data now? | 2 gardens with 2,474 photos (14.0 GB) are removed at once and **cannot be restored from here**. Backups keep them until they rotate out. To confirm, type Kim's e-mail: `kim@example.com` [ ______ ] | Cancel · Remove now (off until the e-mail matches) | F | **nothing** |
| End a notice now | no dialog | toast with Undo: "The notice is no longer shown." | | | Undo |
| Change how new people get in, to "register themselves" (PL-order: the operator's own act) | Let anybody register? | Everybody who can reach {address} can make an account and use space on this server. Each new user may use {default quota}. You can go back at any time; accounts made meanwhile stay. | Cancel · Let anybody register | F | changing it back |

**The result** is always a toast that says what happened in the past tense and names the person ("Kim Example is
blocked. 3 devices were signed out."), and one line in Activity. When an act has two halves and the second fails
(the Server blocked, the sign-in service did not answer), the toast says exactly that: "Kim Example is blocked on
this server. The sign-in service did not answer: Retry." The state word stays "Blocked", because the half that
protects is done [S].

**Never offered from these pages:** deleting a photo, a plant or a note; removing a garden that still has an owner
(its owner does that in the garden); restoring a backup; emptying a store; removing several users at once.

## 8. For the user

**The rule ◆: a user sees about themselves everything the administrator sees about them**, and what was done to
their account. Nothing about anybody else, nothing about the server except the three lines they need: who to ask,
whether it is backed up, what the administrator tells everybody.

### 8.1 What is new for a user

| Thing | What they see | Web | Desktop | Phone |
|---|---|---|---|---|
| **Their space** | "14.0 GB of 20 GB" with a meter, or "14.0 GB · no limit"; by garden they own; "Member of 1 more garden. Its space counts to its owner." | Settings › Your space | one line in Settings › Account & sync | one line in Settings › Account |
| **Space is short** | at 80 %: a notice, once. At 100 %: "Your space on {server} is full. New photos stay on this device until there is room. Plants, tasks and notes still sync." | banner; the upload control says it | the photo's row: "Waiting: your space on the server is full" | Sync: "3 photos wait: your space on the server is full" |
| **Devices** | every device that signed in: name, kind, app version, last seen; "This browser" / "This phone" marked | Settings › Devices, with the acts | this device's line and "Manage devices on the web ↗" | the same |
| **Sign a device out** | "Sign out…" per device; "Sign out everywhere else" | yes | this device only (exists) | this device only (exists) |
| **A lost device** | "This device is lost…": the dialog of section 7, in the user's own words ("…erases its copy of your gardens. Changes on it that never synced are lost.") | yes | — | — |
| **Password, second factor, browser sessions** | "Password and sign-in ↗": Keycloak's own account pages, straight to the act and back | link | link | link |
| **Download my data** | "Download my data": prepared in the background; "Being prepared. This page tells you when it is ready." Then "Ready: 1.2 GB, until 31 Dec" [Download]. One export at a time. What is in it: every garden they own (plants, places, tasks, notes, plans) as files a programme can read, their photos, their account's facts. Not in it: gardens of other people they are a member of | Settings › Your data | "Download your data on the web ↗" | the same link |
| **Close my account** | the flow of 8.3 | Settings › Your data | link to the web | link to the web |
| **What an administrator did to my account** | the last ten lines: "24 Dec: your space was set to 20 GB." "12 Dec: you were signed out everywhere." No administrator's name at a server with strangers; the contact line instead | Settings › Account | — | — |
| **A notice to everybody** | one banner: the sentence, "from the administrator", the time. Information can be closed on this device; a Warning stays until it ends | below the toolbar, above the page | at the top of the window | at the top of Home; a Warning also on Sync |
| **Who runs this server** | "Administrator: {contact line}" | Settings › Account | Settings › Account & sync | Settings › Server and sign-in |
| **Is it backed up** | "Last backup of this server: today 03:00" or, as a warning, "No backup for 3 days: tell the person who runs the server." (`N6-S4`) | Settings › Account | — | — |

One implementation of the heavy flows, on the web ◆: export and removal are built once, in the Dashboard. The
desktop and the phone open the browser at `/settings#data`. Reasons: a download is a browser's work; removal asks
for a fresh sign-in, which happens in the browser anyway; three implementations of a rare, dangerous flow are three
chances for a wrong word. (If the phone app is ever published in an app store, that store asks for a way to delete
the account from inside the app or by a web address: this link is that address. Publishing is the operator's.)

### 8.2 When the server says no: one sentence per reason, the same on all three clients

The codes are `areas/server.md`'s (6.1, 4.5); the sentences are this file's. Today the desktop says "Check your
connection and try again" and the phone says nothing outside the first sync (`areas/server.md` 6.6).

| Reason | Sentence |
|---|---|
| blocked | "Your account is blocked on {server}. Your changes are kept on this device. Ask {contact}." |
| waiting for approval | "Your registration waits for the administrator. You are let in as soon as they agree." |
| leaving | "Your account is closed and will be removed on 23 Jan. To keep it, sign in on the web before that day." |
| signed out by the administrator, or by themselves elsewhere | "You were signed out on {day}. Sign in again. Your changes are kept on this device." |
| this device was reported lost | after the erasing: "This device was reported lost and its copy of your gardens was erased. Sign in to load them again." |
| space full | the sentence of 8.1 |
| photo uploads paused for everybody | "Photo uploads are paused on {server}. Your photos stay on this device and upload later." |
| the app is too old | "This app is too old for {server}. Update it. Your changes are kept on this device." |
| the account no longer exists | "This account no longer exists on {server}. Your data on this device stays." |

The desktop's library is the user's own file and is never touched by any of these. The phone keeps its waiting
changes through all of them except "lost".

### 8.3 Leaving, as the user walks it

```
Settings › Your data › [Close my account…]

┌ Close your account? ─────────────────────────────────────────────────────────┐
│ Now: you are signed out on all 3 devices and the account is closed.          │
│ On 23 Jan: your 2 gardens with 2,474 photos (14.0 GB) are removed for good.   │
│ Until then you can take it back by signing in.                               │
│                                                                              │
│ You have no download of your data.              [Download my data first]     │
│                                                                              │
│ What stays: what you wrote in "Hillside" stays with that garden.             │
│ The library on your computer and the copy on your phone are yours and are    │
│ not touched. Backups of the server keep your data about five more weeks.     │
│                                                                              │
│                               [Cancel]   [Close my account]                 │
└──────────────────────────────────────────────────────────────────────────────┘
```

- **Blocked while they are the only owner of a shared garden:** the dialog becomes "You cannot leave yet. You are
  the only owner of 'Allotment', which 2 other people use. Hand it over to one of them, or remove it for everybody,
  in that garden's settings." (the handing over is PL-order's sharing design; this dialog only links to it).
- **Confirming** is a fresh sign-in, not a typed word: the user proves who they are.
- **During the waiting time** a sign-in on the web opens one page and nothing else ◆: "Your account is closed. Your
  data is removed on 23 Jan." with **Keep my account**, **Download my data** and **Sign out**. So a person who
  leaves can still take their data along, which `areas/server.md`'s gate must allow for the state `leaving`.
- **Afterwards** nothing: the address can register again and gets an empty account, never the old data.

### 8.4 Settings on the web, amended

`PageContract_Settings.md` (web) says today: no device list (`P-8`), no storage section (`R-6`), three sections.
It becomes six: `#account`, `#space`, `#devices`, `#data`, `#appearance`, `#providers`. "Storage" there meant the
desktop's folders, which a browser has not; "Your space" is space on the server, which a browser user has.

```
 Settings

┌ Account & connection ──────────────────────────────────────────────────────────────┐
│ Name            Kim Example                    Password and sign-in ↗              │
│ E-mail          kim@example.com                                                    │
│ Garden          Allotment · Owner                                                  │
│ Connection      Connected                                                          │
│ Administrator   Alex, 0170 …                                                       │
│ Last backup of this server   today 03:00                                           │
│ Changes by an administrator                                                        │
│   24 Dec   Your space was set to 20 GB.                                            │
│                                                                    [Sign out]      │
└────────────────────────────────────────────────────────────────────────────────────┘
┌ Your space ────────────────────────────────────────────────────────────────────────┐
│ 14.0 GB of 20 GB · 70 %     ▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░                                   │
│ Allotment    2,310 photos   13.1 GB                                                │
│ Balcony        164 photos    0.9 GB                                                │
│ Member of 1 more garden. Its space counts to its owner.                            │
└────────────────────────────────────────────────────────────────────────────────────┘
┌ Devices ───────────────────────────────────────────── [Sign out everywhere else] ──┐
│ This browser           now                                                         │
│ Pixel 8 · Phone        app 1.3.0    2 hours ago       [Sign out…] [It is lost…]    │
│ Study PC · Desktop     app 1.4.0    3 days ago        [Sign out…] [It is lost…]    │
└────────────────────────────────────────────────────────────────────────────────────┘
┌ Your data ─────────────────────────────────────────────────────────────────────────┐
│ Download   None yet.                                        [Download my data]     │
│ Close      Closes the account now and removes its data 30 days later.              │
│                                                             [Close my account…]   │
└────────────────────────────────────────────────────────────────────────────────────┘
 Appearance …   Providers …
```

Later, and only for the user themselves: "What takes my space": the ten plants with the most photo bytes in a
garden they own. It is their own content, so UX-3 does not stand in the way; it is the tool that gets somebody back
under a limit.

## 9. What the design system lacks

Design Configuration `1.23.1`, 30 component contracts, two patterns. The Dashboard has no chart library
(`package.json`: react, react-query, react-hook-form, react-router, zod) and draws its one chart, a horizontal bar,
by hand (`StatisticsPage.tsx`, `BarChart`). Its `Table.tsx` takes columns, rows and a caption, and nothing else.

| # | Needed for | Today | What is missing | Size |
|---|---|---|---|---|
| 1 | Space of a user, the disk | `C-19` Progress: a determinate bar with its value as text | A **meter** member: a measured amount, not a task's progress (`role="meter"`), thresholds at 80 % and 100 % as word and family ("70 %", "Nearly full", "Full"), a value above its maximum ("420 %") drawn as full | S |
| 2 | "What the disk holds" | `C-04` names bar, line, area, donut, strip; four series and a baseline | A **stacked single bar** (parts of a whole) with its table. Four series are enough if the bar groups database and exports as "Other PlantLibrary data" and shows free space as the empty track; the table keeps every row | S |
| 3 | Space over time | `C-04` names the line; no stack draws one | The line on the web, one series, hand-drawn like the bar (no library needed for 365 points); a rule for a **time axis** (first, middle and last label; "The line starts on {date}") and for the sentence under it | M |
| 4 | Every table of the section | `C-03`: sortable headers, row actions, "optional footer"; the Dashboard's table has neither sort nor pages | A **pager** with its sentence ("1 to 50 of 312 users"); sort that the Server does, with its announced state; **which columns stay when narrow**, declared per column; all three in the Dashboard's `Table` | M |
| 5 | The "⋮" of a row | `C-03` forbids a row menu that the keyboard cannot reach; no contract describes a menu | An **action menu** component (button, list of acts, keys, focus return). The garden pages will want it too | M |
| 6 | "Remove now" | `C-11` destructive: Cancel and a confirming button | A **typed confirmation** member: the field, the confirming button off until it matches, the word to type as text and never as placeholder only | S |
| 7 | Invitation link, reset link, server report, a command to copy | — | A **copy field**: read-only value, "Copy", the result "Copied" for assistive technology too; a "shown once" form that warns before the panel closes | S |
| 8 | The administrator's notice on every client | `SH.R10` is the connection banner only; the phone and the desktop have no such region | A **notice region** in all three shells: its place, the order against the connection banner (connection first), one notice at a time with "1 of 2", closing an Information on this device | M, three platforms |
| 9 | 5.2 | `Pattern_screen_anatomy` § Web knows one sidebar | The **Administration form of the shell** as an amendment (`SH.R1`, `R4` to `R6`, `R8`, `R9` inside `/admin`), and the garden sidebar's entry with its count | S |
| 10 | The sidebar | `assets/nav-icons/`: 18 drawings | Nine more: administration, overview, users, gardens, storage, devices, server, notices, activity | S |
| 11 | State words | `C-16` maps words to the 12 status icons | The new words in its table: Blocked `key`; Locked, Too old, Warning `warning`; Waiting, Leaving `waiting`; Removal failed `error`; Urgent `critical`; Note `info`. No new drawing | S |
| 12 | Every number | no rule for sizes; relative time appears only in single copy keys ("Synced 5 min ago") | Two **copy rules** in the conduct rules: sizes (UX-18) and times (relative for seven days, then a date; the exact time in tooltip and accessible name); and "Not known" instead of 0 or a dash for what could not be measured | S |
| 13 | A dangerous act after a fresh sign-in | `Pattern_write_surface` has no step that leaves the page | One paragraph: the round trip to the sign-in service keeps what was chosen and opens the dialog afterwards; cancelling it changes nothing | S |
| 14 | A notice's start and end | `C-06` has a date input; no time | Date with time, typed, in the user's zone, said beside it | S |
| 15 | Checks, "Needs you", tiles | `C-22` status icon with a word, `C-15` cards, rows | Nothing new: they are compositions. The page contracts name them. A tile that is one link needs its whole sentence as accessible name | — |
| 16 | Empty regions | `nothing-here`, `nothing-found` | Nothing new | — |

All of it is additive: a minor version of the design, one design step in SharedContracts with its Gallery pages
before any page is built (as `SC1-P03` and `SCGP2-P01` do it). Items 4 and 5 are worth having for the garden pages
whether or not the Administration is built.

## 10. What a web page cannot do for an administrator

Honest, with the situation in which it matters and what serves instead. None of it is a reason for pages in the
desktop app: that app has the same reach as the browser (UX-2; `areas/server.md` section 11 says the same from the
Server's side).

| # | It cannot | When it matters | Instead |
|---|---|---|---|
| 1 | **Be there when the Server is down.** No API, no page; a failed migration, a full disk and a stopped database look the same: nothing loads | B5, the worst hour of B2 | Caddy still serves the web app's files. A static page "The server does not answer" with the three commands (`docker compose ps`, `logs`, the guide's check `smoke.py`) costs nothing and is the only help in that hour. Then the machine |
| 2 | **Let anyone in when the sign-in service is down** | Keycloak stopped, or its database | The machine. Signed-in apps keep working offline |
| 3 | **Update the server**, roll an update back, restart a part | B5 | The guide's commands on the machine. A container that replaces itself needs the Docker socket: root on the machine for whoever breaks into the web app |
| 4 | **Restore a backup**, or start one | after a disaster | `restore.sh` on the machine. The page shows when the last backup was reported (`N6`) and the command. Mealie shows what a web restore does to an install |
| 5 | **See or enlarge the machine's disk**: what else fills it, where the backups lie, moving the data to a larger disk | B2 | The machine. `areas/server.md` found that up to 11 kept backups each hold every photo, on the same disk by default: the page can say "Everything else on this disk: 62 GB" and not what it is, unless the backup service reports its size |
| 6 | **Reach a device that is off or offline**: erase a lost phone now, make an app update, deliver a notice | B7, B5 | It happens at the device's next contact. The dialogs say so. The phone's own lock is the only protection until then |
| 7 | **See inside a device**: its waiting changes, its error, its clock, its storage | B3 | The device's own Sync page and "Copy report", sent by the user |
| 8 | **See a request that never arrived**: a wrong address in the app, a certificate the phone does not trust (`R-9`), a home network that blocks | B1, B3 | The page can only say "nothing from this device reached the server since …". The setup guide's section on certificates |
| 9 | **Help an administrator who lost their own sign-in**, or make the first one | the lonely bad day | A command on the machine (`areas/server.md`: `make_admin.py`; Keycloak's `bootstrap-admin`, with Keycloak stopped) |
| 10 | **Change what the server's files set**: addresses, secrets, the mail server, the certificate, the largest photo | setup, moving house | `.env` and a restart. The page shows the values that are not secret, read-only |
| 11 | **Work at all on a plain-HTTP install at home** ◆ | the simplest household install | `areas/server.md` AS-D12 keeps the administrative routes off there, because password and cookie would cross the network readable. The Administration entry then leads to one page: "The Administration needs HTTPS. How to set it up." This makes the guide's HTTPS chapter the first step of every admin story |
| 12 | **Show the log** | a fault nobody understands | It shows grouped errors with counts. The lines are on the machine; they hold addresses and names |
| 13 | **Send a message to somebody outside the apps** without a mail server | an invitation, a new password, "your account is leaving" | The administrator copies the link or the password and sends it themselves. The page says "this server sends no e-mail" where it matters |
| 14 | **Take data back that has left**: from backups (they rotate out after about five weeks), from other members' shared gardens, from the user's own computer and phone | B6 | Said in the dialogs, on both sides |
| 15 | **Carry a very large download reliably**: one file of 200 GB through a browser | an export of a huge account | The export comes in parts of 2 GB at most; for the rare giant, a command on the machine |
| 16 | **Tell the administrator when nobody looks**: a web page does not ring | the backup that stopped a week ago | With a mail server: one mail a day while a line is Urgent (later). Without: the count on the sidebar entry the next time they garden. Nothing calls out to a push service (it would cost or publish) |
| 17 | **Look into a garden to settle a quarrel or judge a picture** | a complaint about a member at a server with strangers | A choice, not a limit (UX-3). The garden's owner acts inside the garden; the administrator can block an account. If the operator ever opens a server to strangers, this is the first rule to think over again |

What follows for the plan: one **host script** beside the compose file is part of this feature, small and early:
check everything, make an administrator, show the last backup, print the restore and update commands
(`areas/server.md` slices `A` and `C`; `N6-S1`). And one **static page**. A desktop application is not.

## 11. What the pages need from the Server

For ADMIN-LEAD, against `areas/server.md` section 9 (read at its state "complete"). The server file names most of
it; this table only says which page stands on which piece, and what is still missing there.

| Page | Needs | In `server.md` |
|---|---|---|
| Overview | counts, space, disk, "what needs attention" as a list with since-when, severity and kind; the put-aside table | `GET /overview`; put-aside named in its section 12 |
| Users | search, state filter with **counts per state**, sort by name, last contact, space, created; pages; the registration mode | `GET /users`; counts per state not named |
| User | identity and sign-in facts, devices, gardens with size and members, open acts, the acts with their two-half state | `GET /users/{id}`, `/devices`, `/gardens`, `POST …/acts` |
| Gardens | all gardens with owner, members, counts, size, last change; filter "no owner" | `GET /gardens` gives the largest and the ownerless; the full paged list is not named |
| Storage | sums by kind, by user, by garden; growth per day for a year; what can be freed, each with count and size; the limits | `GET /storage`; the daily history and the clean-up acts are not named |
| Devices | all sign-ins with kind, name, version, last contact, last sync, the newest refusal; photos today | `user_client`, `sync_refusal_day`; a route for all devices is not named; name and version need the new header `PlantLibrary-Client` |
| Server | the checks with word, sentence and time; versions; jobs by kind; grouped errors; non-secret settings; the report | `GET /health` (its section 5), `request_error_hour`, `job_schedule`, `service_check` |
| Notices | notices to all and to one, from/until, `GET /me/notices` | its section 12: table `notice` |
| Activity | the log with filters and pages; a user's own slice of it | `GET /audit`; `GET /me/…` for the user's slice is not named |
| User side | `GET /me/usage`, `/me/devices`, `DELETE /me/devices/{id}`, export and removal for oneself, the three acts open to a `leaving` account (8.3) | usage and devices named; the leaving account's three acts are a difference (section 13) |
| All clients | one code per refusal (8.2) | its 6.1 and 4.5 |

## 12. The order of building, as the pages see it

The lead plans; this is what the pages ask for. Each step is useful alone.

| Step | What a person can do afterwards | Pages | Stands on (`server.md` slice) |
|---|---|---|---|
| 0 | Nothing visible: the design step (section 9, the page contracts, the Gallery pages, the shell's amendment) and the Server's ground | — | `A`, `B` |
| 1 **See** | The operator's first three questions: who is registered, how much space, when last online; is all well | Overview (with "Needs you" for checks, disk, backup), Users, User (read-only), Storage (read-only), Server | `C`, `D`; `N6-S1` for the backup line |
| 2 **Act** | Lost phone, blocked user, forgotten password, a limit, a word to everybody | the acts on User; Notices; Activity; the user's own Devices and "Your space" in Settings; the refusal sentences on all three clients | `E`, `F` |
| 3 **Leave** | Download my data, close my account, hand a garden over, a garden without an owner | "Your data" in Settings; "Their data" on User; Gardens | `G`; PL-order point 8 |
| 4 **Many** | Hundreds of users without pain | the modes `approval` and `open` on Users; Devices as its own page with filters; the trend chart; CSV; notices to chosen users; maintenance pause; a read-only second role | PL-order point 9 |

A household is served after step 2. "Invite a person" and the reset link belong to step 2 and stand on PL-order's slice `A-1`.

## 13. Where this file and `areas/server.md` differ: this file's answer

`areas/server.md` section 12 lists the differences as it read this file at 23:30. Where I followed it, the text
above is already changed.

| Point | Outcome here |
|---|---|
| Passwords | **Followed** that it must be in the page; the links to Keycloak's console are gone. Of the two ways on the table I take PL-order's one-time reset link over `server.md`'s temporary password (UX-10 says why). The lead decides; the dialog of section 7 changes by one sentence |
| The full disk | **Followed.** Less than 5 GB free instead of 95 % |
| The log's keeping | **Followed.** For good, without names (UX-16) |
| Sign in again after | **Followed.** Ten minutes |
| Export | Both files now say: only the user (UX-9). Its cost, which `server.md` names, is answered in 8.3: a leaving account can still sign in to one page and fetch its data |
| The waiting time before a removal | **Followed:** 30 days, as `server.md` and PL-order say. "Remove now" stays, for the day the disk is full |
| A lost device | The same rule in both: erasing is an act of its own on one device, never part of blocking a person. Here it is called "This device is lost…" for the user and "Block this device…" for the administrator. No client can do it today; until it can, the act signs out only and its dialog loses the sentence about erasing |
| **The administrator's account** | **Open, for the lead.** `server.md` AS-D1 to AS-D5: always a separate account with its own sign-in, cookie and second factor; made by a script on the machine only. UX-4 wanted a role on a normal account. I accept the separate sign-in for everything that *acts*. What I ask to keep is the **daily glance** (4.1): a gardener who is also the administrator must see "Server: 2 things need you" without signing out and in again. Proposal: `N6`'s host status (`PI-19`: e-mails named in the Server's environment may read it) feeds the count on the garden sidebar's entry and nothing else; a click on the entry leads to the administrator's own sign-in. Two steps: **see** with the gardener's account, **enter** with the administrator's |
| — what that changes in the pages | Administrators are not rows of Users. Users gets a small region "Administrators" (name, last sign-in, second factor set) with "Administrators are made on the server's machine. How"; "Make an administrator" leaves section 7; "Take the administrator's right away" stays. An administrator has no garden, so the sidebar's "← {garden}" becomes "Sign out of the Administration" |
| The default limit | "No limit" here, 10 GB for new accounts there (AS-D8). A number; the Storage page prints what is set |

**Against FEAT-PL-ORDER's design** (`PL-order/DESIGN.md`, points 8 and 9, read at 23:33). Followed: invitations as
links, the three ways in, the reset link, no confirmed address, 30 days, the word "Close my account", several
owners. Two differences for the lead:

| Point | PL-order | Here | Recommendation |
|---|---|---|---|
| Where a user closes their account | Settings on all three clients (slices `A-3`, `A-4`, `A-5`) | built once, on the web; phone and desktop open that page (8.1) | The web. The desktop and the phone would each need the export beside it, the list of gardens to hand over and the fresh sign-in; a link costs a line |
| A leaving account | every sign-in is ended for 30 days | it may sign in to one page: keep my account, download my data, sign out (8.3) | Here. Otherwise a person who closes the account before the download has lost the right to their data for good, and "take it back" needs the administrator |

Not designed here, on purpose: registration, `/join`, `/reset`, inviting somebody into a garden, switching between
gardens (FEAT-PL-ORDER); the backup service (`N6`); how the Server stores or checks anything (`areas/server.md`).

STATUS: complete
