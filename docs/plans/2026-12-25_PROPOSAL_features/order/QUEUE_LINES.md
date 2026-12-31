# Queue lines for the operator's order of 2026-12-24

34 plan lines in the form of a suite's `implementation/QUEUE.md` (eight cells, nine pipes, no `|` in a note). Each
starts one session that calls `plan-batch` with the package of its prefix and writes at most four batches. The design
they plan from is `G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md`; the decisions are
`DECISIONS.md` beside it (`R-23` to `R-55`), the planner matrix is `PARITY.md`.

**How to use them.** Add a line to its suite's queue in a commit of that suite, while no step of that suite runs, at
the place named. A line is added only when its "Queue when" holds, every id in its `requires` stands in a queue, and
its prefix is in that suite's `scripts/gate.toml` `[records]`. Ids are `P20` to `P30` in each prefix: the runbook's
ids are below 20, the ideas session's begin at 31, the admin plan's at 61. No line holds a lock: a plan act reads and
writes files. The batches' models and locks are set by each plan act under session rule 1.

**Models.** Opus 5.6 at high as a rule. Opus at xhigh for `SC2-P20`, `SV2-P21`, `SV2-P22`, `PY2-P21`, `AN2-P24` (sync
contract, sign-in, isolation). Fable 5.2 at xhigh for one line, `SCGP2-P20`: the contract of own objects fixes an entity, its
scope, an id rule and a drawing vocabulary for three renderers at once; a wrong cut is paid in the contract, the
Server, two clients and the phone's map, which is weeks.

**Checked** with the driver's own parser and view (`scripts/orchestrator/suites.py`, `drive.py`, imported, nothing
started) by `check_lines.py` beside this file. Its result is in `STATUS.md` and at the end of this file.

## The order over all suites

| Step | Lines | What the operator can use after their batches | Queue when |
|---|---|---|---|
| 0 | `PY1-P20` | The desktop picks its garden from a list; two gardens can no longer mix in one library | **today** |
| 0 | `SY2-P20`, `SC2-P21`, `SC2-P20` | (nothing yet) decisions filed, page contracts and announced contract steps | **today** |
| 0 | the runbook's `SV1-P05`, `AN1-P05`, `WD1-P04`, `PY1-P12` | (nothing yet) the V2 packages of Server, phone, web and desktop | **today**: every line below waits for one of them |
| 1 | `AN2-P20` | Phone: a new plant with several photos in 7 taps | `AN1-P05` is done |
| 1 | `WD2-P20` | Web: a second garden | `WD1-P04` is done |
| 1 | `WGP2-P20` | Web planner: no step lost on a reload or a lost connection | `WGP1-P04` is done |
| 1 | `SV2-P20`, then `SC2-P22` | (Server and contract for step 2) | `SV1-P05` and `SC2-P20` are done |
| 2 | `AN2-P21`, `WD2-P21`, `PY2-P20` | Harvest with amount and undo on all three; a new name offline; printed QR labels | the batches of `SC2-P22` are built |
| 2 | `AN2-P22` | Phone: NFC tags and QR codes | the batches of `SC2-P22` and of `AN2-P20` are built |
| 2 | `AN2-P23` | Phone: read a label | the batches of `AN2-P20` are built |
| 2 | `AN2-P24` | Phone: gardens and accounts cannot mix; switch in 2 taps | `AN1-P05` is done |
| 3 | `SV2-P21`, then `SC2-P23` | (Server and contract for sharing) | `SV2-P20` is done |
| 3 | `WD2-P22`, `AN2-P25` | Share a garden by link, members, roles, archive, leave | the batches of `SC2-P23` are built |
| 3 | `PY2-P21`, then `PY2-P22` | Desktop: a second garden as its own library; create and invite | `PY1-P12` is done and the batch of `PY1-P20` is built |
| 4 | `SV2-P22`, then `SC2-P24`, then `WD2-P23` | Register by invitation; the one-time reset link | the batches of the admin plan's ground line `SV2-P61` are built |
| planner | `SCGP2-P21`, then `WGP2-P21`, `PYGP2-P20` | Align, distribute, guides | `GP2-A` is built on each client |
| planner | `WGP2-P22`, `PYGP2-P21` | The remaining gaps of the matrix | `GP2-A` is built on each client |
| planner | `SCGP2-P20`, `SVGP2-P20`, `SCGP2-P22`, then `PYGP2-P22`, `WGP2-P23` | Own objects | the catalogue's batches are built |

**Can be queued today** (the prefix exists; every required id stands in a queue or is one of these four): `SY2-P20`, `SC2-P21`, `SC2-P20`, `PY1-P20`. With them, queue the runbook's package lines `SV1-P05`, `AN1-P05`, `WD1-P04` and `PY1-P12` now.
They come **earlier** than the runbook's target order has them, because every line of the order waits for one of them:

| Runbook line | Its place now | The runbook's place |
|---|---|---|
| `SV1-P05` | the Server's queue has no open line: it runs at once | behind `SV1-B00` (done) |
| `AN1-P05` | before `ADM1-P02`, behind the repair batches `AN1-B27` to `AN1-B29` | last, behind `AN1-B10` |
| `WD1-P04` | behind `WD1-B27`, before `WDM1-B51` | behind `WDM1-B36` |
| `PY1-P12` | directly behind `PY1-P06` | near the end, behind `PY1-P11` |


**What stays in front:** the repair lines `PY1-B38`, `AN1-B25` to `AN1-B29`, `WGP1-B14`, `WD1-B25` to `WD1-B27`, and
`GP2-A` on both planner clients (`SCGP1-P01`, `PYGP1-P02`, `WGP1-P04`). **What gives way:** the picture batches of
`SV1-P05` (behind the batches of `SV2-P20`), the phone's `ADM1-P02` and `ADM1-P04`, every other V2 line.

## Workspace

