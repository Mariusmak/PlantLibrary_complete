# Decisions of the feature design "more useful features", 2026-12-24

Each is the option this session recommends, with its reason. ◆ marks what changes product behaviour, security, privacy
or a contract: the operator may veto it; silence means it stands. The ids `PI-nn` are this file's own; the Workspace
line `SY2-P31` (`QUEUE_LINES.md`) records them as decision files with minted `D-` ids, marked "for review".
The features are in `FEATURES.md` (same folder), headings `N1` to `N15`.

**Nothing here needs money, a paid service or a key, a public address, a deleted volume or image, or the operator's
own photos or library.** Where a feature could have used one of them, it was designed around it (N2, N6, N7, N13) or
left out (section 3 of `FEATURES.md`).

## The whole

| Id | Decision | Reason |
|---|---|---|
| PI-01 | Fifteen features are accepted, in the order of `FEATURES.md` section 2; N1 to N6 are the core. Cut from the bottom | N1 to N6 change every week of every user and cost about a third of the whole (42 plan acts and roughly 110 batches, 750 to 800 USD at 5 USD a step, if all is built) |
| PI-02 | They join the V2 program as features N1 to N15, in the packages `System_V2_Implementation` that exist or are planned. No new package, no new prefix | One program and one package per suite keep the queues and the gate as they are |
| PI-03 | Nothing of this stands before the P0 repairs and the V1 lines. N3, N4, N5 and N6 need no contract of another feature and are queued as soon as their package exists; the rest by its "Queue when" | The runbook's order holds; these four are cheap and felt at once |
| PI-04 ◆ | Every contract change is announced first and is additive (`D-2026-12-24-85`); no word is added to an existing enum; new things are new fields or new entities. If a `v1-final` client cannot ignore a new entity type in the pull, the plan act stops and asks | V2 scope, rule 5: a breaking change is the operator's decision |
| PI-05 | Plan acts run on Opus at high. `SC2-P31` (the series contract) runs at xhigh, on Opus and not on Fable | A wrong series contract costs four suites weeks, but its design is fixed in `FEATURES.md` N1: the act has to check it, not invent it |
| PI-06 | The extraction batches of N11 part 2 run on Sonnet | Session rule 1: work a script checks completely |

## By feature

