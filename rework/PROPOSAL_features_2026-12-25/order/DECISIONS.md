# DECISIONS — the operator's order of 2026-12-24

Each is the option this session recommends and took. Numbered on from the runbook's section 3 (`R-1` to `R-22`).
◆ marks what changes product behaviour, security, privacy or a contract: these are listed for the operator's veto.
A veto changes the named slices only; the lines in `QUEUE_LINES.md` say which point they plan.
The design is `DESIGN.md` beside this file; "Point" names its heading.

Nothing here deletes user data, a volume or an image, spends money, publishes anything or opens a server to the
internet, and nothing touches the operator's own photos or library. Where such an act comes into view (deleting a
garden or an account, open registration on a reachable server), the product offers a way that avoids it, and the act
itself stays the operator's.

| Id | Decision | Reason | Point |
|---|---|---|---|
| R-23 | The order goes ahead of the other V2 work. In front stay: the repair lines of P0 and P1, and `GP2-A` on both planner clients | The operator wants to use it soon. `GP2-A` makes every later planner row one entry instead of ten files | all |
| R-24 ◆ | The web planner keeps unsent steps in the browser and sends them after a reload or a lost connection. It does **not** start without a connection | The first closes the only way the web loses work. The second would double the web's storage and sync for a case the desktop covers | 1 |
| R-25 ◆ | Snapping to edges and centres with guides, align, distribute and flip come directly after `GP2-A`, out of `GP2-B` and `GP2-G`. Group stays in `GP2-G` | They need no contract and no Server; group needs a field. Asked for by name in the order | 3 |
| R-26 ◆ | An own object is a new entity `plan_object` of the **garden**. A placed copy is an ordinary symbol whose id is `u-` and the object's id. No word is added to an enum and `plan_shape` does not change | Every member who sees the plan must get the object, and sync runs per garden. Older clients draw the fallback and keep the id | 2 |
| R-27 ◆ | The drawing of an own object is a list of simple shapes with role paints. A picture comes second. An SVG file is only ever **converted** into that list: it is never stored, synced or drawn | A list cannot carry anything harmful, is small, draws sharp on three renderers and follows light and dark. A foreign SVG is the one unsafe input, and conversion removes it by construction | 2 |
| R-28 | The first editor is "Save as object…" from shapes drawn with the planner's own tools. The web places own objects at once and creates them in a second step | One dialog instead of a drawing program; the order names the desktop first | 2 |
| R-29 ◆ | An object that is placed cannot be deleted. It can be retired (leaves the palette, stays drawn), or deleted together with its copies as one undoable step | A delete must not silently change a plan | 2 |
| R-30 ◆ | The phone's new-plant flow asks for the name and the photos only: Add, type, Photos, shutter for each, Done. Place, status and species details come after, optionally | The operator's main use. 7 taps for three photos instead of 14 | 4 |
| R-31 ◆ | A plant with a new name can be made without a connection: the phone creates the species record with an id of its own, and `POST /plant-profiles` takes that id as an optional `sync_id` and answers a repeated call with the same record | Without it the main use fails in the garden. An id from the client is the smallest change that makes the call safe to repeat | 4 |
| R-32 ◆ | A label photo is the word `label` in the announced picture field `organ`. It is never chosen as the plant's picture by itself | No word may be added to the old picture enum; `organ` is announced and not served yet, so the word is free now | 4, 5 |
| R-33 ◆ | Text recognition runs on the phone with Tesseract4Android (Apache-2.0), German and English models inside the app. ML Kit is not used. The slice begins with a measured bar; below it the fallback is PaddleOCR on ONNX Runtime | ML Kit sends usage figures to Google with no switch and pulls Google's libraries in. Tesseract reads worse, so its quality is measured before any screen is built | 5 |
| R-34 ◆ | What a label says is saved only after the user confirmed each field. Facts go in as the member's own statement. Toxicity and edibility are never read from a label | The program's rule: a guess is marked, and no safety fact comes from a keyword | 5 |
| R-35 ◆ | A tag carries a random code, not the plant's id. The Server looks a code up only among the gardens of the asking account; to everybody else it does not exist | A tag can be moved or unlinked without rewriting it. A stranger learns nothing, not even whether a code is used | 6 |
| R-36 ◆ | An NFC tag holds the app's own address form and the app's application record. A QR label holds the server's https address. NFC is for phones with the app; QR works on every phone | Android cannot bind a household's own web address to the app, and since Android 16 a web link on a tag opens the browser. A QR code with an https address opens everywhere | 6 |
| R-37 ◆ | A plant can have several codes. A foreign code (a nursery's barcode or QR) is linked as it is, may belong to several plants, and is never opened as an address | A replacement tag must not need the old one; a nursery's code means a product, not one plant | 6 |
| R-38 | New libraries: `zxing-cpp` (phone, reads codes), `segno` (desktop, makes QR codes), `qrcode-generator` (web). All open licences, none needs Google Play services, none calls out | Smallest sets that do the work | 6 |
| R-39 ◆ | An event gets `quantity` and `unit` (`g`, `kg`, `pieces`, `bunches`, `l`). An event can be corrected and deleted by any editor of the garden, by sync and by REST | A closed unit list allows sums. Undo needs a delete; a typing mistake needs an update | 7 |
| R-40 ◆ | A garden is shared by an invitation **link**, not by typing an e-mail: role viewer or editor, 7 days, one use, revocable. Only the token's hash is stored; the token travels in the address's fragment | Works without a mail server, asks the invited person, and tells an owner nothing about which addresses have accounts. Changes `SV2-P01` | 8 |
| R-41 ◆ | A garden is archived, never deleted, by a client: read-only, out of the pickers, restorable. The last owner can neither leave nor be lowered | Deleting a garden is deleting user data. Archive gives the user what they want from "delete" and can be undone | 8 |
| R-42 ◆ | Members see each other's display names. E-mail addresses are shown to owners only | Enough to work together; an address is personal data | 8 |
| R-43 ◆ | The desktop keeps one library (a folder with its own database) per garden. The existing library is not moved or changed. A library is bound to its garden at the first sync. Switching garden reopens the app on the other library | No table gets a garden column, so no missed filter can show one garden in another. Unsent work and sync state of today stay as they are | 8 |
| R-44 ◆ | The phone keeps one database file per account, syncs all gardens of the account in the background, links each species record to its gardens, and shows an inbox item only in its garden | Closes the three places where gardens or accounts mix today. A wipe at a change of account would delete unsent work | 8 |
| R-45 ◆ | On the web a tab keeps its garden; the stored choice is only the start value of a new tab. A plant opened by link or tag that belongs to another garden of the user switches the garden and says so | Two tabs with two gardens must not flip each other. A tag must open its plant | 8, 6 |
| R-46 ◆ | When access to a garden ends, the phone removes its copy once nothing unsent is left; the desktop keeps the library as a read-only file | A removed member should not carry the garden on. The desktop's file is the user's own backup; a device that never connects again cannot be reached either way | 8 |
| R-47 ◆ | Registration has three modes, set on the Server: `invitation` (**default**), `approval`, `open`. A garden owner's invitation may create an account (a second switch, on by default). Switching to `open` on a reachable server is the operator's act | Without mail nobody proves an address. An invitation is proof that somebody inside wants the person in, and it fulfils "create a new account" | 9 |
| R-48 ◆ | One registration page, the product's own (`/join`). Keycloak's own registration and its mail-based reset stay off in every mode. The password passes through the Server once and is never logged. New password rule: at least 12 characters | Keycloak's form cannot ask for an invitation and is open to everybody who reaches the sign-in page. One door is easier to hold | 9 |
| R-49 ◆ | A user exists on the Server from their first valid token, on any client. The e-mail is no longer unique there and is refreshed at each sign-in | Today a new account must sign in on the web first, and a re-registered address ends in an error. Brings `SV-08` forward | 9 |
| R-50 ◆ | No e-mail confirmation. The invitation, or the administrator's yes, is the confirmation, and the page says that the address is only a sign-in name | There is no mail server, and none is pretended | 9 |
| R-51 ◆ | Password: a signed-in user changes it on Keycloak's account page. A forgotten one is set through a one-time link the administrator makes (valid 24 hours, ends every sign-in) | The only ways that work without mail and without an administrator learning a password | 9 |
| R-52 ◆ | The registration and reset pages are off where the install runs on plain HTTP | A password would cross the home network readable. The same rule as the admin design's | 9 |
| R-53 ◆ | Closing an account is a request into the admin design's removal (blocked, 30 days, then removed). No client deletes an account's data | Deleting an account is deleting user data | 9 |
| R-54 ◆ | Contract rule: a client that learns a new field or entity pulls its gardens once more from the start | The desktop and the phone skip what they do not know and move their cursor on. Without the rule an updated client never gets what passed it. Holds for the picture and fact fields of `SC1-P05` too | all |
| R-55 | Models: Opus 5.6 high for the plan lines as a rule. Opus xhigh for the contract's announced steps, the Server's gardens and accounts, the desktop's library per garden and the phone's separation. Fable 5.2 xhigh for one line, the contract of own objects | Those five lines touch sign-in, isolation or the sync contract. The object contract fixes entity, scope, id rule and a drawing vocabulary for three renderers at once: a wrong cut is paid in five places and costs weeks | all |

## For the veto, the ten that change most

1. `R-43` the desktop's library per garden (a second garden is a second file; switching reopens the app).
2. `R-47`, `R-48` who may register and where (invitation by default; the product's own page).
3. `R-40` sharing by link instead of by e-mail.
4. `R-41` archive instead of delete.
5. `R-33` Tesseract instead of ML Kit (worse reading, nothing sent to Google).
6. `R-36` NFC opens the app only; QR opens everywhere.
7. `R-35` codes are looked up only inside one's own gardens.
8. `R-24` the web planner does not start offline.
9. `R-27` no SVG file is ever stored: converted or refused.
10. `R-44` one database file per account on the phone.