- **`SY2-P20`**. Queue when: now. Place: at the end of the queue, before `SY2-P31` of the ideas session.

  ```
  | todo | SY2-P20 | plan | opus | high | - | SY1-P04 | Take the design of the operator's order of 2026-12-24 into the V2 program: G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, nine points (planner parity, own objects, align, a new plant on the phone, scan a label, NFC and QR, harvest, several gardens, accounts). (1) Record the decisions R-23 to R-55 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DECISIONS.md as decision files of System_V2_Implementation, each marked as taken under the operator's standing order to choose the recommended option, for review; list the ones marked with a diamond on one page for a veto. (2) Add the nine points with their slices and the suite that owns each to SCOPE.md, and the standing rule of heading Point 8: several gardens that no data of one garden appears in another. (3) Name in SCOPE.md the runbook lines the design changes (heading The slices in order of use, What gives way). It plans no batch. Risk M. |
  ```

## SharedContracts

- **`SC2-P21`** (page contracts). Queue when: now. Place: behind `SCGP1-P01`.

  ```
  | todo | SC2-P21 | plan | opus | high | - | SY2-P20 | Plan into System_V2_Implementation one design step with its gallery pages for the pages that the operator's order of 2026-12-24 adds or changes (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md), in at most four batches ordered by use: (1) the phone's new-plant flow, the camera for several photos with the Plant and Label switch, the Saved sheet and the harvest sheet (headings Point 4: a new plant on the phone 4.2 and 4.3, Point 7: harvest); (2) tags and codes on the phone, the label print dialog on desktop and web, the web page of a code, the label-reading sheet (Point 6: NFC and QR, Point 5: scan a label); (3) gardens on the three clients: picker, Gardens in Settings, members, invitations, join, archived gardens, the desktop's Switch garden (Point 8: several gardens 8.3); (4) accounts: the account form on join, reset, the first page of a new account, the hints on the sign-in page (Point 9: accounts 9.3). An exclusion of page-contracts/android/EXCLUSIONS.md that the order lifts is changed with a decision file. No route and no schema changes here. Their lines stand directly behind this line. Risk M. |
  ```

- **`SC2-P20`** (the announced steps). Queue when: now. Place: behind `SC2-P21`.

  ```
  | todo | SC2-P20 | plan | opus | xhigh | - | SY2-P20, SC2-B02 | Plan into System_V2_Implementation the announced contract steps of the operator's order of 2026-12-24 from G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading What must be added to SC1-P05 and SCGP1-P01 (the table of seven), in at most three batches after contract 1.12.0, each announced as D-2026-12-24-85 says and none served: (1) plant_event with quantity as a JSON number and unit, its push actions update and delete; the entity plant_code; the optional sync_id of POST /plant-profiles; the word label in the announced field organ with the reader's rule for an unknown word; the catch-up rule for a client that learns a new field or entity, with its decision file (headings Point 7: harvest, Point 6: NFC and QR, Point 4: a new plant on the phone); (2) gardens: rename, archive and restore, members, leave, invitations by link, lookup and accept, the refusal codes (Point 8: several gardens 8.3); (3) accounts: the registration mode a client can read, the registration call, the reset redeem (Point 9: accounts 9.3). The administrator's routes are not planned here: they are the design of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/. Additive only; no new word in an enum that a 1.x client reads. Their lines stand directly behind this line. Risk H: sync and sign-in. Opus at xhigh. |
  ```

- **`SC2-P22`** (contract step for `SV2-P20`). Queue when: `SV2-P20` is done (planned). Place: behind the batches of `SC2-P20`.

  ```
  | todo | SC2-P22 | plan | opus | high | - | SV2-P20 | Plan into System_V2_Implementation the contract step for the Server's batches of line SV2-P20 (the operator's order of 2026-12-24, G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, headings Point 4: a new plant on the phone, Point 6: NFC and QR, Point 7: harvest, Point 9: accounts 9.3): export, diff, what was announced becomes served, the regenerated clients for Python, TypeScript and Kotlin, the list of consumers. One batch; it requires the Server's batches of that line. Replaces the harvest part of SC2-P03. Risk M. Their lines stand directly behind this line. |
  ```

- **`SC2-P23`** (contract step for `SV2-P21`). Queue when: `SV2-P21` is done (planned). Place: behind `SC2-P22`.

  ```
  | todo | SC2-P23 | plan | opus | high | - | SV2-P21, SC2-P22 | Plan into System_V2_Implementation the contract step for the Server's batches of line SV2-P21 (several gardens; G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens): export, diff, what was announced becomes served, the regenerated clients, the list of consumers. One batch; it requires the Server's batches of that line. Replaces the member part of SC2-P03. Risk M. Their lines stand directly behind this line. |
  ```

- **`SC2-P24`** (contract step for `SV2-P22`). Queue when: `SV2-P22` is done (planned). Place: behind `SC2-P23`.

  ```
  | todo | SC2-P24 | plan | opus | high | - | SV2-P22, SC2-P23 | Plan into System_V2_Implementation the contract step for the Server's batches of line SV2-P22 (registration and the reset link; G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 9: accounts 9.3): export, diff, what was announced becomes served, the regenerated clients, the list of consumers. One batch; it requires the Server's batches of that line. Risk M. Their lines stand directly behind this line. |
  ```

- **`SCGP2-P21`** (align: vectors). Queue when: `SCGP1-P01` is done (the package exists). Place: behind the batches of `SCGP1-P01`.

  ```
  | todo | SCGP2-P21 | plan | opus | high | - | SCGP1-P01 | Plan into Garden_Planner_V2 slice AL-0 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 3: align: the shared vectors plan_snap (a moving box, other boxes, zoom; the expected offset and guides; snap distance 8 px; a corner before an edge or centre before the grid; across and down solved apart; the box around a rotated outline) and plan_align (a selection; the expected positions for align left, centre, right, top, middle, bottom, distribute across and down, same width, same depth, flip of polygons and lines; locked objects stay), at least 40 cases, and the look of a guide as one role with its gallery page. No field and no route. One batch. Risk L. Their lines stand directly behind this line. |
  ```