| Id | Decision | Reason |
|---|---|---|
| PI-07 ◆ | **N1.** A repeat is a new entity `care_series` with two rule shapes (every *n* days; in months on a day), an active season and an anchor. No RRULE text. The column `recurrence_rule` stays unused | Two shapes cover garden care and can be tested completely in four code bases; a general rule language cannot |
| PI-08 ◆ | **N1.** The device that closes a task makes the next one, with an id derived from the series and the occurrence number; the first close to reach the Server counts and the Server's next task wins | Works offline, and two devices cannot make two tasks |
| PI-09 ◆ | **N1.** A plan is suggested from the species and taken with one tap; no task is made unasked. A learned rhythm is offered with one button; it is never applied silently | A product that fills the list by itself is switched off; one that changes a rhythm by itself is not trusted |
| PI-10 ◆ | **N1.** A garden gets a time zone; "today" is the garden's day on the Server and every client | Closes `WD-19`; a container in UTC shows yesterday's tasks as due today until one or two at night |
| PI-11 ◆ | **N1 changes a planned slice.** `F4-S4` ("own tasks with repeat": `SV2-P01`, `SC2-P03`, `AN2-P03`) takes the series of N1 and designs no repeat of its own. `SC2-P31` is planned before `SC2-P03`, or `SC2-P03` cites it | One repeat in the product, not two |
| PI-12 ◆ | **N2.** Weather gives advice; it never closes or moves a task. Indoor and greenhouse places get none. Defaults: 8 mm in three days, 10 mm coming, 30 °C; a garden can change them | Wrong advice dries a plant out; the user's tap stays the act |
| PI-13 ◆ | **N2.** No new data leaves the house: the request of R-22 is unchanged but for one more value in the answer (rain). Evaporation is computed on the Server from temperatures and the rounded latitude | The privacy decision R-22 is not widened |
| PI-14 ◆ | **N2.** A place gets `shelter` (open, covered, indoors, greenhouse), inherited from its parent | The one fact that decides whether rain counts; the free text `location_type` cannot carry it |
| PI-15 ◆ | **N3.** The widget shows task and plant names on the home screen, nothing on the lock screen, and nothing after sign-out | A widget without names is useless; a phone of the household is not a public place |
| PI-16 | **N4.** One find route on the Server for web and phone; the desktop searches locally with the same result table | The desktop must work without a server |
| PI-17 | **N5.** A list of small repairs per client; a line that a P2 batch already repairs is struck. The desktop's automatic backup waits for `PY1-B37` | No second owner for a finding; no schedule on top of a backup that can be unrestorable (audit D-3) |
| PI-18 ◆ | **N6.** The nightly backup is a service of the household compose that works over the network: no Docker socket, nothing on the host, no elevation. `backup.sh` stays | A backup that depends on a hand-written cron line is the backup that is missing on the day |
| PI-19 ◆ | **N6.** A host admin is an account whose e-mail the Server's environment names. Nobody is one by default; the route is 404 for everyone else. The web shows status and starts nothing | No new role in Keycloak; `SYS-GOAL-DEFER-005` (the web never starts a backup) is kept |
| PI-20 ◆ | **N6.** The weekly restore check restores into a scratch database beside the real one and drops that scratch database. It never touches a volume or the real database. No check for a new version | A backup is proved only by a restore; calling out would announce the install |
| PI-21 ◆ | **N7.** The hand-over is paper or a PDF first. No link for the sitter. A plant's personal notes are on the sheet only when the owner ticks it. A membership with an end date comes later and only with members | A link needs a server reachable from outside: publishing, the operator's. A note may be private |
| PI-22 ◆ | **N8.** The Server stamps who did an act from the token and ignores what a client says. Every member of a garden sees every member's acts in it; the Members page says so | The purpose of the feature; a client cannot be trusted with a name |
| PI-23 | **N9.** The year is added up from events at the moment it is asked for; nothing is stored. Not on the phone | `SYS-GOAL-DEFER-007` stays (no snapshot table); statistics are excluded on the phone |
| PI-24 ◆ | **N10.** The product records problems; it gives no diagnosis and no remedy | A wrong remedy is a harm; a diagnosis would need a picture to leave the house |
| PI-25 ◆ | **N11.** Assumed: the household wants German. Plant names in the device's language come first (M); the German UI comes after the V1 tag (XL). English stays. **If the household is content with English, strike part 2** and keep part 1 | Nobody was asked; part 1 is worth it either way (the phone's main act is typing a plant's name), part 2 is the costliest item of this file |
| PI-26 | **N12.** Stages of a sowing use the status and event words that exist; a plant gains origin, lot, mother and counts. No money on a seed lot | PI-04; the contract keeps money off the Server on purpose |
| PI-27 ◆ | **N13.** The feed is read by a long random key in the address, one per member and garden, kept as a hash, shown once, revocable, read-only, titles and dates of one garden. One entry per day, kind and place. The Settings text says that only a calendar fetching from the device reaches a home server | The usual form of a calendar feed; a secret in a URL is acceptable only for so little |
| PI-28 ◆ | **N14.** Assumed: a member without an Android phone exists or will. The web keeps what was last read, for reading only; it is removed at sign-out and not kept on a "shared computer". No push | `SYS-NONGOAL-004` (no offline editing in the browser) is kept. **If everyone has an Android phone, strike N14** |
| PI-29 ◆ | **N15.** An import always makes a new garden; nothing is merged or overwritten. Deleting a garden or an account is not part of it | A merge can destroy records; deleting user data is the operator's |

## What only the operator can decide, and what was done instead

| Would need | Feature it would have given | Done instead |
|---|---|---|
| A photo leaving the house and the operator's own key | Naming a plant from a photo (`SYS-GOAL-DEFER-008`) | Not designed. The other session's label scan reads text on the device |
| A mail account | A weekly e-mail, an alarm to the operator when a backup fails | N6 shows it on the web; N13 puts tasks into the calendar |
| A server reachable from outside | A link for the sitter, a cloud calendar's subscription | N7 on paper; N13 for calendars that fetch from the device |
| Deleting user data | "Delete my account", "delete this garden" | Not designed; N15 gives the copy that comes before any deletion |

## Assumptions this design rests on

- The household is German-speaking (PI-25) and may have a member without an Android phone (PI-28): guesses.
- R-22 is built as planned (`SC2-P04`, `SV2-P03`): N2 needs its town, its job and its kept forecasts.
- Task create by push (`SV2-P01`) and the members of a garden (`SV2-P01`, `SC2-P03`) are built as planned: N1 and N8 need them.
- The other session's design (`../PL-order/`) was not finished when this was written. If it puts an author on a log
  entry, a time zone on a garden, or a repeat on a task, the plan acts of N8 and N1 take its field and drop their own.
- Hargreaves' formula for evaporation (N2) is stated from memory of FAO Irrigation Paper 56; the plan act checks it
  against the paper before a vector is written.
