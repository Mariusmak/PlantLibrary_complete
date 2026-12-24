# Administration — the proposal

For the operator. Written 2026-12-24 by session ADMIN-LEAD with two more sessions (the Server's side, the pages).
Your order: an admin section in which you see everything about the registered users (who, how much space, when last
online, and much more) and can do everything an administrator needs, for many users; web if that is enough, else the
desktop app; a separate account would be fine.

Nothing was built. This is the plan. The detail is `DESIGN.md`; every choice with its reason is `DECISIONS.md`
(`R-A1` to `R-A47`); the plan lines for the driver are `QUEUE_LINES.md`.

## 1. The answers first

**Web or desktop?** **The web alone.** A section "Administration" in the web app, at `/admin`. The desktop app can do
nothing here that a browser cannot: it talks to the same server over the same network. A few things no web page can
do, for example making the very first administrator or restoring a backup. Those are **one command on the server's
machine**, not a second app. Section 4 lists them.

**A separate account?** **Yes, always.** An administrator is an account of its own, with a second factor (a code from
an app, or a security key) and a session of one hour. It owns no garden. If you garden and administrate, you have two
accounts, and your gardening account can show you one line: "Administration: 2 things need you".

**What comes first?** Three repairs that should not wait for the pages (section 6). Then the three things you asked
for by name: who is registered, how much space they take, when they were last online.

**What needs your word?** Section 7. Nothing is removed, published or paid for by this plan.

## 2. What you see and can do, page by page

Nine pages. A household needs four of them (Overview, Users with User, Storage, Server); those are built first.
The drawings of every page are in `areas/ux.md`, section 6.

**Overview.** One sentence at the top: "All is well" or "2 things need you". Below it the list of what needs you, each
line with one button: "The photo disk is 91 % full", "No backup was reported for 9 days", "2 registrations wait",
"The garden Old allotment has no owner". Then four tiles (server, users, space, devices) and, in a household, every
user in a small table. A line can be put aside for a week unless it is urgent.

**Users.** Everybody who is registered: name, e-mail, state, **last online**, number of devices, gardens, **space**,
registered since. Search, filters ("not seen for 90 days", "waiting", "blocked"), sorting. How people get in, with its
switch (by invitation, with your yes, or freely: the three ways of the registration design). "Invite a person…" gives
you a link to send. The list of those who wait for your yes. A small region shows the administrators.

**User.** Everything about one person on one page:

- **Sign-in:** can they sign in, are they locked after wrong passwords, when did they last sign in, is a second factor
  set. Acts: unlock, send a **reset link** for a forgotten password, take a lost second factor away.
- **Devices:** each sign-in (web, desktop, phone) with when it was last online and when it last synced. Acts: sign one
  out, sign out everywhere.
- **Space:** how much, of what limit, by garden. Acts: set a limit, pause photo uploads.
- **Gardens:** which they own and which they are a member of, with size and members. Act: hand a garden over.
- **Their data:** whether they asked for a download of their data, and whether the account is leaving.
- **History:** every act on this account.
- **Account acts:** block (nothing is deleted), sign out everywhere, remove (section 5).

**Gardens.** Every garden by name with owner, members, counts and size. Its use: a garden whose owner is gone gets a
new one, chosen among its members. You cannot open a garden.

**Storage.** What fills the disk: users' photos, reference pictures of species, the database, downloads that wait,
everything else on the disk, free. Who takes how much and who grows fastest, by user and by garden. What can be freed
without asking anybody (unfinished uploads, downloads that ran out). The limits: space for each new user, and the
rule that with less than 5 GB free the server takes no new photo, so that the database never stops. Later a line over
time with "at this rate the disk is full in about 5 months".

**Devices.** Every app that talks to the server: kind, later its name and version, last online, last sync, why it was
last refused. It answers "may I update the server?" and "why does that phone not sync?".

**Server.** Does every part run (database, photo store, sign-in service, background worker, certificate, clock); the
**last backup and the last tried restore**; the versions of every part; background work that failed, with "Retry";
errors grouped by kind; the addresses and settings, read-only; the state of each plant-data provider (ready, needs a
key, switched off, never the key). Backup, restore and update are not started from here: the page shows the command.

**Notices.** One sentence to everybody, shown as a banner on web, desktop and phone: "The server is updated on Sunday
from 20:00." The server also tells one person what was done to their account.

**Activity.** Who did what, when, to whom, and did it work. Every act of every administrator, every sign-in to the
Administration, and every time an administrator opened one person's page. Nobody can change it, you included. A second
tab shows sign-in and security: failed sign-ins, locks, refused tries at the Administration.

**What your users get from it.** In their Settings on the web: their own space and limit, their own devices with
"sign out", "Download my data", "Close my account", who runs the server, when it was last backed up, and every act an
administrator took on their account. On all three apps: a plain sentence when the server says no ("Your account is
blocked on this server. Your changes are kept on this device. Ask Alex."). Today the desktop says "Check your
connection" and the phone says nothing.

## 3. What an administrator never sees

**Numbers, never content.** You see who, when and how much: accounts, devices, times, counts, sizes, and a garden's
name. You never see a plant, a note, a place or a photo of a garden you are not in. There is no "sign in as this
user". If somebody needs help inside their garden, they add your gardening account as a member and remove it
afterwards.

This is what makes it safe to give the Administration to a second person. One line on the Overview keeps it honest:
whoever runs the machine can reach all of its data anyway.

No address of a device is stored: "last online" is a time and a kind of app, not a place.

## 4. What a web page cannot do

| It cannot | Done by |
|---|---|
| Make the first administrator; help one who lost the password or the second factor | a command on the machine: `admin.py make-admin`, `recover-admin` |
| Restore a backup, start one, update the server, restart a part | the scripts that exist; the page shows the state and the command to copy |
| Be there when the server itself is down | a plain page "The server does not answer" with three commands; `admin.py status` |
| Work at home without HTTPS | `admin.py status` answers the daily questions; the page says how to set HTTPS up |
| Show the log files or a secret | the machine |
| Reach a phone that is off; take data back from a device | nothing. The pages say so |

None of it is a reason for pages in the desktop app. It would need the same rights over the same network.

**At home without HTTPS the Administration is off.** The administrator's password and session would cross the home
network readable. This makes the setup guide's HTTPS chapter the first step for anyone who wants the pages.

## 5. The account, and how it is protected

- **The first one** is made on the machine: one command asks for a name and an e-mail and prints a temporary password
  once. The first sign-in replaces it and sets the second factor. There is no default administrator and no password
  in a file. On your installation nothing changes until you run that command.
- **A page never makes an administrator.** A page can end another administrator's right, never one's own and never
  the last one's. So a stolen session cannot make itself a second door.
- **Two administrators are recommended.** A lost second factor is then repaired by the other one in a minute.
- **Before a dangerous act you sign in again** if your sign-in is older than ten minutes: block, remove, reset link,
  take a second factor away, end an administrator's right, open registration to everybody.
- **A garden's owner is not an administrator.** An owner decides about their garden. An administrator decides about
  the server. Neither right opens the other's doors.

**Removing a person is never done at once.** "Remove" closes the account now and sets a date 30 days ahead. Until then
one click brings everything back, and the person can still sign in on the web to download their data. A garden that
other people use never goes with its owner: it is handed over first. Only an invitation, or an account that never
signed in, goes at once.

**Your existing accounts are protected.** Every account that exists when this arrives is marked: no page can start
its removal, and it gets no space limit. Taking the mark off is a command on the machine.

## 6. What comes first

Eight steps. Each is useful alone; none needs a mail server, a paid service or a public address.

| Step | Afterwards | Size |
|---|---|---|
| 0 **Ground** | Nothing to see. Three repairs: (1) the sign-in service's own control panel can be reached from wherever the server can be reached today: it is closed to the outside; (2) the server uses the database's all-powerful user today: each part gets its own, smaller one; (3) the sign-in service is brought to its current release | middle |
| 1 **Out means out** | A blocked person is out at once. Today they keep the web for up to 12 hours. "Last online" starts to be recorded: every week before that is a week without history | middle |
| 2 **The door** | An administrator exists and can sign in. `admin.py status` answers on the machine | middle |
| 3 **See** | **Your three questions: who is registered, how much space, when last online.** And: is all well | large |
| 4 **Act** | Invite, let in, block, sign out, reset link; the log; users see their own devices | large |
| 5 **Limits** | A limit for each person; a full disk stops photos and nothing else | middle |
| 6 **Leave** | Download my data, close my account, hand a garden over | large |
| 7 **Tell, and many** | Notices to everybody; devices by name and version; growth over time | middle |

**Steps 0 and 1 should not wait for the pages.** They are worth doing even if you want nothing else of this, and step
0 should be done before people can register themselves.

A household is served after step 4. Two things from the other plans help early: the backup service that reports to
the server (idea N6; without it the Overview's most important line reads "Backup: not known"), and the registration
design's invitation and reset link (step 4 stands on them).

How it is proved: with a real sign-in service and a real server, a test tries every administrative address as a
normal user, as a garden owner and with a forged role, and must be refused every time, with nothing changed. The
whole is walked in a real browser on an installation built from nothing, with made-up people only.

## 7. What needs your word

**To veto** (the full list is `DECISIONS.md`; these are the ones you would feel):

1. An administrator is always a separate account, made on the machine only (`R-A7`, `R-A9`).
2. Numbers, never content; no "sign in as" (`R-A16`).
3. Every look at one person's page is written down, and the person can read what was done to their account
   (`R-A18`, `R-A19`).
4. New accounts get 10 GB for photos unless you say otherwise; existing accounts have no limit (`R-A26`).
5. Removal waits 30 days and no page has "remove now" (`R-A30`).
6. The Administration is off without HTTPS (`R-A6`).
7. A forgotten password is a link you send, not a password you tell (`R-A24`).
8. Of idea N6, "an administrator is an e-mail address in a settings file" is replaced by the account of this plan;
   its backup service and weekly restore check are kept (`R-A44`).

**Only you decide; nothing here needs it to be useful:**

1. **Removing the files of deleted photos.** Found: the server never removes a file from the photo store today, also
   not when its photo is deleted. The plan counts and shows them. Removing them 30 days after the deletion is a switch
   that stays off until you turn it on.
2. **Opening registration to everybody, or the server to the internet.** A server for strangers needs more: proof of
   an e-mail address, protection against robots, legal texts, a way to report a member, backups in another place.
   `DESIGN.md` 13.2 describes it. It is not planned.
3. **A mail server.** Without one, links are copied and sent by hand. Nothing waits for it.
4. **Emptying a lost phone from afar.** Not planned: it also destroys what never reached the server.
5. **Fewer full copies in the backups.** Found: the backup keeps up to 11 full copies of all photos, on the same disk
   by default.

## 8. The files

| File | Holds |
|---|---|
| `PROPOSAL.md` | this |
| `DESIGN.md` | data, contract, Server, web, the machine, security, edge cases, the proof, the steps with size and risk |
| `DECISIONS.md` | 47 choices with reasons; ◆ marks what you can veto; the table of where the two area sessions differed |
| `QUEUE_LINES.md` | the plan lines for each suite's queue, and which lines of the other plans change |
| `areas/server.md` | how the Server does it, with every trap found |
| `areas/ux.md` | the work of an administrator, every page drawn, every sentence of every dangerous act |