- **`SCGP2-P20`** (own objects: the contract). Queue when: the batches of `SCGP1-P01` are built. Place: behind `SCGP2-P21`.

  ```
  | todo | SCGP2-P20 | plan | fable | xhigh | - | SCGP1-P01*, SY2-P20 | Plan into Garden_Planner_V2 slice OB-1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects (2.3 to 2.5): announce the garden's entity plan_object with its fields and limits; the rule that a placed copy is a plan_shape of kind symbol whose symbol_id is u- and the object's id as 32 hex characters; the reserved prefix u-, held by the bundle's check; the drawing as a list of at most 64 primitives (rect, ellipse, polygon, line) with the eleven paint roles, as a schema of the catalogue bundle; the reader's rules for an unknown word; what an older client does; retire and the refusal in_use; at least 12 drawings as vectors with the expected outline at three sizes. No word is added to an enum and plan_shape does not change. The picture object and the SVG import (OB-6) are named as later steps, not planned. At most two batches. Risk H. Fable at xhigh: entity, scope, id rule and a drawing vocabulary for three renderers are fixed at once, and a wrong cut is paid in the contract, the Server, two clients and the phone's map. Their lines stand directly behind this line. |
  ```

- **`SCGP2-P22`** (own objects: contract step). Queue when: `SVGP2-P20` is done (planned). Place: behind the batches of `SCGP2-P20`.

  ```
  | todo | SCGP2-P22 | plan | opus | high | - | SVGP2-P20 | Plan into Garden_Planner_V2 the contract step for the Server's batch of line SVGP2-P20 (own objects; G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects): export, diff, what was announced becomes served, the regenerated clients, the list of consumers. One batch; it requires the Server's batch of that line. Risk M. Their lines stand directly behind this line. |
  ```

## Server

- **`SV2-P20`** (first share). Queue when: `SV1-P05` and `SC2-P20` are done. Place: directly behind `SV1-P05`, before the batches that line wrote.

  ```
  | todo | SV2-P20 | plan | opus | high | - | SV1-P05, SC2-P20 | Plan into System_V2_Implementation the Server's first share of the operator's order of 2026-12-24 (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md), in at most three batches, each requiring the announced batch of SC2-P20 that it serves: (1) a user exists from the first valid token on any client, the e-mail no longer unique and refreshed at sign-in, the creation refused where the admin plan's gate says so once it exists (heading Point 9: accounts 9.3; audit finding SV-08, which leaves SV2-P01); the optional sync_id of POST /plant-profiles with the same answer to a repeated call (Point 4: a new plant on the phone 4.3); quantity and unit on plant_event, update and delete by push and by REST (Point 7: harvest 7.3); (2) the entity plant_code with sync, REST and the lookup inside the asking account's gardens only (Point 6: NFC and QR 6.3); two more seeded test users in the dev realm. Each batch ends with its SV-OPENAPI row. Their lines stand directly behind this line, before the open batches of SV1-P05. Proof as the design's sections 4.5, 6.4 and 7.5 say, on PostgreSQL and the seeded stack. Risk H: sync and sign-in. |
  ```

- **`SV2-P21`** (several gardens). Queue when: `SV2-P20` is done (planned). Place: behind the batches of `SV2-P20`.

  ```
  | todo | SV2-P21 | plan | opus | xhigh | - | SV2-P20, SC2-P20 | Plan into System_V2_Implementation several gardens on the Server (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens 8.3 to 8.5; slice G-2), in at most three batches, each requiring the announced batch of SC2-P20 that it serves: (1) rename, archive and restore, the repaired list, members, role change, leave, the last-owner rule, and the isolation matrix over every garden route of the OpenAPI export, in which a missing route fails; (2) invitations by link: the table, the token rules (32 random bytes, only the hash stored, one use, 7 days, revocable, roles viewer and editor only), lookup and accept for an account that exists, and a rate limit of 10 tries in 10 minutes for the two token routes. The limiter is built once: if the admin plan's ground line SV2-P61 has built it, use that one. No route deletes a garden. Replaces the member part of SV2-P01. Their lines stand directly behind this line. Risk H. Opus at xhigh: a mistake shows one garden's data in another. |
  ```

