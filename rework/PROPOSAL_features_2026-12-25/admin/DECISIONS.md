# Administration — the choices

Session ADMIN-LEAD, 2026-12-24. For the operator's order of about 23:15 ("an admin section, e.g. as dashboard").
Each line is the option I recommend, taken so that the work can go on. **◆** marks what changes product behaviour,
security, privacy or a contract: say no to a line and it is changed before anything is built.

The areas' own choices are `areas/server.md` (AS-D1 to AS-D12) and `areas/ux.md` (UX-1 to UX-18). Where the two
differed, the line says which one stands. The design is `DESIGN.md`; the section in brackets is where a choice is
worked out.

## Where

| Id | Choice | Reason |
|---|---|---|
| R-A1 ◆ | **The web is the only place.** A section "Administration" in the Dashboard under `/admin`, its routes under `/api/v1/admin`. No administration in the desktop app or on the phone. (UX-1, UX-2, `server.md` 11) [3] | The desktop app speaks to the same Server over the same network: it can do nothing a browser cannot. A second place would be a second set of rights to guard, and it would bring administration to bearer tokens, which R-A10 forbids. |
| R-A2 ◆ | **What a web page cannot do is one command on the server's machine**, `deploy/household/admin.py`, with a handful of verbs: `status`, `make-admin`, `end-admin`, `recover-admin`, `realm-step`, `export`, `unprotect`. Backup, restore and update keep the scripts they have. [10] | These acts must work when the Server, the sign-in service or the administrator's own sign-in is broken. Only the machine is there then. One entry is easier to remember than five files. |
| R-A3 ◆ | **The web never starts a backup, a restore or an update, and never asks the internet whether a newer version exists.** It shows what the machine reported and the command to copy. (UX-13; `SYS-GOAL-DEFER-005` kept; `PI-20` kept) | Each of the three needs the Docker socket or a destructive script: root on the machine for whoever breaks into a web page. A version check is a call to outside. |
| R-A4 | The existing page "Admin review" (one garden's conflicts and failed jobs) is renamed **"Review"**; its address `/admin-review` stays. (UX-1) | Two different things would be called "admin". |
| R-A5 | When the API does not answer, the web server shows **a static page** with the three commands to run on the machine. (`ux.md` 10, point 1) | It is the only help in the worst hour and costs one file. |
| R-A6 ◆ | **Administration works over HTTPS or on the machine itself (`localhost`), never over plain HTTP on the home network.** There the entry leads to one page "Administration needs HTTPS", and `admin.py status` answers the daily questions. No switch turns this off. (AS-D12) | The administrator's cookie must be `Secure`. Over plain HTTP the password and the cookie cross the network readable. |

## Who

| Id | Choice | Reason |
|---|---|---|
| R-A7 ◆ | **A separate account, always.** An administrator is a row in a new table `server_admin`. It is not a `user_profile`, owns no garden and is a member of none. A person who gardens and administrates has two accounts. (AS-D1 stands; UX-4 "a role on a normal account" does not) [4] | The operator named it. A phone, a desktop or a garden session that is stolen is then never an administrator's session. Nothing in the garden code has to learn about administrators. |
| R-A8 ◆ | **Two keys.** A request is an administrator's only with a role `plantlibrary-admin` in a token made for the client `plantlibrary-admin` **and** a live row in `server_admin`. The role alone opens nothing. (AS-D2) | Checked in Keycloak's documentation: the right `manage-users`, which the Server's own service account needs for blocking and reset, can also hand out that role. So the role must never be enough. |
| R-A9 ◆ | **An administrator is made on the machine only** (`admin.py make-admin`), and the Server's own database user has no right to add a row to `server_admin`. A page can end another administrator's right; never one's own, never the last one's. (AS-D3, made stricter) | A hole in a page, or a stolen administrator session, can then not make a new administrator. Who can run a command on the machine owns everything on it already. |
| R-A10 ◆ | **The door:** a second factor is required (one-time code or security key, set at the first sign-in); every sign-in is fresh; the session lasts one hour, lives in a cookie of its own and as a row the Server can end; never a bearer token, never "stay signed in". (AS-D4, AS-D5) [4.2] | One account that can block everybody needs more than a password. A row in the database is what makes "sign this administrator out now" possible; today's 12-hour session cannot be ended. |
| R-A11 ◆ | **Asked again before a dangerous act:** block, remove, reset link, take a second factor away, end an administrator's right, change how people get in. A sign-in older than ten minutes signs in again first; the dialog opens afterwards with what was chosen. (`ux.md` 7; `server.md` 7.4) | An unlocked browser left alone for a moment must not be enough for these. |
| R-A12 ◆ | **A garden's owner is not an administrator, and an administrator is nobody in a garden.** Administrative routes never read garden roles. Garden routes refuse the administrator's cookie. [4.5] | The two rights answer different questions: "may you change this garden" and "may you run this server". Mixing them is how an owner ends up reading other gardens. |
| R-A13 ◆ | **The daily glance.** An administrator can name their own gardening account. That account sees one line in the garden's sidebar, "Administration: 2 things need you", and nothing else; a click leads to the administrator's sign-in. (asked for in `ux.md` 13; replaces the e-mail list of `PI-19`) [9.2] | A gardener should notice a stopped backup without signing in twice a day. A count tells no secret. The link is set from inside the Administration, not by an e-mail address anybody could register. |
| R-A14 | **Two administrators are recommended.** While there is one, the Overview says so and how to make the second. | A lost second factor is then repaired by the other one in a minute, and not on the machine. |
| R-A15 ◆ | **The first administrator.** New installation: the setup guide's last step, `admin.py make-admin`, asks for a name and an e-mail and prints a temporary password once, on the machine's own terminal; the first sign-in must replace it and set the second factor. No default administrator, no password in `.env`. This installation: the same command, once, after the ground slice. Until then nothing changes: the Keycloak console with the bootstrap password stays the way in, on the machine. [4.3] | A default password is the most common way into self-hosted software. |

## What an administrator sees

| Id | Choice | Reason |
|---|---|---|
| R-A16 ◆ | **Numbers, never content.** Accounts, sign-ins, times, counts, sizes, and a garden's name. Never a plant, a note, a place, a plan or a photo. No "sign in as this user". The Overview says in one line that whoever runs the machine can reach all of it anyway. (UX-3, AS-D6) [5] | It is what makes the section safe to give to a second person. The sentence about the machine keeps it honest. |
| R-A17 ◆ | **Support without a back door:** the user adds the helper's ordinary account to the garden as a member and removes it afterwards (the sharing of FEAT-PL-ORDER). The Administration has no support mode. | The user sees who is in the garden and decides it. Nothing new to build or to guard. |
| R-A18 ◆ | **A log no administrator can change.** Every act with its result, every sign-in to the Administration, every opening of one person's page, and what the Server does by itself. Ids, not names. The database refuses a change or a delete of a line, each line carries the hash of the one before, and the Server's database user may only add. Kept for good; a removed person reads "a removed user". (UX-16, `server.md` 7.5) [5.3] | An administrator who can clean the log is not watched by it. Without names in it, keeping it for ever keeps nothing the removal took away. |
| R-A19 ◆ | **A user sees about themselves what the administrator sees about them**, and every act on their account with its day ("24 Dec: your space was set to 20 GB"), in Settings on the web. (`ux.md` 8) | Nobody is administrated behind their back. It also saves questions. |
| R-A20 ◆ | **No address of a device is stored by PlantLibrary.** "Last online" is a time and a kind of app. The sign-in service keeps its sign-in events for 30 days, with the address; the Administration shows from them counts and times, and the address only of failed sign-ins. (UX-5, AS-D11) | The address of a phone says where a person was. A failed sign-in's address is what an administrator needs to see an attack. |
| R-A21 ◆ | **"Last online" is taken from the sign-in itself**, not from a device list: the token says which app and which sign-in session; the Server writes the time at most every five minutes. The device's own name and the app's version arrive later, by an optional header. Only the newest time is kept, no history of contacts. (`server.md` 3) [6.2] | Checked: `client_device.last_seen_at` is never written, and sync carries no device id. The token is there on every request today, for all three clients, without a client change. |

## What an administrator can do

| Id | Choice | Reason |
|---|---|---|
| R-A22 ◆ | **One gate for every request:** each account has a state (`active`, `waiting`, `blocked`, `leaving`) and a time before which no sign-in counts. A refusal is `401` with a `code` that says why. (`server.md` 6.1) [8.2] | Today a blocked person keeps the web for up to 12 hours (`S7` of the security review, whose "look again" date this feature is). All three clients already do the right thing on a 401; the phone repeats a 403 for hours. |
| R-A23 ◆ | **Block is one act** on both sides: the Server refuses at once, then the sign-in service is told; if it does not answer, the act stays open and is repeated. What takes a right away is done on the Server first; what gives one back, in the sign-in service first. (UX-7, `server.md` 6.3) | A half-done act is then always the stricter one. |
| R-A24 ◆ | **A forgotten password is a one-time link** (`/reset#…`, 24 hours, FEAT-PL-ORDER's) that the administrator copies and sends themselves. No temporary password is built. "Take the second factor away" is an act of its own. (UX-10 and FEAT-PL-ORDER stand; `server.md` 6.2's temporary password does not) | No password ever passes an administrator's eyes or a chat. One way, not two. |
| R-A25 ◆ | **Space: every byte stands in exactly one row.** A garden's photos count for its owner; with several owners for the one who has owned it longest; after a hand-over for the new one. Reference pictures of species belong to nobody: one row "Shared". (UX-6, AS-D7) | Sums that do not add up are the first thing an administrator stops trusting. A photo has no uploader in the data, and should not need one. |
| R-A26 ◆ | **A limit stops new photos only.** Plants, tasks and notes always sync. Setting a limit below what is used deletes nothing. Accounts that exist when this arrives have no limit. New accounts get 10 GB unless the administrator says otherwise on the Storage page. (AS-D8 stands; UX's "no limit by default" does not) | Rows are small; refusing them would break offline-first for nothing. With self-registration, and with owners who may invite, a server without any default fills up by itself. |
| R-A27 ◆ | **With less than 5 GB free the Server takes no new photo**, says so to the apps with a code of its own, and puts it first on the Overview. The administrator can also pause photo uploads for one person or for everybody. (AS-D9; UX followed) | A full disk stops the database, and then everything. A fixed amount fits a small disk and a large one; a percentage fits neither. |
| R-A28 ◆ | **Files of deleted photos.** Checked: the Server never removes a file from the store today. Removing the file 30 days after its photo was deleted is a switch, **off** until the operator turns it on. The page shows how much waits. Unfinished uploads older than seven days and exports that ran out are cleaned by a button, never by themselves. | Deleting anything a user once made is the operator's word. An unfinished upload is no photo anybody can see, and the device sends it again. |
| R-A29 ◆ | **How people get in is FEAT-PL-ORDER's design** (`invitation`, `approval`, `open`; point 9). The Administration holds the switch, the list of those who wait, and the invitation that needs no garden. Nothing of it is designed here a second time. | One design for one thing. |
| R-A30 ◆ | **Removing a person is a state, not an act.** "Remove" closes the account at once and sets a date 30 days ahead; until then one click brings everything back. No page has "Remove now" (UX's does not stand). Only an invitation, a registration that still waits, or an account that never signed in goes at once: it holds nothing anybody made. (AS-D10, UX-8) [8.7] | The operator's rule for this feature. A full disk is helped by pausing uploads and by the clean-ups, not by a quick delete. |
| R-A31 ◆ | **A leaving account can still sign in on the web, to one page:** download my data, sign out, and, when they closed the account themselves, keep my account. (`ux.md` 8.3 stands; `server.md`'s plain refusal is widened for these three calls) | Otherwise a person who closes the account before the download has lost their data, and the way back would need the administrator. |
| R-A32 ◆ | **Accounts that exist when the feature arrives are protected:** no page can start their removal. Taking the protection off is `admin.py unprotect` on the machine. | Nothing of this may touch the operator's existing data, also not by a second administrator's mistake. |
| R-A33 ◆ | **A shared garden never goes with a person.** A removal is refused until every garden with other members has another owner. A garden left without an owner gets one from the administrator, chosen among its members; that is the only thing an administrator ever does to a garden. (`server.md` 6.5; FEAT-PL-ORDER 8, `last_owner`) | The other members' work is not the leaving person's to take along. |
| R-A34 ◆ | **Only the user fetches their export.** The administrator sees that one exists, its size and its state. Its content is the garden archive of feature `N15`, one for each garden they own, and a file with the account's facts. For an account that cannot sign in, `admin.py export` writes it to a folder on the machine. (UX-9 stands) | An export an administrator can open is "sign in as" by another door. One archive format for leaving and for moving house. |
| R-A35 ◆ | **Closing one's account and downloading one's data are built once, on the web.** The desktop and the phone open that page. (`ux.md` 8.1; changes slices `A-4` and `A-5` of FEAT-PL-ORDER) | A download is a browser's work, and the act asks for a fresh sign-in, which happens in the browser anyway. Three copies of a rare, dangerous flow are three chances for a wrong word. |
| R-A36 ◆ | **A lost phone:** sign that phone out, refuse it, and send a reset link. The user can do the first two themselves in Settings. **Erasing the phone's copy from afar is not planned**: described in `DESIGN.md` 12, for the operator's word. | An erase also destroys changes that never reached the Server. That is deleting a user's data at once. |
| R-A37 | **Acts are counted:** at most 30 an hour, 5 removals and 10 reset links a day for each administrator. The counter is the one module FEAT-PL-ORDER builds for sign-in tries. | A stolen session must not be able to empty a server in a minute. |
| R-A38 ◆ | **Provider keys: their state only** (ready, needs a key, switched off, and what a provider reports as used). Never shown, never edited in the web. (`OD-08`, `SYS-GOAL-DEFER-015`, `SYS-SEC-SECRET-006` kept) | Decided already. A key in a web form is a key in a browser's memory and in a log. |
| R-A39 | **Notices:** the administrator writes one sentence to everybody, shown as a banner on web, desktop and phone; the Server tells one person what was done to their account. No chat. (UX-11) A later slice. | An update or a paused upload needs one voice. |
| R-A40 | **One list "Needs you"** on the Overview, from a fixed set of conditions; a line can be put aside for seven days unless it is urgent. (UX-12) | It answers "is all well" in one look, and it cannot grow into a second log. |
| R-A41 ◆ | **An app that is too old is shown, never refused.** | A rule of the V2 programme: an app of today keeps working against a newer Server. |
| R-A42 | **A rule lives on the page whose numbers it changes** (default space on Storage, how people get in on Users). No settings page. What the server's `.env` sets is shown read-only and says so. (UX-14) | A page of forty switches is where a wrong one is set. |

## The ground, and what is replaced

| Id | Choice | Reason |
|---|---|---|
| R-A43 ◆ | **Three repairs come first, before self-registration opens and before any administrative route exists:** the sign-in service's own console is closed to the outside; the Server, the sign-in service and the migrations each get a database user of their own, none of them the superuser; Keycloak is brought to its current release. With them an idempotent step that changes a running realm. (`server.md` 7.1, 13) [8.1] | All three were checked at the source. Today the console that can change every account is reachable from wherever the server is reachable, and a hole in the API is a hole into the sign-in service's tables. |
| R-A44 ◆ | **Feature `N6` ("the host looks after itself") is taken in, in part.** Kept as written: the backup service with its status file and second folder (`N6-S1`), the weekly restore check (`N6-S2`), the backup line in every member's Settings. Replaced: "an administrator is an e-mail in the environment" (`PI-19`) by R-A7 to R-A9; the route `GET /host/status` and the page "Host" by the Administration's health route and its page "Server"; `last_seen_at` by R-A21. [16] | With registration open and no proof of an address, anybody could register a listed e-mail. One page for the server's state, not two. |
| R-A45 ◆ | **A photo can be swapped after it was accepted** (`S5` of the security review; its "look again" date is "gardens can be shared"). It is closed in the limits slice, before the mode `open` may be switched on. | Its date has come with FEAT-PL-ORDER. A limit that can be passed by swapping a file is no limit. |
| R-A46 | **A public service is described, not planned** (`DESIGN.md` 13.2): proof of an e-mail address, protection against robots, legal texts and consent, rules for how long what is kept, a way to report a member, backups in another place, a review of the tables all gardens share. | Offering the server to strangers is publishing: the operator's decision. Everything planned here is useful in a household without it. |
| R-A47 | The feature's key is **`FA`**, its slices `FA-S0` to `FA-S7`; queue ids from `P61` in each prefix. Plan acts on Opus 5.6 at high effort, at xhigh where sign-in, the gate, rights or removal are planned. No Fable line. | `ADM` is taken (the phone's design migration). A wrong cut here costs days, not weeks: the slices are small and each is useful alone. |

## Where the two areas differed, in one place

| Point | `server.md` | `ux.md` | Stands | Line |
|---|---|---|---|---|
| The administrator's account | always separate | a role on a normal account | separate; the glance is kept another way | R-A7, R-A13 |
| A forgotten password | temporary password, shown once | one-time link | the link | R-A24 |
| Waiting time | 30 days | 14, then 30 | 30 | R-A30 |
| "Remove now" | none | kept, with the e-mail typed | none | R-A30 |
| An account that holds nothing | 7 days | at once | at once, only if it never signed in or still waits | R-A30 |
| A leaving account | refused everywhere | one page | one page | R-A31 |
| Who fetches an export | the user; the administrator for a blocked or leaving account | only the user | only the user; the machine for the rest | R-A34 |
| Default limit for new accounts | 10 GB | none | 10 GB | R-A26 |
| Full disk | less than 5 GB free | 95 %, then followed | 5 GB | R-A27 |
| The log | for good, no names | 400 days, then followed | for good | R-A18 |
| Asked again after | 10 minutes | 5, then followed | 10 | R-A11 |
| Erasing a lost phone | only as an act of its own | on its next contact | not planned | R-A36 |
| Unfinished uploads | removed by themselves after 7 days | a button, older than a day | a button, older than 7 days | R-A28 |

## What only the operator decides

None of these is needed for the feature to be useful. Each is designed around.

1. Turning on the removal of deleted photos' files (R-A28).
2. Taking the protection off an existing account, and ending a waiting time early. Both only on the machine (R-A32).
3. The mode `open`, and a server that strangers can reach (R-A29, R-A46).
4. A mail server. Without one, links are copied and sent by hand; nothing waits for it.
5. Erasing a lost phone's copy from afar (R-A36).
6. Keeping fewer than eleven full copies of the photos in the backups (a finding, `DESIGN.md` 17).