- **`SV2-P22`** (registration, reset link). Queue when: the batches of `SV2-P61` (the admin plan's ground: the realm step, the service client, the settings row) are built and `SV2-P21` is done. Place: behind the batches of `SV2-P21`.

  ```
  | todo | SV2-P22 | plan | opus | xhigh | - | SV2-P21, SV2-P61* | Plan into System_V2_Implementation slice A-1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 9: accounts (9.3 to 9.5): registration with the three modes invitation, approval and open in the settings row, invitation the default; a garden invitation may create an account when the second switch allows it; the account is made in Keycloak through the service client plantlibrary-server and the user on the Server in one step that holds or is taken back; the password policy through the realm step; the redeem of a one-time reset link that ends every sign-in of the account; logs free of password and token; both pages off on plain HTTP. Keycloak's own registration and reset stay off. The realm step, the settings row, the service client and the limiter exist from the batches of SV2-P61 (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md): use them, build none twice. The administrator's routes for the switch, the waiting list, the invitation without a garden and the reset link are the admin plan's line SV2-P64 and not planned here. A waiting account uses the gate of SV2-P62. At most two batches. Risk H. Opus at xhigh: passwords and who may get in. Their lines stand directly behind this line. |
  ```

- **`SVGP2-P20`** (own objects). Queue when: the batches of `SCGP2-P20` are built and `SVGP1-P01` is done. Place: behind the batches of `SVGP1-P01`.

  ```
  | todo | SVGP2-P20 | plan | opus | high | - | SVGP1-P01, SCGP2-P20* | Plan into Garden_Planner_V2 slice OB-2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects: the table plan_object; create, update and delete by push and the pull; REST for the web (GET, POST, PATCH, DELETE under /gardens/{id}/plan-objects); the drawing checked against the bundle's schema; 200 objects a garden; delete refused with 409 in_use and a count while a live shape points to the object; retire. plan_shape and its checks do not change. The object routes join the isolation matrix of SV2-P21. One batch with its SV-OPENAPI row. Risk M. Their lines stand directly behind this line. |
  ```

## Dashboard

- **`WD2-P20`** (a second garden). Queue when: `WD1-P04` is done. Place: directly behind `WD1-P04`, before the batches that line wrote.

  ```
  | todo | WD2-P20 | plan | opus | high | - | WD1-P04 | Plan into System_V2_Implementation slice G-1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens (8.3 Web, 8.7): a second garden from the web. The guard that sends an account with a garden away from /gardens/new goes; the garden picker is always shown, in the narrow rail too, with New garden; Ctrl+K lists Switch to each garden; a tab keeps its garden and the stored choice is only the start value of a new tab; switching with unsaved plan steps asks first. No Server change: POST /gardens exists. Proof in a live spec with two gardens of one account: every page shows one garden's data only. One batch. Its line stands directly behind this line. Risk M. |
  ```

- **`WD2-P21`** (harvest, tags, labels). Queue when: the batches of `SC2-P22` are built. Place: behind the batch of `WD2-P20`.

  ```
  | todo | WD2-P21 | plan | opus | high | - | WD1-P04, SC2-P22*, SC2-P21 | Plan into System_V2_Implementation the web's share of harvest and of tags (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, headings Point 7: harvest 7.3 and Point 6: NFC and QR 6.3), against the regenerated client of SC2-P22 and the page contracts of SC2-P21, in two batches: (1) amount and unit in Log care, the History row, the Undo toast, Edit and Delete of an entry, the year's sum on the garden plant's page; (2) the page /t/<code>, Tags and codes on the plant page, Print labels as a print page with the QR code drawn in the browser by qrcode-generator, and a plant of another garden of the account opening with the switch notice. Risk M. Their lines stand directly behind this line. |
  ```

- **`WD2-P22`** (gardens). Queue when: the batches of `SC2-P23` are built. Place: behind the batches of `WD2-P21`. The runbook's `WD2-P02` is not queued.

  ```
  | todo | WD2-P22 | plan | opus | high | - | WD2-P20, SC2-P23*, SC2-P21 | Plan into System_V2_Implementation slice G-4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens (8.3 Web, 8.4), against the regenerated client of SC2-P23 and the page contracts of SC2-P21, in at most two batches: Gardens in Settings (rename, members with role change and remove, invitations with link, Copy and QR, leave, archive and restore, archived gardens); the public page /join that reads the token from the fragment, shows garden, inviter and role, and joins a signed-in account; what a page shows when access to its garden ended; Change password as a link to Keycloak's account page. Replaces WD2-P02. Proof in live specs with two accounts and two gardens. Risk M. Their lines stand directly behind this line. |
  ```

- **`WD2-P23`** (accounts). Queue when: the batch of `SC2-P24` is built. Place: behind the batches of `WD2-P22`.

  ```
  | todo | WD2-P23 | plan | opus | high | - | WD2-P22, SC2-P24*, SC2-P21 | Plan into System_V2_Implementation slice A-3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 9: accounts (9.3, 9.4), against the regenerated client of SC2-P24 and the page contracts of SC2-P21: the account form on /join (display name, e-mail, password twice) for a person without an account, with the answers of the password policy and of a taken e-mail; /join without a token in mode open; the page /reset that reads its token from the fragment; the hints on the sign-in page by registration mode; the page of a waiting account. Both pages say that they are off on plain HTTP. Close my account and Download my data are the admin plan's line WD2-P63 and not planned here. Proof in live specs through the real pages and a real Keycloak. One or two batches. Risk H: sign-in. Their lines stand directly behind this line. |
  ```

- **`WGP2-P20`** (the web planner keeps its steps). Queue when: `WGP1-P04` is done. Place: directly behind `WGP1-P04`.

  ```
  | todo | WGP2-P20 | plan | opus | high | - | WGP1-P04 | Plan into Garden_Planner_V2 slice PP-2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 1: planner parity (1.3 to 1.5; the matrix is G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/PARITY.md): the web planner keeps its steps. Every step the Server has not confirmed is kept in the browser's database by account, garden and plan with its operation ids; edit mode stays open when the connection drops, with a line that says how many changes wait; after a reload or the return of the connection the steps go out in order with the same ids; a conflict opens a panel with mine and theirs; steps older than 7 days are offered for discarding; sign-out with waiting steps asks. The planner does not start without a connection (R-24). No Server change. One or two batches beside GP2-A: they touch the save path, not the tools. Risk M. Their lines stand directly behind this line. |
  ```

- **`WGP2-P21`** (align). Queue when: `GP2-A` is built on the web (the batches of `WGP1-P04`) and the batch of `SCGP2-P21`. Place: before `WGP2-P01`.

  ```
  | todo | WGP2-P21 | plan | opus | high | - | WGP1-P04*, SCGP2-P21* | Plan into Garden_Planner_V2 slices AL-1 and AL-2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 3: align, for the web, on the tool registry of GP2-A and against the vectors of SCGP2-P21: snapping of the moving selection to edges and centres of the objects in view and of the plan, guides with the distance, 8 px, the order corner, then edge or centre, then grid; the fault that an object snaps to its own old corners closed; Shift keeps one axis, makes a square, turns a line in 15 degree steps; the snap switch remembered; then align left, centre, right, top, middle, bottom, distribute across and down, same width and depth, flip of polygons and lines, each one undo step and one saved batch, in the inspector's section for several selected. No field, no route. Takes edge snapping out of WGP2-P01 and align and distribute out of WGP2-P04. Two batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`WGP2-P22`** (the web's remaining gaps). Queue when: `GP2-A` is built on the web. Place: behind `WGP2-P21`.

  ```
  | todo | WGP2-P22 | plan | opus | high | - | WGP1-P04* | Plan into Garden_Planner_V2 slices PP-1 and PP-4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 1: planner parity, for the web; each row stands with file and line in G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/PARITY.md (the rows whose last cell says PP-1 or PP-4): resize handles on polygons and lines, rotate a polygon, delete a location from the plan, Mark planted, the order keys, grid step at set-up, the desktop's rubber-band rule, nudge without focus, Delete on a vertex, re-read on focus when nothing waits; select all, cut, pan with Space or the middle button, pinch, edit the outline later. On the tool registry of GP2-A. No Server change. At most two batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`WGP2-P23`** (own objects). Queue when: the batch of `SCGP2-P22` is built. Place: behind `WGP2-P22`.

  ```
  | todo | WGP2-P23 | plan | opus | high | - | WGP1-P04*, SCGP2-P22* | Plan into Garden_Planner_V2 slices OB-4 and OB-5 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects, for the web, against the regenerated client of SCGP2-P22: the palette section My objects from the garden's plan objects through the catalogue's lookup with its second source; the renderer that builds SVG elements from the primitive list and never sets markup from data; placing; the fallback while an object has not arrived; then Save as object from a selection with name, category and size, rename, retire, delete with the in_use answer. Two batches, placing first. Risk M. Their lines stand directly behind this line. |
  ```

## PyApp

- **`PY1-P20`** (the garden from a list). Queue when: now. Place: directly behind `PY1-B38`, before `PY1-B34`.

  ```
  | todo | PY1-P20 | plan | opus | high | - | PY1-B38 | Amend System_V1_Implementation with one batch from G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens (8.1 The fault that exists today; 8.3 Small first step; slice G-0): the desktop lists the account's gardens (GET /gardens through the generated client) and the user picks one where the Garden ID is typed today; a library that has synced is bound to its garden and cannot be pointed at another; at sign-in the account is compared with the library's, and another account does not sync it; sign-out also ends the Keycloak session in the browser. Nothing of the local data is moved or changed. Proof on a temporary library against the seeded stack with two gardens: a re-point is refused and no row of the second garden reaches the library. Risk H: sync and sign-in. Its line stands directly behind this line. |
  ```

- **`PY2-P20`** (harvest, tags, labels). Queue when: `PY1-P12` is done and the batches of `SC2-P22` are built. Place: directly behind `PY1-P12`.

  ```
  | todo | PY2-P20 | plan | opus | high | - | PY1-P12, SC2-P22*, SC2-P21 | Plan into System_V2_Implementation the desktop's share of harvest and of tags (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, headings Point 7: harvest 7.3 and Point 6: NFC and QR 6.3 Printing), against the regenerated client of SC2-P22 and the page contracts of SC2-P21, in two batches: (1) amount and unit in the event form, Edit and Delete in the timeline, the sync hooks for update and delete of plant_event, the year's sum; the catch-up pull when the contract level rises (R-54); (2) plant_code in the local database and the sync, Tags and codes on the plant page, Print labels for the selection and for one plant to the printer or a PDF with the QR code made by segno, open a plant by a typed or pasted code. Takes the label sheet out of PY2-P03. A local migration for each. Risk M. Their lines stand directly behind this line. |
  ```

- **`PY2-P21`** (a library per garden). Queue when: `PY1-P12` is done and the batch of `PY1-P20` is built. Place: behind `PY2-P20`.

  ```
  | todo | PY2-P21 | plan | opus | xhigh | - | PY1-P12, PY1-P20* | Plan into System_V2_Implementation slice G-6 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens (8.3 Desktop: one library per garden; 8.4; 8.5), without the parts that need new Server routes: a library is a folder; the existing library stays where it is, unmoved and unconverted; further gardens under gardens/<garden id>; the list libraries.json, read before any database opens; Switch garden reopens the app on the other library; Set up a garden on this computer; a never-synced library connects to a garden from the list; sync for the open library only; role viewer makes the library read-only, the repositories refusing a write outside the sync; Remove from this computer moves the folder, the app deletes nothing. Proof with two real libraries in a temporary data folder against the seeded stack: the sync ids of both share nothing but the species both gardens use, and the first library's unsent rows are unchanged by the update. At most three batches. Risk H. Opus at xhigh: a mistake shows one garden's data in another. Their lines stand directly behind this line. |
  ```

- **`PY2-P22`** (gardens and accounts on the desktop). Queue when: the batches of `PY2-P21` and of `SC2-P23` are built. Place: behind the batches of `PY2-P21`.

  ```
  | todo | PY2-P22 | plan | opus | high | - | PY2-P21*, SC2-P23*, SC2-P21 | Plan into System_V2_Implementation the desktop's share of gardens and accounts that needs the Server of SV2-P21 (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, headings Point 8: several gardens 8.3 and Point 9: accounts 9.3; the rest of slice G-6 and slice A-5), against the regenerated client of SC2-P23 and the page contracts of SC2-P21: create a garden, rename, members and roles, invitations with link and QR, leave, archive and restore; the first page of an account without a garden (create one, or paste an invitation); Change password as a link to the account page, and Close my account as a link to the web page of the admin plan's line WD2-P63 where that page exists; what the app shows when access to a garden ended. One or two batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`PYGP2-P20`** (align). Queue when: `GP2-A` is built on the desktop (the batches of `PYGP1-P02`) and the batch of `SCGP2-P21`. Place: before `PYGP2-P01`.

  ```
  | todo | PYGP2-P20 | plan | opus | high | - | PYGP1-P02*, SCGP2-P21* | Plan into Garden_Planner_V2 slices AL-1 and AL-2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 3: align, for the desktop, on the tool registry of GP2-A and against the vectors of SCGP2-P21: snapping of the moving selection to edges and centres of the objects in view and of the plan, guides with the distance, 8 px in place of 12, the order corner, then edge or centre, then grid, candidates through the index the corner snap uses; Shift keeps one axis, makes a square, turns a line in 15 degree steps; the snap switch remembered; then align left, centre, right, top, middle, bottom, distribute across and down, same width and depth, flip of polygons and lines, each one undo step and one local transaction, in the inspector's section for several selected. No field, no migration. Takes edge snapping out of PYGP2-P01 and align and distribute out of PYGP2-P04. Two batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`PYGP2-P21`** (the desktop's remaining gaps). Queue when: `GP2-A` is built on the desktop. Place: behind `PYGP2-P20`.

  ```
  | todo | PYGP2-P21 | plan | opus | high | - | PYGP1-P02* | Plan into Garden_Planner_V2 slices PP-3 and PP-4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 1: planner parity, for the desktop; each row stands with file and line in G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/PARITY.md (the rows whose last cell says PP-3 or PP-4): read-only for a viewer, north by typed angle, a label's text editable and drawn at its size and rotation, measure over several points, a diameter handle on a plant, a new plant from the plant library, the area form with description, sun, soil and pH, plan settings as an undoable step, focus between items with a selection, double-click deletes a vertex; select all, cut, pan with Space or the middle button, edit the outline later. On the tool registry of GP2-A. At most two batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`PYGP2-P22`** (own objects). Queue when: the batch of `SCGP2-P22` is built. Place: behind `PYGP2-P21`.

  ```
  | todo | PYGP2-P22 | plan | opus | high | - | PYGP1-P02*, SCGP2-P22* | Plan into Garden_Planner_V2 slice OB-3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects, for the desktop, against the regenerated client of SCGP2-P22: plan_object in the local database and the sync; Save as object from a selection drawn with the planner's tools, with name, category, size and keep proportions; My objects in the palette through the catalogue's lookup with its second source; the renderer of the primitive list with the theme's roles; rename, retire, delete with the in_use answer, Edit drawing; the fallback while an object has not arrived. No SVG file is read in this slice. Two batches. Risk M. Their lines stand directly behind this line. |
  ```

## AndroidApp

- **`AN2-P20`** (a new plant with several photos). Queue when: `AN1-P05` is done and the batch of `SC2-P21` with the phone's flow is planned. Place: directly behind `AN1-P05`, before `ADM1-P02`; `AN1-P05` itself is put before `ADM1-P02`, behind the repair batches `AN1-B27` to `AN1-B29`.

  ```
  | todo | AN2-P20 | plan | opus | high | - | AN1-P05, SC2-P21 | Plan into System_V2_Implementation slice PH-1 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 4: a new plant on the phone (4.2 the flow with its taps, 4.3, 4.4), against the page contracts of SC2-P21: Add opens New plant with the keyboard up; matches of the phone's catalogue while typing; Photos opens the camera that stays open, with the Plant and Label switch, the strip and Done; several from the gallery; the Saved sheet; the label mark kept in the phone's own table; a new name without a connection kept as an inbox item with its name that finishes itself; photos never lost when the camera is left or the app is killed; a new photo starts its upload at once and a failed upload is tried again; inbox items draw their pictures; Add photos on the plant page with the same camera. CameraX moves to its current stable line. No contract change. A test pins the seven actions of the flow. Their lines stand directly behind this line, before ADM1-P02 and before the batches of AN1-P05 that are not the edit of a plant. At most two batches. Risk M. |
  ```

- **`AN2-P24`** (gardens and accounts kept apart). Queue when: `AN1-P05` is done. Place: behind the batches of `AN2-P20`.

  ```
  | todo | AN2-P24 | plan | opus | xhigh | - | AN1-P05 | Plan into System_V2_Implementation the first half of slice G-5 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 8: several gardens (8.1 Phone, 8.3 Phone, 8.5), which needs no Server change: one database file per account and server, the existing file becoming the first account's, the app restarting on a change of account; a link table of garden and species record filled by each garden's pull and joined by every list and search; an inbox item shown only in its garden; a plant opened by id that belongs to another garden of the account switches the garden and says so; the switcher on Home from the gardens the phone knows, 2 taps, offline for a synced garden; the periodic worker syncs every garden of the account. Proof on the emulator with real Room and sync against the seeded stack: two gardens and two accounts, nothing of one shows in the other. Room gets a migration with its test. At most three batches. Risk H. Opus at xhigh: a mistake shows one account's or garden's data to another. Their lines stand directly behind this line. |
  ```

- **`AN2-P21`** (harvest; a new name offline). Queue when: the batches of `SC2-P22` are built. Place: behind the batches of `AN2-P24`.

  ```
  | todo | AN2-P21 | plan | opus | high | - | AN2-P20, SC2-P22* | Plan into System_V2_Implementation slices HV-4 and PH-4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md (headings Point 7: harvest 7.3 and Point 4: a new plant on the phone 4.3 Saving without a connection), against the regenerated client of SC2-P22: the harvest sheet with amount, unit and day; Undo that drops an unsent entry and deletes a sent one; Edit and Delete in the timeline; the year's sum per unit; update and delete of plant_event in the outbox; the phone makes the species record of a new name itself with its own id, and a sender calls POST /plant-profiles with that sync_id before the push while the plant's create waits for it; the catch-up pull when the contract level rises (R-54). Room gets a migration with its test. Replaces the harvest part of AN2-P03. Two batches. Risk H: sync. Their lines stand directly behind this line. |
  ```

- **`AN2-P22`** (tags and codes). Queue when: the batches of `SC2-P22` and of `AN2-P20` are built. Place: behind the batches of `AN2-P21`.

  ```
  | todo | AN2-P22 | plan | opus | high | - | AN2-P20*, SC2-P22* | Plan into System_V2_Implementation slice TG-3 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 6: NFC and QR (6.3 The phone and The cases; 6.4): plant_code in Room and the sync for all gardens of the account; Link a tag on the Saved sheet and the plant page, by NFC in reader mode (the app writes the record plantlibrary://t/<code> and its application record and reads them back) or by scanning a QR code, EAN-13 or Data Matrix with zxing-cpp; Scan on Home and in the search bar; open by code from the phone's own table first; unknown, move, remove, another garden, no NFC, NFC off, Lock this tag; the manifest's NFC permission and the entry for plantlibrary://t/ behind the sign-in gate. The tag's radio is the one replaced part of the tests. The list Only the operator's phone shows of 6.4 goes into the batch's report and holds up no row. Replaces the label part of AN2-P02. At most three batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`AN2-P23`** (read a label). Queue when: the batches of `AN2-P20` are built. Place: behind the batches of `AN2-P22`.

  ```
  | todo | AN2-P23 | plan | opus | high | - | AN2-P20* | Plan into System_V2_Implementation slices SL-1 and SL-2 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 5: scan a label: first the measurement of 5.3 (40 label pictures drawn by the test, read by Tesseract4Android with the German and English models inside the app; the bar and the fallback are in the design; the result is a decision file); the parser in plain Kotlin with about 60 invented label texts; the genus list with its source and licence in a decision file; then the framing box, the sheet with one row per find, Use, and what is saved (5.3 What is saved after Use). No safety fact is read from a label. No picture and no text leaves the phone for reading. The batch reports the growth of the app in MB. No real label photo enters the repository. Two batches. Risk M. Their lines stand directly behind this line. |
  ```

- **`AN2-P25`** (gardens and accounts with the Server). Queue when: the batches of `AN2-P24` and of `SC2-P23` are built. Place: behind the batches of `AN2-P23`.

  ```
  | todo | AN2-P25 | plan | opus | high | - | AN2-P24*, SC2-P23*, SC2-P21 | Plan into System_V2_Implementation the second half of slice G-5 and slice A-4 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md (headings Point 8: several gardens 8.3 and Point 9: accounts 9.3), against the regenerated client of SC2-P23 and the page contracts of SC2-P21: create a garden, rename, members, invite through the share sheet and a QR code, leave, archived gardens; what the phone does when access to a garden ended (stop, say so, keep unsent changes listed, remove the copy once nothing is unsent); the first page of an account without a garden; Change password as a link to the account page, and Close my account as a link to the web page of the admin plan's line WD2-P63 where that page exists. One or two batches. Risk M. Their lines stand directly behind this line. |
  ```

## Runbook lines that change

These lines stand in `docs/plans/2026-12-24_PROMPTS_master-runbook.md` (section 6) or in a queue. When one is queued, its
note gets the change below. `check_lines.py` holds that each "strike" text stands in that line today.

```
change: SV2-P01
strike: the members of a garden for its owner (list, add by e-mail, change role, remove) and a user created on the first valid bearer token; a care task created by push; a harvest event with an amount.
put: a care task created by push. The members of a garden, the user on the first valid token and the harvest with its amount are planned by SV2-P21 and SV2-P20.

change: SC2-P03
strike: (the members of a garden, a care task created by push, a harvest event with an amount)
put: (a care task created by push; the members of a garden and the harvest are served by SC2-P23 and SC2-P22)

change: AN2-P02
strike: a plant opens from a QR or NFC label through plantlibrary://plant/{id}; the photo timeline
put: (the label of F4-S2 is planned by AN2-P22) the photo timeline

change: AN2-P03
strike: all event types, a harvest with its amount.
put: all event types. The harvest with its amount is planned by AN2-P21.

change: AN2-P01
strike: and a fact can be corrected.
put: and a fact can be corrected. The mark of a label photo that AN2-P20 keeps on the phone goes up as organ label, and a photo's menu has mark as label or plant, caption, make it the plant's picture and delete.

change: PY2-P03
strike: Also the label sheet of slice F4-S2 of G:/Programmierung/_orchestrator_cr/audit/PlantLibrary/areas/07_features.md: a QR label per plant that the phone opens.
put: The label sheet of slice F4-S2 is planned by PY2-P20.

change: PYGP2-P01
strike: snapping edge to edge with guides; layers with a lock
put: layers with a lock (snapping with guides is built by PYGP2-P20)

change: WGP2-P01
strike: snapping edge to edge with guides; layers with a lock
put: layers with a lock (snapping with guides is built by WGP2-P21)

change: PYGP2-P04
strike: curved edges; align, distribute, group; dimension lines that stay.
put: curved edges; group; dimension lines that stay (align and distribute are built by PYGP2-P20); a picture as an own object through the same media route, and the SVG import that only converts (slice OB-6 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects).

change: WGP2-P04
strike: curved edges; align, distribute, group; dimension lines that stay.
put: curved edges; group; dimension lines that stay (align and distribute are built by WGP2-P21); a picture as an own object through the same media route (slice OB-6 of G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading Point 2: own objects).

change: SV1-P05
strike: care facts writable with source and confirmed flag (SV-03);
put: care facts writable with source and confirmed flag (SV-03); the upload takes organ with the word label that SC2-P20 announces;

change: AN1-P05
strike: Their lines stand after the V1 lines.
put: The line of the batch that edits a plant (F4-S1) stands directly behind this line and before ADM1-P02, because the operator's order of 2026-12-24 asks for editing on the phone; the other lines stand after the V1 lines.

change: SCGP1-P01
strike: Nothing a user sees changes.
put: The prefix u- of an object id is reserved for objects made by users and the bundle's check holds that; each client's catalogue lookup is one function with two sources, the bundle and the garden's own objects, the second empty for now; the drawing vocabulary (the primitives and the eleven paint roles) is a schema of the bundle (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/DESIGN.md, heading What must be added to SC1-P05 and SCGP1-P01). Nothing a user sees changes.
```

- `WD2-P02` (the members of a garden in Settings) **falls away**: `WD2-P22` plans it, larger.
- `SCGP1-P01` stands in the queue already, as an open line. Its note can be changed in a commit of SharedContracts
  while it has not started. If it has started, nothing is lost: `SCGP2-P20` carries the three rules itself.
- `SV2-P01` and `SC2-P03` should now be queued **earlier** than wave 3: what is left of them (a task created by
  push) is what the ideas session's `N1` waits for.

## Against PL-ideas

The ideas session's lines are in `../PL-ideas/QUEUE_LINES.md`. This order goes first; where both touch the same
field, its line changes as follows.

| Its feature | Its lines | What changes because of this design |
|---|---|---|
| `N1` the garden's time zone | `SC2-P31`, `SV2-P31`, the client lines of N1 | The time zone is a field of the garden. It is **changed through the garden route of this design**, `PATCH /gardens/{id}` (owner), not through a route of its own, and it is set by every create-garden page this design adds (web, phone, desktop). `SC2-P31` announces the field on the garden that `SC2-P20` announces; place `SC2-P31` behind `SC2-P20` and add `SC2-P20` to its `requires` |
| `N1` and `N8`, the author fields | `SC2-P34`, `SV2-P35` | `created_by` must also be stamped on what this design adds: an event's update and delete, a `plant_code`, a `plan_object`, an invitation (which has `created_by` already). The stamp comes from the token, as PI-22 says. In `requires`: `SC2-P34` takes `SC2-P23` in place of `SC2-P03`; `SV2-P35` takes `SV2-P21*` in place of `SV2-P01` |
| `N8` members | `SC2-P34`, `SV2-P35`, its client lines | "The members list of F5-S5" is `GET /gardens/{id}/members` of this design: display names for every member, e-mail for owners only (`R-42`). A member who left keeps their name on what they did: the membership row is tombstoned, not removed. The away range and the end date of `N7` are fields of that membership and are served by the same route. Queue the N8 lines when the batches of `SC2-P23` are built |
| `N3` shortcuts and the share target | `AN2-P31` | "New plant" opens this design's flow at its second screen, "Scan" opens the scanner of `AN2-P22`. Every entry from outside goes through the one checked target that `plantlibrary://t/…` uses, behind the sign-in gate. A shared picture becomes an inbox item of the active garden and of the signed-in account's database file (`R-44`); signed out, the share is refused with "Sign in". In `requires`: add `AN2-P20*`; the Scan shortcut waits for `AN2-P22*` |
| `N11` names | `SC2-P35`, `SV2-P37`, `AN2-P35` | No field clashes. Two uses: the phone's match while typing (`AN2-P20`) and the label reader's common-name and genus match (`AN2-P23`) read `names` once it is served; until then they use the display name and the genus list. `AN2-P35` stands behind `AN2-P20` and `AN2-P23` and adds that search to both |
| `N11` the UI in German | `SC2-P41` and its client lines | Unchanged. The pages this design adds are extracted like the others; they must exist first |
| `N15` take your garden with you | `SC2-P36`, `SV2-P39`, `PY2-P36` | Three things. (1) A name: this design uses **archive** for putting a garden away (`R-41`); the file of N15 needs another word in the pages, such as "garden export". (2) The file holds what this design adds: `plan_object`, `plant_code`, an event's amount and unit; it never holds invitations or tokens. (3) On the desktop an import makes a **new library** for the new garden (`R-43`) and never writes into the open one; `PY2-P36` takes `PY2-P21*` into its `requires`. "No delete" stays as both designs say |
| `N6` the host looks after itself | `SV2-P34`, `WD2-P33` | Taken over by the admin design (`../PL-admin/`), not by this one |
| `N9` the garden year | `SV2-P36` | Reads the harvest amounts of `SV2-P20`; queue it behind the batches of that line |

## Against PL-admin

The admin plan's lines are in `../PL-admin/QUEUE_LINES.md`, ids `P61` on. Its four points of 2026-12-24 23:55 are taken:

- **Registration waits for its ground.** `SV2-P22` requires `SV2-P61*`. The realm step, the settings row, the service
  client `plantlibrary-server` and the limiter are built once, by whichever batch comes first.
- **The id the admin plan could not name:** its lines `SV2-P64` and `WD2-P62` (the switch, the waiting list, the
  invitation without a garden, the reset link) wait for **`SV2-P22`**. Its file names no id for that: when `SV2-P64`
  is queued, add `SV2-P22*` to its `requires` (no cycle: `SV2-P22` requires only `SV2-P21` and `SV2-P61*`). The admin
  session had ended when this was written, so the change is made by whoever queues the line.
- **A leaving account** keeps three calls on the web (its `R-A31`). Nothing in these lines assumes otherwise.
- **Close my account and Download my data** are built once, on the web, by its `WD2-P63`. `AN2-P25` and `PY2-P22`
  only link to that page.
- **No temporary password** (its `R-A24`): the one-time reset link of `SV2-P22` is the only way.
- A user created at the first valid token (`SV2-P20`) passes the gate of its `SV2-P62` once that exists, and is
  refused when its subject stands in `removed_account`.

## The check

2026-12-25, 00:02: `python -B check_lines.py G:/Programmierung/PlantLibrary` ends with exit 0, **34 lines, 0 problems**.
Read at superproject `4096400`; PyApp `690b95c`, Server `fae6bbf`, SharedContracts `8897a3b`, Dashboard `45e3051`,
AndroidApp `e5e71ca`, Workspace `4d63c08`. The driver's modules `scripts/orchestrator/suites.py` and `drive.py` were
imported with bytecode writing off and git's optional locks off. Nothing was started; no file of a repository changed.

- **The form.** Each line has nine pipes and `suites.parse_queue` takes it: status `todo`, kind `plan`, an id
  `<prefix>-P<nn>`, model and effort of session rule 1, no lock, a note, no `|` in it. Each stands under its suite.
- **The prefixes.** `SY2`, `SC2` and `PY1` are in `scripts/gate.toml` today. `SV2`, `SVGP2`, `SCGP2`, `WD2`, `WGP2`,
  `PY2`, `PYGP2` and `AN2` are not: the parser was given them as the runbook's package lines add them. Without that
  it refuses those lines, which is the rule "queue a line only when its prefix exists", seen working.
- **The ids.** Numbers 20 to 30, below the driver's own 51, taken in no queue, not in the runbook, not in the ideas'
  file, not in the admin plan's file. Each suite's real queue with its lines added parses: no id stands twice.
- **The requires.** Every id stands in a queue today, in the runbook, in this file or, for `SV2-P61`, in the admin
  plan's file. A `*` stands only on a plan id.
- **Today.** The four lines named for today parse with today's prefixes, and what they require stands in a queue or
  is one of the four. The same holds for the runbook's `SV1-P05`, `AN1-P05`, `WD1-P04` and `PY1-P12`. No other line
  of this file could be queued today.
- **The notes.** Each names its package, `DESIGN.md` by its path and a heading that `DESIGN.md` has, and says how
  many batches and where their lines stand. Each has its place in the queue, and "Queue when" where it cannot be
  queued today.
- **The changed lines.** The 13 texts to strike stand in their lines today (12 in the runbook, `SCGP1-P01` in its
  queue); each changed line still parses.
- **The driver's view** (`drive.View` and its `dead_ends`), over the six real queues with these added in memory: the
  runbook's lines that are not queued (with the changes above, without `WD2-P02`), the ideas' lines, the admin plan's
  lines and these 34. 198 open lines, no queue error, **no dead end**: some order of steps can start every line.
- **The prompt.** `drive.prompt_for` builds for each line `/plan-batch <the package of its prefix> <its note>`.
- **The check checks.** Eight spoiled copies were each refused with exit 1: a `|` in a note, an id of the runbook, a
  required id that nothing has, a cycle, a heading that is not in `DESIGN.md`, effort `medium`, a text to strike that
  is not in the runbook, a line that requires the fallen `WD2-P02`.
