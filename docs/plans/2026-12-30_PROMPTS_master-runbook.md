# Master runbook — PlantLibrary, the ecosystem V2 program

Written 2026-12-30 by the planning session of the ecosystem V2 design, at superproject `bb8fad9` (Workspace `888425c`,
SharedContracts `a696a08`, Server `ec0acc9`, PyApp `df1ccd3`, Dashboard `0d98c28`, AndroidApp `e4e7299`; the driver
not running since the restart of the PC). Why each step exists is in the architecture proposal,
`PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/`.

## 0. What this is and what it replaces

The order of work for the ecosystem V2 design: the three frames, the pages, the garden's data, the Server and the
server's machine, as the operator chose them on 2026-12-30. What it looks like is the design set
`PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-final-design/`; how it is built is the
architecture proposal `PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/`, chapters
00 to 11. Where its chapter 11 (the operator's answers) and chapters 01 to 07 differ, chapter 11 holds.

It **replaces `docs/plans/2026-12-24_PROMPTS_master-runbook.md` as the open program.** Of that runbook: its superproject
steps are done but `SUP-8`, which is carried whole into section 5 here; a line of it that stands in a queue stays
there, and its status there is the truth; its lines that no queue has, and those of the three `QUEUE_LINES.md` of
`docs/plans/2026-12-25_PROPOSAL_features/`, are carried by section 6 here, each with a verdict (section 2); its decisions
`R-1` to `R-22` and the orders of its section 10 stay in force where section 3 here names no change; its section 8 is
carried into section 8 here.

Three kinds of step:

| Kind | Where it runs | Form here | Who starts it |
|---|---|---|---|
| **Queue line** | a suite, through the driver | section 6: a new line written out, or a carried line named in a table and put together from its source | step `SUP-10` puts every line into its queue; whoever supervises may put a suite's lines in earlier, while no step of that suite runs; the driver does the rest |
| **Design step** | SharedContracts, through the driver | a queue line of section 6 whose note points to its whole prompt in section 5 | as a queue line |
| **`SUP-n`** | the superproject | a complete prompt block, section 5 | the driver, from the superproject's `implementation/QUEUE.md` |

**Checked.** All 163 lines of sections 5 and 6 (76 written out, 87 carried) were read on 2026-12-30 with the driver's
own parser and view, by `scripts/orchestrator/runbook_lines.py check`, which reads and never writes: every id is
unique over the seven queues; every `requires` names a line that stands in a queue or in this runbook; no new line
requires a new line of a later wave; and the driver's dependency view over the seven real queues, with the lines that
no queue has yet appended in memory and the twelve held lines taken as open, finds no line that could never start.
Every slice of the roadmap has a line here but two: `E-SV15` (mail; not planned, `EA-20`) and `E-WS1` (the act that
wrote this runbook). Each of the 73 screens of the trace (chapter 10) names slices that have a line; the pages that
the mockups do not draw are named in its section 5, and each keeps its page contract and its plan line.

## 1. Rules of this runbook

1. **What binds.** The superproject `CLAUDE.md` and the three skills bind every step. A line says *what* to plan;
   `plan-batch` says *how*, and the batch it writes owns the proof. No line here names a proof or a test invocation,
   and none is to be read as one.
2. **Decisions.** The operator answered `EA-01` to `EA-58` on 2026-12-30 (section 3). `EA-n` is the file
   `D-2026-12-30-<100+n>.md` under `PlantLibrary_Workspace/implementation/System_V2_Implementation/decisions/2026-12/`
   (a session of a suite reads the superproject's paths as `../…`); `-159` to `-161` are three points taken inside the
   answers, for review. A session cites the decision and does not ask again. Where one changes a decision or a
   sentence of the suite's own package, the plan act records that there, by a decision file that names the file it
   replaces (its id by session rule 7), and corrects the sentence of that package's `SCOPE.md` in the same commit.
   Every other open choice: the recommended option, under the operator's delegation of 2026-12-24, recorded as
   delegated. A session still stops for what is the operator's alone (superproject `CLAUDE.md`, "Questions").
3. **A held line.** Twelve batches stand as `skip` with the note "held 2026-12-30" (section 2). The plan line that
   names one reads its batch file against the slice and does one of three: it sets the line back to `todo` as it is;
   it amends the batch file and sets the line back; or it replaces it, and then the line stays `skip`, its note says
   `replaced by <key>, <key>` in these words, by which the driver takes those keys for it, and every line of that queue that requires it, open or held, requires the new key. The
   journal says which of the three, and why. No held line is left without that.
4. **A line that is read again.** A carried plan line with this verdict keeps its id and its text and gets one
   sentence (section 6). Its page, tab or entry stands where the slice named in its `requires` put it. The slice's
   plan act plans the page as it is drawn, with the function it has today; it plans a function of a carried line only
   where the page is not whole without it, and names that line in its journal. The carried line's act reads the
   slice's batches first, plans nothing twice, and ends with a journal file and no batch when nothing is left.
5. **Nothing built is planned again.** A plan act reads what is done in its package before it writes a row. What is
   built and holds, stays; a row says "move" or "change" for what exists, not "build".
6. **Each batch leaves its suite releasable,** and each wave every suite: an announced field changes no answer; a page
   appears when its route is served; an entry whose page does not exist is absent; a client in the old frame and one
   in the new work on one Server. No batch waits on a later wave.
7. **Batches.** At most three a line unless the line says otherwise; what does not fit goes as one line onto the
   suite's `implementation/FINDINGS.md`, and the driver queues its plan act. A frame is split by region, never by
   page. A batch requires by id the contract batch or the Server batch it builds on; a client's batch that calls a
   served route requires the batch of SharedContracts that regenerated its client; a client's batch that builds a page
   pins, as its first row, the design version that holds the page's contract, so no re-pin line stands between a
   design step and a client. The queue lines of a plan act's batches stand directly behind its own line. The model of
   a batch is set by its plan act under session rule 1.
8. **Order.** Inside a suite it is the order of the lines in its `QUEUE.md`: the lane takes the first open line whose
   `requires` are met and whose locks are free. Between suites it is `requires`: `<plan id>*` means that plan act and
   every line it wrote are done, a held line that it set back among them; `SY1-O01` is the operator's acceptance of
   V1, which sets the tag `v1-final` in each suite. So every line can stand in its queue from the start, and none
   needs a supervisor's eye to start.
9. **A `SUP` step** commits in the superproject, by explicit path, on `master`; where it changes a suite's file, one
   commit in that suite first, then the gitlinks. It never pushes; the driver pushes.
10. **Nothing is deleted,** and no line needs the operator's real data, a real volume, a release key, money or
    publishing. A step that meets one of these stops there; section 8 says what each of the operator's acts unlocks.

## 2. The verdicts: every open line of today's plan

Counted by script on 2026-12-30 against the seven `implementation/QUEUE.md`, section 6 of
`docs/plans/2026-12-24_PROMPTS_master-runbook.md` and the three `QUEUE_LINES.md` of
`docs/plans/2026-12-25_PROPOSAL_features/`: 468 queue lines, 357 done, **109 open** (twelve of them held since
2026-12-30), 2 skipped by their own notes (`PY1-B10.2`, `PYDM1-O01`: they stay so); and **90 plan lines that stand in
no queue** (the runbook 31, the order 19, the ideas 28, the Administration 12). No line moved since chapter 09 section
5 of the architecture proposal was counted, so its verdict for each of the 199 lines is carried here. Three of them
are said more exactly: `PY2-P03`, `WD2-P03`, `AN2-P05` stay as they are written and are queued behind their suite's
frame, so that a finding which the frame removed is struck and not repaired twice; `WGP2-P01` is read again against
`E-WD3`, which gives the plan its place, and its layers against `E-WD11`; `SC2-P01` stays with the text of the
Server's decision `D-2026-12-28-26`, section 6.

**Stays:** runs as it is written. **Read again:** its function stays, its page gets another place or form: a plan line
of this runbook takes it up (a held batch), or it runs behind the slice that gives its page a place (a carried plan
line: rule 4). **Replaced:** a line of this runbook takes its place. **Falls away:** not needed.

| | Open | Stays | Read again | Replaced | Falls away |
|---|---|---|---|---|---|
| In the queues | 109 | 95 | 14 | 0 | 0 |
| In no queue | 90 | 38 | 50 | 1 | 1 |
| **Together** | **199** | **133** | **64** | **1** | **1** |

### 2.1 The queues

| Queue | Open | Stays | Read again |
|---|---|---|---|
| Superproject | 1 | `SUP-8` (1) | — |
| Workspace | 8 | `SY1-B10`, `SY1-B11`, `SY1-B12`, `SY1-B04`, `SY1-B13`, `SY1-B05`, `SY1-O01`, `SY1-B05.2` (8) | — |
| SharedContracts | 7 | `SC2-B41`, `SC2-B42`, `SC2-B56`, `SC2-B57`, `SC2-B58` (5) | `SC2-O03`, `SC2-B51` (2) |
| Server | 21 | `SV2-B08`, `SV2-B09`, `SV2-B12`, `SV2-B31`, `SV2-B03`, `SV2-B04`, `SV2-B05`, `SV2-B29`, `SV2-O01`, `SV2-B06`, `SV2-B19`, `SV2-B20`, `SV2-B26`, `SV2-B21`, `SV2-B22`, `SVGP2-B01`, `SV1-B00.2`, `SV2-B23`, `SV2-B28` (19) | `SV2-B13`, `SV2-B14` (2) |
| PyApp | 40 | `PY1-B35`, `PY1-B36`, `PY1-B47`, `PYDM1-B78`, `PYDM1-B79`, `PYDM1-B80`, `PYDM1-B81`, `PY1-B59`, `PYDM1-B83`, `PY1-B51`, `PYDM1-B57`, `PYDM1-B58`, `PYDM1-B59`, `PY1-B08`, `PY1-B11`, `PY1-B00`, `PY1-B01`, `PY1-B02`, `PY1-B03`, `PY1-B12`, `PY1-B09`, `PY1-B10`, `PY1-O01`, `PY1-B32.2`, `PYDM1-P01`, `PYDM1-B29`, `PY1-B05`, `PY1-B10.3`, `PYGP2-B01`, `PYGP2-B02`, `PY2-B01`, `PY2-P04`, `PY2-B04`, `PY2-B07`, `PY2-B08` (35) | `PY2-B02`, `PY2-B03`, `PY2-B05`, `PY2-B06`, `PY2-B09` (5) |
| Dashboard | 18 | `WD2-B04`, `WGP2-B03`, `WGP2-B04`, `WGP1-B16`, `WD1-B26`, `WD1-B27`, `WDM1-B51`, `WDM1-B52`, `WDM1-B53`, `WDM1-B54`, `WDM1-B55`, `WD1-B05.2`, `WDM1-B36`, `WGP2-B01`, `WGP2-B02` (15) | `WD2-B01`, `WD2-B02`, `WD2-B03` (3) |
| AndroidApp | 14 | `ADM1-B48`, `AN2-B10`, `AN1-B32`, `AN2-O51`, `AN2-B04.2`, `ADM1-B49`, `ADM1-P04`, `ADM1-P05`, `ADM1-B50`, `AN1-B33`, `AN1-B10`, `AN2-B02` (12) | `AN2-B07`, `AN2-B09` (2) |
| **Sum** | **109** | **95** | **14** |

`WD2-B04` builds the web's garden picker in today's status block; it stays, because V1's sign-off waits for it, and
`WD2-P71` moves what it built into the garden button.

### 2.2 The twelve held lines

Set to `skip` on the operator's order of 2026-12-30 (`EA-11` (a), and `EA-02` (b) for the two of the Server). Each is
taken up by a plan line of section 6, whose act sets it back, amends it or replaces it (rule 3). None stays held
without such a line.

| Held line | Queue | Taken up by | Read against |
|---|---|---|---|
| `SV2-B13` | Server | `SV2-P70` | chapter 11 section 3: the door for an administrator who is a person with an account |
| `SV2-B14` | Server | `SV2-P70` | chapter 11 section 3: `make-admin` names an account |
| `PY2-B02` | PyApp | `PY2-P76` | slice `E-PY6`, Plants and the plant page |
| `PY2-B03` | PyApp | `PY2-P71` | slice `E-PY1`, the desktop's frame |
| `PY2-B05` | PyApp | `PY2-P76` | slice `E-PY6`, Plants and the plant page |
| `PY2-B06` | PyApp | `PY2-P75` | slice `E-PY5`, Garden |
| `PY2-B09` | PyApp | `PY2-P73` | slice `E-PY3`, another garden in place |
| `WD2-B01` | Dashboard | `WD2-P72` | slice `E-WD2`, Today and Tasks |
| `WD2-B02` | Dashboard | `WD2-P73` | slice `E-WD3`, Garden; what is left of its part for the plant goes to `WD2-P74` |
| `WD2-B03` | Dashboard | `WD2-P74` | slice `E-WD4`, Plants and the plant page |
| `AN2-B07` | AndroidApp | `AN2-P71` | slice `E-AN1`, the phone's bar: the garden in every header |
| `AN2-B09` | AndroidApp | `AN2-P71` | slice `E-AN1`, the phone's bar |

Six open lines cannot start while the two of the Server are held: `SV2-B19`, `SV2-B20`, `SV2-B26`, `SV2-B21`,
`SV2-B22` and `SC2-B42`. So `SV2-P70` is the first line of the Server's queue. No open line requires one of the ten
client lines.

The `requires` of `AN2-P25`, `PY2-P02`, `PY2-P22` and `PY2-P36` in section 6 differ from their source, because its
`<plan id>*` also counts a held line (`AN2-B07`, `PY2-B02`, `PY2-B09`), which may stay `skip` for good: they name the
plan act, its lines that are not held, and with a star the plan line that takes the held one up (Workspace
`D-2026-12-31-04`).

### 2.3 Two other queued lines that are read again

| Line | Verdict |
|---|---|
| `SC2-B51` | read again: runs as it is written; `SC2-P72` gives its pages their places in the frames |
| `SC2-O03` | read again: the six re-pin lines it would place are not placed: each frame line pins design `2.0.0` with every version since its last pin; `SC2-P72` rewrites its note |

### 2.4 The lines in no queue

| Suite | Lines | Stays | Read again | Replaced, falls away |
|---|---|---|---|---|
| SharedContracts | 11 | `SC2-P01`, `SCGP2-P02`, `SCGP2-P03`, `SC2-P24`, `SCGP2-P22`, `SC2-P36`, `SC2-P39` (7) | `SCGP2-P01`, `SC2-P41`, `SC2-P63`, `SC2-P64` (4) | — |
| Server | 14 | `SV2-P02`, `SVGP2-P01`, `SV2-P22`, `SVGP2-P20`, `SV2-P32`, `SV2-P36`, `SV2-P37`, `SV2-P38`, `SV2-P39` (9) | `SV2-P35`, `SV2-P67`, `SV2-P64`, `SV2-P65`, `SV2-P66` (5) | — |
| PyApp | 21 | `PY2-P03`, `PYGP2-P02`, `PYGP2-P03`, `PYGP2-P04`, `PYGP2-P06`, `PYGP2-P20`, `PYGP2-P21`, `PYGP2-P22`, `PY2-P37` (9) | `PY2-P01`, `PY2-P02`, `PYGP2-P01`, `PYGP2-P05`, `PY2-P20`, `PY2-P22`, `PY2-P31`, `PY2-P32`, `PY2-P34`, `PY2-P35`, `PY2-P36`, `PY2-P61` (12) | — |
| Dashboard | 28 | `WD2-P03`, `WGP2-P02`, `WGP2-P03`, `WGP2-P04`, `WGP2-P06`, `WD2-P23`, `WGP2-P21`, `WGP2-P22`, `WGP2-P23`, `WD2-P37`, `WD2-P38` (11) | `WD2-P01`, `WD2-P04`, `WGP2-P01`, `WGP2-P05`, `WD2-P21`, `WD2-P22`, `WD2-P31`, `WD2-P32`, `WD2-P33`, `WD2-P34`, `WD2-P35`, `WD2-P36`, `WD2-P61`, `WD2-P62`, `WD2-P63`, `WD2-P64` (16) | falls away: `WD2-P02` (`WD2-P22` plans it, larger: section 10 of the runbook of 2026-12-24) (1) |
| AndroidApp | 16 | `AN2-P05`, `AN2-P36` (2) | `AN2-P01`, `AN2-P02`, `AN2-P03`, `AN2-P06`, `AN2-P21`, `AN2-P22`, `AN2-P23`, `AN2-P25`, `AN2-P32`, `AN2-P33`, `AN2-P34`, `AN2-P35`, `AN2-P61` (13) | replaced: `AN2-P04` by `AN2-P73` (slice `E-AN3`) (1) |
| **Sum** | **90** | **38** | **50** | **2** |

Section 6 has each of them: what a line that is read again is read against, and what every carried line requires in
its queue. The "Queue when" of a carried line's source is written into its `requires` there (built: `<plan id>*`;
planned: the id; "V1 is tagged in this suite": `SY1-O01`), so that the driver holds a line back and no supervisor has
to.

### 2.5 The lines that the handover of 2026-12-30 held back

- `ADM1-B48`, `ADM1-B49`, `ADM1-P04`, `ADM1-P05` and through them `ADM1-B50` ("on hold until the operator chooses the
  phone's concept"): **released.** The concept is chosen, and V1 is released in today's frames (`EA-51`): the five
  belong to V1's design migration and run as they are written. Whoever supervises no longer keeps them out of a run.
- `AN2-B07` and through it `AN2-B09`: two of the twelve held lines; `AN2-P71` takes them up.
- "Lines to place": `SV2-O01` asks for `SC2-P01` in SharedContracts' queue, which section 6 has; `SC2-O03` is read
  again (section 2.3).
- "Plan lines not queued yet" of the orders A and B and of the ideas: all are carried in section 6.
- The web's and the desktop's pages meanwhile (its section 7): answered by `EA-11` (a); the ten client lines are held,
  repairs and functions go on.

### 2.6 What "stays" does not promise

A line that stays was not read in full for this runbook; its head and its note were. A plan act that meets a
contradiction with the new frame in such a line treats it as read again (rule 4), and says so in its journal.

## 3. Decisions taken

The operator's answers of 2026-12-30 to chapter 08 of the architecture proposal, in their words: "EA-01: c). I want to
sign in as admin to have the extra admin panel shown. EA-02: b). EA-03 to EA-04: recommended. EA-05: daily, as drawn
to see it directly. all other as recommended.", and the same day, to the three questions these answers opened and to
the hold: "yes, set the twelve lines to skip. All new questions as recommended." Each answer is a decision file of the
Workspace's `System_V2_Implementation` (`decisions/2026-12/D-2026-12-30-<file>.md`), which names what it reverses,
changes, widens or keeps; fifteen earlier decision files point forward to it. `EA-02` reverses the operator's own
earlier word (`R-A7`), and its file says so.

| Id | File | Answer | Decision | Against what was recorded |
|---|---|---|---|---|
| `EA-01` | `-101` | (c), against the recommended (b) | The desktop signs in as administrator and shows the Administration's panel | reverses, changes |
| `EA-02` | `-102` | (b), against the recommended (a) | The administrator is a role on the gardening account | reverses, changes |
| `EA-03` | `-103` | (a) | One page "Rules" for the rules of the service | reverses, widens |
| `EA-04` | `-104` | (a) | The channel to the server's machine is `admin.py`, local or over SSH | widens |
| `EA-05` | `-105` | (c), against the recommended (a) | The machine looks for a newer version once a day | reverses, against the reason of |
| `EA-06` | `-106` | (a) | Enrichment on the Server, with proposals | widens |
| `EA-07` | `-107` | (a) | All of one's gardens: counts in the switcher, no pooled list | — |
| `EA-08` | `-108` | (a) | The desktop syncs by itself | changes |
| `EA-09` | `-109` | (a) | Another garden on the desktop: a handover that looks like a switch in place | changes |
| `EA-10` | `-110` | (a) | A record edited twice is settled per value in the browser | changes |
| `EA-11` | `-111` | (a) | The ten client lines that would build into the old frames are held | changes |
| `EA-12` | `-112` | (a) | The phone reads the garden plan, and later places a plant on it | widens, reverses |
| `EA-13` | `-113` | (a) | The phone's new structure comes page by page | — |
| `EA-14` | `-114` | (a) | The phone's new functions are those drawn | — |
| `EA-15` | `-115` | (a) | Light by day and the size "garden" on the phone | reverses, changes |
| `EA-16` | `-116` | (a) | The desktop's menu bar is hidden and shown by Alt | changes |
| `EA-17` | `-117` | (a) | "Areas": Locations becomes a view of Garden, and the word is "area" | changes |
| `EA-18` | `-118` | (a) | "To check" is one place with three kinds | reverses |
| `EA-19` | `-119` | (a) | The phone's tab Tasks goes | reverses |
| `EA-20` | `-120` | (a) | No weekly e-mail until the operator names a mail account | — |
| `EA-21` | `-121` | (a) | The web's frame: six destinations, the group Data, a top bar with Add and one field | reverses |
| `EA-22` | `-122` | (a) | The desktop's frame: the web's order, Back and Forward, breadcrumb, status bar | reverses |
| `EA-23` | `-123` | (a) | One family of words across the three clients | changes |
| `EA-24` | `-124` | (a) | The phone's frame: Today · Garden · capture · Plants · More | reverses |
| `EA-25` | `-125` | (a) | A wish is a plant with the status `planned`; six stages computed from fields | reverses |
| `EA-26` | `-126` | (a) | A label is read on the phone only | — |
| `EA-27` | `-127` | (a) | A capture reaches the desk: a plant marked `capture_open` | reverses, widens |
| `EA-28` | `-128` | (a) | Invitations stay as recorded | — |
| `EA-29` | `-129` | (a) | "Join with a code" takes a pasted invitation link | — |
| `EA-30` | `-130` | (a) | The garden stands in the web's address as a short stable id | — |
| `EA-31` | `-131` | (a) | Devices: my own by name; of other members only name, kind of app and time | — |
| `EA-32` | `-132` | (a) | The matrix of accounts and gardens is to read | — |
| `EA-33` | `-133` | (a) | Restore in three stages | — |
| `EA-34` | `-134` | (a) | Photos without a plant are shown as a number | — |
| `EA-35` | `-135` | (a) | Keys of plant sources are entered at the desktop and kept in the machine's `.env` | widens, does not meet |
| `EA-36` | `-136` | (a) | The machine's configuration is set from the desktop, for known keys | widens |
| `EA-37` | `-137` | (a) | The channel serves the local kind on every host; SSH is proven against Linux | — |
| `EA-38` | `-138` | (a) | The frost notice stays the app's own daily run | — |
| `EA-39` | `-139` | (a) | A page the design does not draw keeps its contract and gets a place | — |
| `EA-40` | `-140` | (a) | The rotation line of an area states what stood there | — |
| `EA-41` | `-141` | (a) | Years on the plan are a filter over the lives of plants | — |
| `EA-42` | `-142` | (a) | An area is the existing `garden_location` | — |
| `EA-43` | `-143` | (a) | Queries and recipes live in the library and are not synced | — |
| `EA-44` | `-144` | (a) | A garden archive is always read into a new garden | — |
| `EA-45` | `-145` | (a) | The design's version is `2.0.0` | — |
| `EA-46` | `-146` | (a) | On the desktop one value is edited in place; creating stays a dialog | changes |
| `EA-47` | `-147` | (a) | Search: harvest is no kind of the find route | — |
| `EA-48` | `-148` | (a) | A proposal is settled by any editor of a garden that uses the species | — |
| `EA-49` | `-149` | (a) | Where a picture's number differs from a recorded one, the recorded value stands | — |
| `EA-50` | `-150` | (a) | A restore is confirmed by its preview's number and the server's address | — |
| `EA-51` | `-151` | (a) | V1 is released in today's frames; each client's frame follows its tag | — |
| `EA-52` | `-152` | (a) | The backups' second folder is not encrypted, and the page says so | — |
| `EA-53` | `-153` | (a) | The plan of the ecosystem V2 design lives in each suite's live V2 packages | — |
| `EA-54` | `-154` | (a) | The first plant sources on the Server need no key and allow keeping a fact | — |
| `EA-55` | `-155` | (a) | An update is a tag of the Server's repository, built on the machine | — |
| `EA-56` | `-156` | (a) | The admin panel opens by a sign-in of its own, on the web and on the desktop | changes |
| `EA-57` | `-157` | (a) | The administrator sees numbers and names, never a garden's content | — |
| `EA-58` | `-158` | (b) | "Install tonight" is built as drawn | — |

**Taken inside the answers, for review: not the operator's word.** Chapter 11 section 3.6 took three points that the
answers imply and did not state. They stand until the operator says otherwise:

| File | Taken, for review | Read by |
|---|---|---|
| `-159` | The one-time code is asked at an administrator's ordinary sign-ins | `SV2-P70` (the plan act of `SV2-B13` may choose the other way) |
| `-160` | Ending the session at the sign-in service now ends a session of the same person; that the phone's and the desktop's tokens survive it is to be tried | `SV2-P70` |
| `-161` | Acts on an administrator's account are refused until the right was ended | `SV2-P64` |

**What the answers leave open,** and which line settles it:

| Left open | Settled by |
|---|---|
| Where the web app's build comes from at an update (`EA-55`; chapter 05 section 7) | the plan act of `SV2-P82`: a way that needs no publishing and no money, recorded; else it asks, and its row is gated (section 8) |
| The first plant sources of the Server (`EA-54`) | the plan act of `SV2-P74` names them from the audit's research in a decision file, for the operator's veto; nothing waits for the veto |
| How long the desktop takes to start, and so how the handover of `EA-09` feels | measured by the plan act of `PY2-P73`, said in its journal |
| What a put-back needs across devices (the trash, `EA-33`) | `SC2-P84` reads `PY2-B04` and its decision first |
| A weekly e-mail (`EA-20`) | not planned: slice `E-SV15` waits for a mail account (section 8) |
| Sizes | estimates: rule 7 says what a plan act does when a slice is larger than three batches |

## 4. The order of work

Seven lanes run beside each other, one per suite and one for the superproject. The waves order what a user gets;
inside a lane the lines run one after another, and a line of a later wave runs early where its `requires` are met. The
order of the roadmap holds in every wave: SharedContracts announces, the Server serves, SharedContracts regenerates
the clients, a client's frame comes before the pages that go into it.

**Two points are fixed by the answers.** The three client frames (`WD2-P71`, `PY2-P71`, `AN2-P71`) wait for `v1-final`
in their suite, and with them every client line behind them; the contract and Server lines do not (`EA-51`; chapter 09
section 1). And the first step of the Server's lane is the door of the Administration read again for an administrator
with a gardening account (`SV2-P70`, for `SV2-B13` and `SV2-B14`).

| Wave | Superproject | SharedContracts | Server | Dashboard | PyApp | AndroidApp | Workspace |
|---|---|---|---|---|---|---|---|
| **0** Decide and draw | `SUP-10`; `SUP-8` when its lines are met | `SC2-P71`, `SC2-P72`, `SC2-P74`, `SC2-P01` | `SV2-P70`; then today's lines | today's V1 lines | today's V1 lines | today's V1 lines | the release chain |
| **1** The three frames | — | `SC2-P73`, `SC2-P75`, `SC2-P81` | `SV2-P71` | `WD2-P71` | `PY2-P71`, `PY2-P72` | `AN2-P71` | `SY2-P71` |
| **2** The garden without a plan, and the daily pages | — | `SC2-P76`, `SC2-P82`, `SC2-P83` | `SV2-P72`, `SV2-P73` | `WD2-P72`, `WD2-P73`, `WD2-P74`, `WD2-P75` | `PY2-P73`, `PY2-P74`, `PY2-P75`, `PY2-P76` | `AN2-P72`, `AN2-P73`, `AN2-P77`, `AN2-P79` | `SY2-P72` |
| **3** Getting it in, getting it right | — | `SC2-P77`, `SC2-P85`, `SC2-P86` | `SV2-P74`, `SV2-P75`, `SV2-P76` | `WD2-P76`, `WD2-P77`, `WD2-P78`, `WD2-P80` | `PY2-P77`, `PY2-P78` | `AN2-P74`, `AN2-P78` | `SY2-P73` |
| **4** The machine and the rules | — | `SC2-P87`, `SC2-P89` | `SV2-P77`, `SV2-P78`, `SV2-P79`, `SV2-P80`, `SV2-P81` | `WD2-P79` | `PY2-P80`, `PY2-P81`, `PY2-P82`, `PY2-P85` | — | `SY2-P74` |
| **5** Depth | — | `SC2-P90`, `SC2-P84` | `SV2-P82`, `SV2-P83`, `SV2-P84`, `SV2-P86`, `SV2-P90` | `WD2-P81` | `PY2-P79`, `PY2-P83`, `PY2-P84` | `AN2-P75`, `AN2-P76` | `SY2-P75` |

| Wave | A user gets | Releasable because |
|---|---|---|
| 0 | nothing yet | the clients pin their design version; an announced field changes no answer |
| 1 | the new frame with every page of today in it; the desktop syncs by itself | each client's frame is whole alone; a client in the old frame and one in the new work on one Server |
| 2 | areas, placing by the list, Today with Now, Tasks, Harvest, pictures, the plant page; the plan to read on the phone | every field is additive; a page ships when its route is served |
| 3 | capture on the phone finished at the desk; enrichment with proposals; To check; wishes and the pipeline | proposals and runs are the Server's own stores; an old client sees facts as before |
| 4 | the desktop's group System for an administrator who signed in; the rules page | the desktop's administrative calls pass the one guard; the channel adds no network door; the web reads what the machine reported |
| 5 | placing on the phone's plan; layers and years; queries and recipes; update with the daily look and Install tonight; restore into a copy; the trash | each stands alone; mail (`E-SV15`) is not planned |

Wave 4 depends on nothing of waves 2 and 3 but the desktop's frame: in the Server's and the PyApp's lane it runs
beside them. The planner's own program (`GP2-A` to `GP2-J`, own objects, align), the Administration's plan and the
features `N1` to `N15` go on in their own lines (the carried lines of section 6); where one of their pages gets a
place from a slice, its line stands behind that slice.

**The critical path:** `SC2-P71` → `SC2-P72` → `v1-final` in each client (`SY1-O01`) → the three frames. Nothing a
user sees moves before the tag. What starts at once: `SV2-P70`, `SC2-P71`, `SC2-P74`, and behind them every Server
line whose `requires` are done.

### What the program costs

The measured price of a step is 6.20 USD: 353 steps of the driver since 2026-12-23 cost 2,184.98 USD (a plan act 5.57,
a batch 6.54; a step of the V2 packages alone 7.00, a step on Fable 14.10). A slice's upper size is that of the
roadmap: one, two or three batches.

| Wave | Plan lines | Batches at the upper size | Steps | About |
|---|---|---|---|---|
| 0 | 4 | 10 | 14 | 90 USD |
| 1 | 9 | 20 | 29 | 180 USD |
| 2 | 18 | 40 | 58 | 360 USD |
| 3 | 15 | 33 | 48 | 300 USD |
| 4 | 13 | 26 | 39 | 240 USD |
| 5 | 14 | 26 | 40 | 250 USD |
| **Sum** | **73** | **155** | **228** | **1410 USD** |

Beside it stand the 88 carried plan lines, which are not new work of this design: at the two batches that a plan line
of the V2 packages has made so far (83 batches from 40 plan lines), about 88 plan acts and 176 batches, 1600 USD. The
roadmap counts 45 of them inside its slices, so the two sums overlap; together they are the upper bound.

## 5. The superproject steps and the design steps of SharedContracts

Each block is the whole prompt of one session. A `SUP` step is started by the driver from the superproject's queue,
with the model and effort of its line; a design step is a plan line of SharedContracts' queue (section 6), whose note
sends the session here.

### SUP-8 — the flip: new folders, new names, closed registers, guides

Opus, high. Carried as it stood from the runbook of 2026-12-24 (amended there at `SUP-4` with the hand list of the
rehearsal). Added on 2026-12-30, and nothing else: the name of this runbook; `runbook_lines.py` among the scripts
whose paths it corrects; the open queue lines that name a moved file of another repository. A line of the
superproject's queue with the lock `ALONE`: the driver starts it when no other lane has a step and starts none beside
it (about three hours; every tree clean); restart the driver after it. Predecessors: `SUP-5`, `SUP-6`; the PyApp's
`PY1-P11` and every line it wrote.

```
Step SUP-8 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md, carried as it stood from docs/plans/2026-12-24_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master and in the six suites on main. CLAUDE.md binds you.

Check first: drive.py status shows no lane with a step but this one; git status is clean in all seven repositories; every red of the rehearsal evidence of SUP-7 has its cause there; the Repo Hygiene Kit has the tag v0.4.0; PY1-P11 and every line it wrote are done. Else write the fact to .tmp/orchestrator/question.md and stop.

Read first: docs/evidence/2026-12-24_EVIDENCE_restructure-rehearsal.md, sections 3 to 6. Files have been born since: run plan again, and give each file that no line covers its rule before the first apply; implementation/FINDINGS.md (SUP-4, in every repository) is such a file and stays where it is, as implementation/QUEUE.md does.

Scope, one repository after the other in this order: Workspace, SharedContracts, Server, Dashboard, AndroidApp, PyApp, superproject.
1. Install Kit 0.4.0 and commit that first, by itself: install.py --target <repo>, then the same with --force. The name form has no pin key in 0.4.0: it is a column of the pin's roots table, and apply writes it as date-first.
2. restructure.py apply --repo <name> --entry-id <D-id>, then verify. The decision entries it needs (the docs/ root, the released holds, the changed roots and exemptions, the name form) get ids after the search of session rule 7 and cite MASTER_RUNBOOK section 3, R-11. A root that ends hands its Renamed table to the root that takes its files: every old name still resolves after it. apply never commits; on a red it leaves the tree staged.
3. By hand, in the same commit, what the rehearsal's section 5 lists and no script does. Line numbers are those of its day: find the text.
   - Server: tests/stack/helpers.py builds docs/guide/local_android_test_environment.md from pieces, now docs/guide/, and no static check sees it; scripts/seed_garden_plan_bound.py has a line that the longer path makes too long; scripts/orchestrator/nightly.py of the superproject reads the same document (USER_DOC).
   - PyApp: docs joins the root list of tests/test_repo_hygiene.py, with the decision entry that the test asks for.
   - Dashboard: implementation/System_V1_Implementation/CONTEXT_INDEX.md names the superproject's old rework folder; e2e/validation-smoke.spec.ts writes its evidence into the MVP package, which is archived by then.
   - Workspace: System_Design_Architecture leaves the live list of scripts/gate_packages.py; the sentence "The first active package is" of implementation/README.md goes; its list of known link breaks grows by the moves, each line with its cause.
   - The old name form as rule text, 13 places: each suite's CLAUDE.md, the superproject's, the README.md of Design_Migration_V1 in the PyApp (two), the Dashboard and the AndroidApp, and the Dashboard's Design_Migration_V1/CONTEXT_INDEX.md; the block of KIT-1 in the runbook of 2026-12-24 quotes it and stays.
   - The layout table of every guide is the new tree; in the superproject's also the lines on the old roots.
4. In the superproject also: the paths in scripts/orchestrator/ (drive.py, nightly.py, and runbook_lines.py with the names of this runbook and of its four sources), in scripts/gate.toml and in the notes of implementation/QUEUE.md; the three guards: the live and the frozen package lists of check_batch_packages.py (System_Design_Architecture is archived), the folder names of check_package_newlines.py, which does not notice one that is gone, the list of retired skills of check_harness_parity.py; the skills that name docs/audits/ or a moved guide; .agents/README.md; the registers of 03_folders.md finding FO-07: closed by script, a line without an owner goes into the Findings: block of your report, which brings it onto the FINDINGS page of its suite (NOW.md is the driver's and takes no text), then archived; the guide texts of areas/02_skills.md row 4 (SK-06, SK-11, SK-12, SK-17, SK-18, SK-22), in which the sentence about history packages becomes "everything under implementation/ is live". And in each suite's own commit: the open lines of its implementation/QUEUE.md that name a moved file of another repository get the new name (the lines of this runbook name docs/plans/2026-12-30_PROMPTS_master-runbook.md and the Workspace's docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture).
5. Per repository the Kit's commit and one commit for the rest, each suite's gate once after it (session rule 2: one gate at a time per suite), then the superproject commit that moves the six gitlinks. The driver runs every gate once more when you have ended, and then pushes.

Constraints: nothing is deleted. A red hygiene check, link check or gate stops the flip at that repository with the tree as it is and the cause in your report; you do not go on to the next. AGENTS.md and .codex/** are not edited beyond the Kit installer's marker blocks. No push.

Done when: in every repository the hygiene check is green with name-form date-first, verify finds no old name in live text and every old name in a Renamed table of a root that is still there, the gate is green, and drive.py dry-run reads the seven queues; your report lists per repository the moves, the references rewritten and the decision ids.

Commit lines: per repository "layout: docs/ tree and date-first names (audit FO-01 to FO-03)"; superproject the same and "six gitlinks".
```

Its line in the superproject's `implementation/QUEUE.md`:

```
| todo | SUP-8 | task | opus | high | ALONE | SUP-5, SUP-6, PY1-P11* | docs/plans/2026-12-30_PROMPTS_master-runbook.md "SUP-8"; the flip, about three hours; the driver stays up and holds every lane |
```

### SUP-10 — every line of the program into its queue

Opus, high. A line of the superproject's queue with the lock `ALONE`, because it commits in the six suites: the driver
starts it when no other lane has a step (about twenty minutes). Predecessor: `SV2-P70`, because three lines name
`SV2-B13` and `SV2-B14` and must name what that act left of them.

```
Step SUP-10 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md). You work in G:\Programmierung\PlantLibrary on master and in the six suites on main. CLAUDE.md binds you.

Check first: drive.py status shows no lane with a step but this one; git status shows implementation/QUEUE.md unchanged in all seven repositories; SV2-P70 is done. Else write the fact to .tmp/orchestrator/question.md and stop.

Read first: sections 1, 2 and 6 of the runbook; in scripts/orchestrator/README.md the section on runbook_lines.py.

Scope:
1. What SV2-P70 left. If it replaced SV2-B13 or SV2-B14 by other lines (the two then stand as skip and their notes name the keys that replace them), put the new keys in place of the old ones in the requires of the runbook's lines that name them (section 6: SV2-P77, SV2-P78 and SV2-P79 do), in the runbook itself, before a line is placed.
2. python scripts/orchestrator/runbook_lines.py placed names the lines that no queue has. Put each into the queue of its suite as python scripts/orchestrator/runbook_lines.py emit <id> prints it, never retyped: at the end of the queue's table, first the suite's lines that stay, then its new lines, then its lines read again, each group in the order of section 6. A line that stands in a queue already is left as it is, whatever it says there.
3. Nothing else changes in a queue: no line is moved, set to skip or set back, and no note of a line that stands there is touched.
4. One commit in each suite whose queue got lines, by explicit path, the file with its own line endings; then one commit in the superproject with the moved gitlinks and, where point 1 changed it, the runbook. In that commit the row of SUP-10 in the runbook's ledger (section 9) says done, with the date and the count of lines placed.

Constraints: the lines are carried, not judged: a line whose text seems wrong is placed as it is and named in the Findings: block of your report. A line that the driver's parser refuses is not placed; say which and why. No push: the driver pushes.

Done when: no line of section 6 stands outside a queue; the driver's parser and view read all of them without a finding; drive.py dry-run reads the seven queues and names no line of the runbook as one that can never start.

Commit lines: per suite "queue: <first id> to <last id> from the master runbook" (with the count where the ids are many); superproject "rework: the lines of the ecosystem V2 program stand in their queues".
```

Its line in the superproject's `implementation/QUEUE.md`:

```
| todo | SUP-10 | task | opus | high | ALONE | SV2-P70 | docs/plans/2026-12-30_PROMPTS_master-runbook.md "SUP-10"; every line of the ecosystem V2 program into its queue, about twenty minutes; the driver stays up and holds every lane |
```

### SC2-P71 — design step `E-SC1`: the Gallery's parts for the three frames

Opus, high. A plan line of SharedContracts (section 6 has it); wave 0; requires nothing.

```
Plan line SC2-P71 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md of the superproject, which a session of this suite reads as ../docs/plans/…). You work in PlantLibrary_SharedContracts on main, with plan-batch, on implementation/System_V2_Implementation. The superproject's CLAUDE.md and this suite's bind you; section 1 of the runbook has the rules of every plan line.

Read first, in PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/ of the superproject (chapter 11 holds where it differs): 02_EXPERIENCE.md sections 1, 4 and 5; 09_ROADMAP.md section 2.1, slice E-SC1. The pictures are beside it, in docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-final-design/mockups/. Here: design/gallery/AUTHORING.md, design/DESIGN_VERSION.md, and how the last design minors were planned (the batches SC2-B48 to SC2-B51 and SC2-B58).

Scope: plan design step E-SC1, the parts that the three frames are built from, as Gallery components in both themes with their states, before a frame or a page is drawn:
- the garden button with its menu and the counts; the command field with its result groups (records, commands, add as a new plant); the Add menu and, on the phone, the capture sheet; the view switch of a destination;
- the sync line and the sync panel; the picture card and the picture wall; the two-sided row with its result; the stage column and its card; the layer switches and the year chips of the plan's bar;
- for the desktop the history buttons with their list, the breadcrumb, the segments of the status bar, the step row of a guided act and the live log view; for the phone the bottom bar with a centre entry;
- one role for text over a photo, in both themes, with its contrast shown; the second size step garden for the phone's type and targets (decision EA-15, D-2026-12-30-115 of the Workspace's System_V2_Implementation).
These are design minors: the versions after the one that SC2-B51 and SC2-B58 leave. The major 2.0.0 is the next line's, SC2-P72: no shell and no page contract changes here.

Constraints: additive: no component of today changes its form, and no client is touched. A part that today's Gallery has under another name is extended, not doubled; the journal says which. Where a picture of the design differs from a recorded value, the recorded value stands (EA-49). At most three batches, cut by family of parts; each leaves the Configuration valid at its version. No re-pin line for a client: the frame lines pin 2.0.0.

Done when: every part of the table in 02_EXPERIENCE.md section 5, the role and the size step stand in a batch; the queue lines of the batches stand directly behind this line.

Commit line: "plan: System_V2_Implementation - E-SC1 the Gallery's parts for the frames".
```

### SC2-P72 — design step `E-SC2`: design `2.0.0`

Fable 5.2, xhigh, with the reason in the block. A plan line of SharedContracts; wave 0; requires the batches of
`SC2-P71`, and `SC2-B58` and `SC2-B51`.

```
Plan line SC2-P72 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md of the superproject, which a session of this suite reads as ../docs/plans/…). You work in PlantLibrary_SharedContracts on main, with plan-batch, on implementation/System_V2_Implementation. The superproject's CLAUDE.md and this suite's bind you; section 1 of the runbook has the rules of every plan line. Fable 5.2 at xhigh: the three clients pin this version and move every page of today by it; a shell that is wrong, or a page without a place, costs each of them weeks.

Read first, in PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/ of the superproject (chapter 11 holds where it differs): 02_EXPERIENCE.md whole (the three frames; the vocabulary; section 3 with the place of each of the 79 page contracts of today; section 4 with what changes in the design contracts); 06_CLIENTS.md sections 1 and 5; 09_ROADMAP.md section 2.1, slice E-SC2. The decisions EA-13 to EA-24, EA-39, EA-45, EA-46, EA-49 and EA-51 are the files D-2026-12-30-113 to -124, -139, -145, -146, -149 and -151 of the Workspace's System_V2_Implementation. The pictures are beside it, in docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-final-design/mockups/. Here: the batches of SC2-P71, SC2-B51 and SC2-B58 as built; design/DESIGN_VERSION.md and its change order; tests/contract_validation/test_design_order_pages.py; section 3 of this package's decisions D-2026-12-28-13 and D-2026-12-27-25.

Scope: plan design step E-SC2, design 2.0.0:
1. C-14 Navigation: the destinations and their order per stack, the centre entry that opens a sheet, the sentence on P-DS-10. The model per stack stays: sidebar, sidebar, bottom bar (EA-21, EA-22, EA-24).
2. The three shells of the page anatomy. The web's: the garden in the address and the garden button, six destinations and the group Data, the top bar with Add and the command field, the page bar, the sync line. The desktop's: history, breadcrumb, the command field, the sidebar's groups in the web's order, the status bar as the one home of the sync state, the menu bar hidden and shown by Alt, the group System named and left without pages. The phone's: the garden in every header, the bar of five with the centre entry, the capture sheet. On the desktop one value is edited in place (EA-46).
3. The vocabulary of 02_EXPERIENCE.md section 2 in the contracts and the product texts: one family of words on three clients (EA-17, EA-18, EA-23).
4. Every page contract of today gets its place and its way in, as 02_EXPERIENCE.md section 3 has it: its regions, texts and assertions move with the page; Garden becomes Garden settings, twice, and Switch_garden gets its new name; Search retires on web and desktop; a page that the design does not draw keeps its contract and gets a place (EA-39). The pages of SC2-B51 are among them.
5. The tests of this suite that pin the old shells change with the contract they pin.
6. The version is 2.0.0 (EA-45), with what a client has to edit listed once per client, for the frame lines WD2-P71, PY2-P71 and AN2-P71: each of them pins 2.0.0 together with every version since its last pin.
7. The note of the open line SC2-O03 in this suite's queue is rewritten: the re-pin lines WDM1-P06, WDM1-P07, ADM1-P06, ADM1-P07, PYDM1-P06 and PYDM1-P07 are not placed, because each frame line pins 2.0.0, and nothing is left there for the operator but to acknowledge the line. A decision file records it and names D-2026-12-28-13 and D-2026-12-27-25.

Constraints: no new function and no new page: this step moves and renames. No assertion of a page is dropped without a row that says why. V1 is released in today's frames (EA-51): nothing here changes what a client reads that pins an older version, and no client is touched. Decision files, each naming what it replaces, record what changes of P-DS-10 and of the recorded answers that the old shells rest on (02_EXPERIENCE.md section 4 names them). At most three batches, cut so that each leaves the Configuration valid: C-14 and the shells first, then the pages of the web, then the pages of the desktop and the phone. If three do not hold it, the rest goes as one line onto implementation/FINDINGS.md, and no page is left without its place in a batch or in that line.

Done when: every row of the table in 02_EXPERIENCE.md section 4 but the roles and tokens, which SC2-P71 planned, is in a batch; every page contract of today is named with its place, counted against the three lists of section 3; the queue lines of the batches stand directly behind this line, and the last of them ends with the version 2.0.0.

Commit line: "plan: System_V2_Implementation - E-SC2 design 2.0.0".
```

### SC2-P73 — design step `E-SC3`: the daily pages on three clients

Opus, high. A plan line of SharedContracts; wave 1; requires the batches of `SC2-P72`.

```
Plan line SC2-P73 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md of the superproject, which a session of this suite reads as ../docs/plans/…). You work in PlantLibrary_SharedContracts on main, with plan-batch, on implementation/System_V2_Implementation. The superproject's CLAUDE.md and this suite's bind you; section 1 of the runbook has the rules of every plan line.

Read first, in PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/ of the superproject (chapter 11 holds where it differs): 02_EXPERIENCE.md sections 1 to 3; 03_DOMAIN.md sections 1, 2 and 11; 04_SERVER.md sections 3 and 12; 10_TRACE.md section 4; 09_ROADMAP.md section 2.1, slice E-SC3. The pictures are beside it, in docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-final-design/mockups/. Here: the batches of SC2-P72 as built, and those of SC2-P74.

Scope: plan design step E-SC3, the page contracts of the daily pages on web, desktop and phone, with their Gallery pages in both themes: Today with Now and the count to check; Garden with its views Areas, Plan, and Plan and plants; Plants as Pictures and as List; the plant page with its eight parts; Tasks as List and Month; Harvest; Year. A page that has a contract today is changed, never written a second time.

Constraints: the frame is SC2-P72's and does not change here. A page says what it shows while its route is not served, so that a client ships it when the route is there and not before. The words are those of 02_EXPERIENCE.md section 2. A page names only fields that are served today or announced by the batches of SC2-P74. One picture rule on three clients. Design minors after 2.0.0, and no re-pin line for a client: a client's batch that builds a page pins the version that holds its contract. At most three batches, cut by destination, not by client.

Done when: each page named above has its contract for each of the three clients, or the journal says, with the place in the design, why a client has none; the queue lines of the batches stand directly behind this line.

Commit line: "plan: System_V2_Implementation - E-SC3 the daily pages".
```

### SC2-P76 — design step `E-SC6`: getting it in, getting it right

Opus, high. A plan line of SharedContracts; wave 2; requires the batches of `SC2-P73` and of `SC2-P75`.

```
Plan line SC2-P76 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md of the superproject, which a session of this suite reads as ../docs/plans/…). You work in PlantLibrary_SharedContracts on main, with plan-batch, on implementation/System_V2_Implementation. The superproject's CLAUDE.md and this suite's bind you; section 1 of the runbook has the rules of every plan line.

Read first, in PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/ of the superproject (chapter 11 holds where it differs): 02_EXPERIENCE.md sections 1 and 3; 03_DOMAIN.md sections 4 to 8; 04_SERVER.md sections 1, 2, 4, 6 and 7; 06_CLIENTS.md sections 2.5 and 3; 10_TRACE.md section 4; 09_ROADMAP.md section 2.1, slice E-SC6. The decisions EA-07, EA-10, EA-12, EA-14, EA-18, EA-25 to EA-29, EA-31 and EA-48 are the files D-2026-12-30-<100 + n> of the Workspace's System_V2_Implementation. The pictures are beside it, in docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-final-design/mockups/. Here: the batches of SC2-P73 and SC2-P75 as built.

Scope: plan design step E-SC6, page contracts with their Gallery pages in both themes:
- web and desktop: To check with its three kinds (Values, Captures, Edited twice settled per value); Enrichment with runs, sources and what was taken; Wishes and plantings (Wishes with the shopping list, the Pipeline of six stages, the Seed box as a view); the garden menu with its counts and Garden settings with people and invitations; the sync panel; the command field over records;
- the phone: the capture flow (the label, check what was read, the place from the list of areas, saved, by name), To finish, Garden with the plan to read, the areas, the peek of a plant, layers and years, the harvest sheet, Gardens and sync with the devices, the tag pages (scan, an unknown tag, link a tag), and placing a plant on the plan, marked as the later release that it is (AN2-P75).

Constraints: a page names only fields that are served today or announced by the batches of SC2-P74 and SC2-P75. A viewer settles nothing and the page says so. Of other members a page shows only name, kind of app and time (EA-31). An unconfirmed reading of a label is never shown as a fact (EA-27). A wish is a plant with the status planned; the stages are computed, never stored (EA-25). Invitations as recorded (EA-28, EA-29). At most three batches; design minors after 2.0.0; no re-pin line for a client.

Done when: each page named above has its contract on the clients that the design draws it for; the queue lines of the batches stand directly behind this line.

Commit line: "plan: System_V2_Implementation - E-SC6 getting it in, getting it right".
```

### SC2-P77 — design step `E-SC7`: the Administration, System and Data

Opus, high. A plan line of SharedContracts; wave 3; requires the batches of `SC2-P72` and of `SC2-P75`.

```
Plan line SC2-P77 of the PlantLibrary master runbook (docs/plans/2026-12-30_PROMPTS_master-runbook.md of the superproject, which a session of this suite reads as ../docs/plans/…). You work in PlantLibrary_SharedContracts on main, with plan-batch, on implementation/System_V2_Implementation. The superproject's CLAUDE.md and this suite's bind you; section 1 of the runbook has the rules of every plan line.

Read first, in PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture/ of the superproject (chapter 11 holds where it differs): 11_ANSWERS.md sections 3 and 4, whole; 05_OPERATIONS.md sections 1 to 9; 06_CLIENTS.md sections 2.4 and 2.5; 07_SECURITY.md sections 1, 3 and 7; 04_SERVER.md section 10; 09_ROADMAP.md section 2.1, slice E-SC7. The decisions EA-01 to EA-05, EA-32 to EA-37, EA-43, EA-44, EA-50, EA-52 and EA-55 to EA-58 are the files D-2026-12-30-<100 + n> of the Workspace's System_V2_Implementation; -159 to -161 are three points taken for review. The pictures are beside it, in docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-final-design/mockups/. Here: the batches of SC2-P72 and SC2-P75 as built; the pages of the Administration that the design step SC2-P61 wrote.

Scope: plan design step E-SC7, page contracts with their Gallery pages in both themes:
- the web: the Administration's pages as tabs in the frame; the page Rules; the states of plant sources, backups and the database, to read;
- the desktop's group System: the sign-in as administrator that opens it, and its nine pages: Health; Server with services and the live log; Updates with the daily look, Look now, the five steps, back and Install tonight; Backups; Restore in three steps with its preview; Database and storage; Plant sources and keys; Configuration with Server, Service rules and This app; Users and gardens. Each page of the machine says what it shows when the channel is not set up on this computer and when the Server does not answer (11_ANSWERS.md section 3.3);
- the desktop's group Data: Queries and recipes; Import and export.

Constraints: numbers and names, never the content of a garden (EA-57). No page shows a key, a secret or a line of a configuration file beyond the keys it names; a key is typed and never shown again, and the words stored encrypted are not written (EA-35). The matrix of accounts and gardens is to read (EA-32). A guided act that loses data says what is lost before its last step; a restore is confirmed by its preview's number and the server's address (EA-50). The web starts nothing on the machine. Nothing is installed without an order (EA-58). A query reads and never writes (EA-43). At most three batches, cut as the three groups above; design minors after 2.0.0; no re-pin line for a client.

Done when: each page named above has its contract; the queue lines of the batches stand directly behind this line.

Commit line: "plan: System_V2_Implementation - E-SC7 the Administration, System and Data".
```

## 6. Queue lines by suite

Every line below can stand in its queue from the start: what it waits for is in its `requires` (rule 8). A line is put
into its suite's `implementation/QUEUE.md` in a commit of that suite ("queue: <ids> from the master runbook"), while
no step of that suite runs: at the end of the queue's table, first the suite's lines that stay, then its new lines,
then its lines read again, unless its entry names another place. `python scripts/orchestrator/runbook_lines.py emit
<id>` prints a line as it goes into its queue; `placed` says which lines stand in one; `check` reads all of them with
the driver's parser and view.

| Wave | Meaning |
|---|---|
| 0 | decide and draw: no predecessor outside the queues |
| 1 | the three frames, and what the Server and the contract announce for them |
| 2 to 5 | pages and functions, each behind the contract batch and the Server batch it builds on |

**A new line** is a plan line written out in full: its note says what to plan, from which chapter and section, into
which package, with which decisions, its bounds, when it is done, its risk and its commit line. Its batches go into
`batches/<KEY>.md` of the package it names, and their queue lines directly behind it (rule 7).

**A carried line** is a plan line of the runbook of 2026-12-24 ("runbook") or of one of the three `QUEUE_LINES.md` of
`docs/plans/2026-12-25_PROPOSAL_features/` ("order", "ideas", "admin"): its text is the row of its source, the `requires`
are those of its table row here, and the sentences named in the last cell are added to its note, `{line}` filled from
"Read against". The sentence `S-OPEN` closes every carried line that does not say it yet.

| Sentence | Text |
|---|---|
| `S-PAGE` | Read again for the ecosystem V2 frame (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): the pages of this line stand where the batches of {line} put them. Read those batches first, plan nothing they hold a second time, and name a page, a tab or an entry by its new place; when nothing is left, the line ends with a journal file. |
| `S-FRAME` | Read again for the ecosystem V2 frame (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): the frame that the batches of {line} built gives every page of this line its place and its way in (02_EXPERIENCE.md section 3 of the architecture proposal). Name a page, a tab or an entry by its new place, and plan nothing the frame holds a second time. |
| `S-ADMINPAGE` | Read again for the ecosystem V2 frame and against the decisions EA-01, EA-02, EA-56 and EA-57 (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): an administrator is a person with a gardening account, the Administration opens by a sign-in of its own, the desktop has a group System and the phone has no administration. The pages of this line stand where the batches of {line} put them: read those first and plan nothing twice. |
| `S-ADMIN` | Read again against the decisions EA-01, EA-02, EA-56 and EA-57 (rule 2 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): an administrator is a person with a gardening account, the desktop signs in as administrator and the Python client carries the administrative operations. {line} read the door again: build on what it wrote, and where this line's text says a separate account, the decision holds. |
| `S-ACTS` | Read again against the decisions EA-01, EA-02, EA-56, EA-57 and D-2026-12-30-161 (rule 2 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): an administrator is a person in the list of people, and blocking or removing an account that holds the right, or taking its one-time code away, is refused until the right was ended; read that point against this line's own rules and say in the journal what holds. {line} read the door again: build on what it wrote. The desktop calls these acts by the same routes (PY2-P85). |
| `S-STAMP` | Read again against slice E-SV1 of the ecosystem V2 design (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md; 04_SERVER.md section 7 of the architecture proposal): the stamp also carries the kind of app, as the batches of {line} announce it. It is planned here and nowhere else: SV2-P71 leaves it out. |
| `S-GLANCE` | Read again against slice E-SV1 and the decision EA-02 (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): a sign-in has its last exchange per garden from the batches of {line}, so the devices are built on that store and not a second time; the glance shows to the administrator's own account and needs no link between two accounts. |
| `S-WORDS` | Read again against the vocabulary of the ecosystem V2 design (02_EXPERIENCE.md section 2 of the architecture proposal; decision EA-23; rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): the catalogue takes the words that the batches of {line} fixed for all three clients. |
| `S-PLACE` | Read again for the ecosystem V2 frame (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): the planner's page stands in the frame where the batches of {line} put it (Garden, its view Plan); the page contracts of this line take that place and plan no shell. |
| `S-LAYERS` | Read again for the ecosystem V2 frame (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): the plan stands in the frame where the batches of {line} put it. The layers of this slice are the layer switches that WD2-P81 plans: whichever of the two runs second finds them built and plans none. |
| `S-YEAR` | Read again for the ecosystem V2 frame (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): the year on the plan is the year chips that the batches of {line} built (decision EA-41: a filter over the lives of plants). Plan the months, sun and shade on top of them and no second year. |
| `S-KEYS` | Read again against the decisions EA-06 and EA-35 (rule 4 of section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md): for a library bound to a server the plant sources are asked by the Server and a key is kept on the server's machine, as the batches of {line} built it. Plan here only what a library without a server still needs, and no key field that the Server's page replaces. |
| `S-AGAINST` | What G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-order/QUEUE_LINES.md, heading Against PL-ideas, says about this feature goes first. |
| `S-NONAME` | A stamp outlives a removed member: it then reads a removed member and keeps no name (G:/Programmierung/_orchestrator_cr/features_2026-12-24/PL-admin/DESIGN.md heading 8.8). |
| `S-WRITER` | The archive's writer is a function that the account export of line SV2-P66 calls for each owned garden. |
| `S-OPEN` | Open choices: the recommended option, by the operator's delegation of 2026-12-24, recorded as delegated |

One text of a source is changed when its line is placed (the Administration's page Server replaced the page Host):

| Line | | Text of the source | | Text in the queue |
|---|---|---|---|---|
| `WD2-P33` | strike | the page Host for a host admin, which shows and starts nothing (SYS-GOAL-DEFER-005), and one backup line in every member's Settings | put | one backup line in every member's Settings (the page Host is replaced by the page Server of the Administration, line WD2-P61) |

**Models.** A plan act is Opus at high. One is Fable at xhigh: `SC2-P72`, design `2.0.0`, which all three clients pin
and move every page by. Twelve are Opus at xhigh, each with its reason in the line: sync and schema (`SC2-P74`,
`SV2-P72`, `SV2-P90`, `SC2-P84`), the administrator's door and session (`SC2-P75`, `SV2-P70`, `SV2-P79`, `PY2-P85`),
the user's data and a household's server (`SV2-P80`, `SV2-P82`), and the three frames, which move every page at once
(`WD2-P71`, `PY2-P71`, `AN2-P71`). A carried line keeps the model of its source. The model of a batch is set by its
plan act.

### SharedContracts

The design steps `SC2-P71`, `SC2-P72`, `SC2-P73`, `SC2-P76` and `SC2-P77` have their whole prompts in section 5. The
served steps (`E-SC8`) stand one behind each Server slice; `SC2-P90` (the phone's placement, served) and `SC2-P84`
(the trash, announced) are two that the roadmap does not list and its slices `E-SV2` and `E-SV14` need.

**Lines that stay.** `SC2-P01` is written out, because its text is that of the Server's decision `D-2026-12-28-26`, section 6:

- **`SC2-P01`** (wave 0; stays). Starts at once. Place: behind `SC2-P74`.

  ```
  | todo | SC2-P01 | plan | opus | high | - | SV1-P05, SV2-P04 | Plan into System_V2_Implementation the contract step that makes the Server's reference pictures and a profile's facts served: export, diff, the regenerated clients, the list of consumers. The facts are 34, the seven of the plant file among them (sowing, harvest, spacing, years, poisonous parts), with fact_sources, the update of plant_profile by push, the web's PATCH, and the statement announced.facts.plant_file with the cases plant-file-cases and fact-precedence-cases; the recording holds a profile whose facts are curated. The photos of members are served by SC2-B12. Its batch requires SV2-B02, SV2-B03, SV2-B05, SV2-B06 and SV2-B29, and goes into the requires of SC2-B40 when that is open (D-2026-12-27-36). Risk M. Open choices: the recommended option, by the operator's delegation of 2026-12-24, recorded as delegated |
  ```

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `SCGP2-P02` | runbook | stays | - | SCGP2-P01, SCGP1-P01* | - |
| `SCGP2-P03` | runbook | stays | - | SCGP2-P01, SCGP1-P01* | - |
| `SC2-P24` | order | stays | - | - | - |
| `SCGP2-P22` | order | stays | - | - | - |
| `SC2-P36` | ideas | stays | - | SC2-P35* | S-AGAINST |
| `SC2-P39` | ideas | stays | - | - | - |

**New lines:**

- **`SC2-P71`** (wave 0, slice `E-SC1`; up to three batches; risk M). Starts at once. Place: at the end of the queue.

  ```
  | todo | SC2-P71 | plan | opus | high | - | - | Plan into System_V2_Implementation the design step E-SC1 of the ecosystem V2 design, the Gallery's parts for the three frames, in both themes. The whole prompt is the first block under the heading SC2-P71 in section 5 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md: read it first and follow it; section 1 there has the rules. Commit line: plan: System_V2_Implementation - E-SC1 the Gallery's parts for the frames |
  ```
- **`SC2-P72`** (wave 0, slice `E-SC2`; up to three batches; risk H). Starts when the batches of `SC2-P71` are built,
  `SC2-B58` is built and `SC2-B51` is built. Place: behind SC2-P71.

  ```
  | todo | SC2-P72 | plan | fable | xhigh | - | SC2-P71*, SC2-B58, SC2-B51 | Plan into System_V2_Implementation the design step E-SC2 of the ecosystem V2 design, design 2.0.0 with the three shells, the vocabulary and the place of every page of today. Fable 5.2 at xhigh: all three clients pin this version and move every page by it, so a wrong shell or a page without a place costs each of them weeks. The whole prompt is the first block under the heading SC2-P72 in section 5 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md: read it first and follow it; section 1 there has the rules. Commit line: plan: System_V2_Implementation - E-SC2 design 2.0.0 |
  ```
- **`SC2-P73`** (wave 1, slice `E-SC3`; up to three batches; risk M). Starts when the batches of `SC2-P72` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | SC2-P73 | plan | opus | high | - | SC2-P72* | Plan into System_V2_Implementation the design step E-SC3 of the ecosystem V2 design, the page contracts of the daily pages on three clients. The whole prompt is the first block under the heading SC2-P73 in section 5 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md: read it first and follow it; section 1 there has the rules. Commit line: plan: System_V2_Implementation - E-SC3 the daily pages |
  ```
- **`SC2-P74`** (wave 0, slice `E-SC4`; up to two batches; risk H). Starts at once. Place: behind SC2-P72.

  ```
  | todo | SC2-P74 | plan | opus | xhigh | - | - | Plan into System_V2_Implementation slice E-SC4 of the ecosystem V2 design, announced, the data of the garden: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1, 03_DOMAIN.md sections 1 to 4, 6 and 11, 04_SERVER.md sections 3 to 6. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: announce, nothing served: the area's new fields (size_m2, soil_ph_measured_on; sort_order and shelter served), the phone's scope for areas (create by name) and for garden_plan, plan_shape and plan_object (from none to read), the plant's new fields (planned_for, acquired_on, capture_open) and the plan fields the phone learns with the unit placement, the label's reading on a picture (label_reading); shared cases for a plant's place, the six stages, a year on the plan and the season's months. Decisions: EA-12, EA-25, EA-27, EA-41, EA-42. Constraints: additive, no word added to an enum; the phone's placement is announced here and served later (SV2-P72, then SV2-P90); record by a decision file what EA-12 changes of Garden_Planner_V2/SCOPE.md (sync_scope.android, GP-SYNC-06). Done when: every row of 03_DOMAIN.md section 11 that is data of the garden is announced, and a client generated from today's bundle reads every answer. At most two batches. Opus at xhigh: a wrong sync scope costs every client weeks. Risk H. Commit line: plan: System_V2_Implementation - E-SC4 the garden's data, announced |
  ```
- **`SC2-P75`** (wave 1, slice `E-SC5`; up to two batches; risk H). Starts when `SC2-P74` is planned. Place: at the
  end of the queue, in the order of this section.

  ```
  | todo | SC2-P75 | plan | opus | xhigh | - | SC2-P74 | Plan into System_V2_Implementation slice E-SC5 of the ecosystem V2 design, announced, the desk and the server: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1, 03_DOMAIN.md sections 5 to 9 and 11, 04_SERVER.md sections 1, 2, 7, 10, 12 and 13, 11_ANSWERS.md section 3.2. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: announce: enrichment runs and proposals (REST, not synced), the check summary's three counts, the conflict's two sides with who, when and kind of app, counts on the list of gardens, the last exchange per sign-in and garden, the kind of app on an act, the rules of the service, the season for Now; the desktop's end of the administrator's sign-in (the hand-over's two routes, the header of the session's secret) and is-an-administrator in GET /me/server; the operations tagged admin go into the Python client and stay out of the Kotlin client. Decisions: EA-01, EA-03, EA-06, EA-07, EA-10, EA-31, EA-56. Constraints: additive; record by a decision file what EA-01 changes of D-2026-12-25-181; no secret or real address in an example. Done when: each new or grown route of 04_SERVER.md section 13 has its announced statement, or the journal names the line that owns it. At most two batches. Opus at xhigh: the administrator's sign-in is security. Risk H. Commit line: plan: System_V2_Implementation - E-SC5 the desk and the server, announced |
  ```
- **`SC2-P76`** (wave 2, slice `E-SC6`; up to three batches; risk M). Starts when the batches of `SC2-P73` are built
  and the batches of `SC2-P75` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SC2-P76 | plan | opus | high | - | SC2-P73*, SC2-P75* | Plan into System_V2_Implementation the design step E-SC6 of the ecosystem V2 design, the page contracts of To check, Enrichment, Wishes and plantings, the garden menu, the sync panel, the command field, and the phone's capture, plan and tag pages. The whole prompt is the first block under the heading SC2-P76 in section 5 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md: read it first and follow it; section 1 there has the rules. Commit line: plan: System_V2_Implementation - E-SC6 getting it in, getting it right |
  ```
- **`SC2-P77`** (wave 3, slice `E-SC7`; up to three batches; risk H). Starts when the batches of `SC2-P72` are built
  and the batches of `SC2-P75` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SC2-P77 | plan | opus | high | - | SC2-P72*, SC2-P75* | Plan into System_V2_Implementation the design step E-SC7 of the ecosystem V2 design, the page contracts of the Administration in the frame with Rules, and of the desktop's System and Data. The whole prompt is the first block under the heading SC2-P77 in section 5 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md: read it first and follow it; section 1 there has the rules. Commit line: plan: System_V2_Implementation - E-SC7 the Administration, System and Data |
  ```
- **`SC2-P81`** (wave 1, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P71` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P81 | plan | opus | high | - | SV2-P71* | Plan into System_V2_Implementation the served step after the Server's slice E-SV1 of the ecosystem V2 design (the batches of SV2-P71): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: counts on the list of gardens, the last exchange per sign-in and garden: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV1 |
  ```
- **`SC2-P82`** (wave 2, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P72` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P82 | plan | opus | high | - | SV2-P72* | Plan into System_V2_Implementation the served step after the Server's slice E-SV2, first release of the ecosystem V2 design (the batches of SV2-P72): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the area's fields, an area made by the phone, the plan pulled by the phone, the plant's new fields, the plan with a year: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. The phone's placement is not in it: that is SC2-P90. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV2, first release |
  ```
- **`SC2-P83`** (wave 2, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P73` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P83 | plan | opus | high | - | SV2-P73* | Plan into System_V2_Implementation the served step after the Server's slice E-SV3 of the ecosystem V2 design (the batches of SV2-P73): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the season for Now: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV3 |
  ```
- **`SC2-P85`** (wave 3, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P74` are built and the
  batches of `SV2-P75` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SC2-P85 | plan | opus | high | - | SV2-P74*, SV2-P75* | Plan into System_V2_Implementation the served step after the Server's slice E-SV4 and E-SV5 of the ecosystem V2 design (the batches of SV2-P74 and SV2-P75): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: enrichment runs, the sources' state and the proposals: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV4 and E-SV5 |
  ```
- **`SC2-P86`** (wave 3, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P76` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P86 | plan | opus | high | - | SV2-P76* | Plan into System_V2_Implementation the served step after the Server's slice E-SV6 of the ecosystem V2 design (the batches of SV2-P76): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the check summary, the captures filter, the label's reading, the conflict's two sides: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV6 |
  ```
- **`SC2-P87`** (wave 4, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P77` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P87 | plan | opus | high | - | SV2-P77* | Plan into System_V2_Implementation the served step after the Server's slice E-SV7 of the ecosystem V2 design (the batches of SV2-P77): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the two routes of the rules of the service: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. The routes are tagged admin: the Python client carries them, the Kotlin client none (EA-01). One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV7 |
  ```
- **`SC2-P89`** (wave 4, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P79` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P89 | plan | opus | high | - | SV2-P79* | Plan into System_V2_Implementation the served step after the Server's slice E-SV9 of the ecosystem V2 design (the batches of SV2-P79): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the desktop's end of the administrator's sign-in and is-an-administrator in GET /me/server: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. The Python client is generated with the administrative operations, the Kotlin client without (EA-01); no example holds a secret. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV9 |
  ```
- **`SC2-P90`** (wave 5, slice `E-SC8`; one batch; risk M). Starts when the batches of `SV2-P90` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SC2-P90 | plan | opus | high | - | SV2-P90* | Plan into System_V2_Implementation the served step after the Server's slice E-SV2, second release of the ecosystem V2 design (the batches of SV2-P90): superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.1 (E-SC8) and the last paragraph of 04_SERVER.md section 13. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the phone's placement of a plant on the plan: the export, the diff, the announced marks taken off, real answers recorded, the three clients regenerated, the list of consumers. One batch; it requires by id the Server's batches whose routes it exports. When a later export already holds these routes nothing is imported twice, and the line ends with a journal file. Risk M. Commit line: plan: System_V2_Implementation - E-SC8 served after E-SV2, second release |
  ```
- **`SC2-P84`** (wave 5, slice `E-SV14`; one batch; risk H). Starts when `PY2-B04` is built. Place: at the end of the
  queue, in the order of this section.

  ```
  | todo | SC2-P84 | plan | opus | xhigh | - | PY2-B04 | Plan into System_V2_Implementation the contract step that slice E-SV14 of the ecosystem V2 design needs, announced: the garden's trash, where a member puts a deleted record back as an ordinary change that syncs. Superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 05_OPERATIONS.md section 5 (stage R3), 09_ROADMAP.md section 2.2; decision EA-33. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Read first the PyApp's batch PY2-B04 (a trash of 30 days) and its decision: what a delete leaves behind for a put-back across devices was not read by the design. Scope: what a put-back is in the sync contract, with shared cases; nothing is merged from a backup. If today's contract carries a put-back already, the line ends with a journal file that says so. The served step and the pages of the web and the desktop have no slice in the roadmap: name them as findings for SharedContracts, the Dashboard and the PyApp in your report. One batch. Risk H; opus at xhigh: sync. Commit line: plan: System_V2_Implementation - E-SV14 the trash, announced |
  ```

**Lines read again** (rule 4):

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `SCGP2-P01` | runbook | read again | `SC2-P72*` | SCGP1-P01, SC2-P72* | S-PLACE |
| `SC2-P41` | ideas | read again | `SC2-P72*` | SC2-P40, SC2-P72*, SY1-O01 | S-WORDS |
| `SC2-P63` | admin | read again | `SV2-P70` | SV2-P62, SV2-P63, SV2-P64, SV2-P70 | S-ADMIN |
| `SC2-P64` | admin | read again | `SV2-P70` | SV2-P65, SV2-P66, SV2-P67, SC2-P63, SV2-P70 | S-ADMIN |

### Server

`SV2-P70` stands first. `E-SV2` is two lines, as chapter 04 section 4 has two releases: `SV2-P72` and, in wave 5,
`SV2-P90`. `E-SV15` (mail) is not planned.

**Lines that stay:**

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `SV2-P02` | runbook | stays | - | SV1-P05, SY1-O01 | - |
| `SVGP2-P01` | runbook | stays | - | - | - |
| `SV2-P22` | order | stays | - | - | - |
| `SVGP2-P20` | order | stays | - | - | - |
| `SV2-P32` | ideas | stays | - | SV2-P31, SV2-P03*, SC2-P32 | - |
| `SV2-P36` | ideas | stays | - | SV2-P31*, SV2-P20* | S-AGAINST |
| `SV2-P37` | ideas | stays | - | SV2-P31*, SC2-P35* | S-AGAINST |
| `SV2-P38` | ideas | stays | - | SV2-P33*, SC2-P35* | - |
| `SV2-P39` | ideas | stays | - | SV2-P37*, SC2-P36* | S-WRITER, S-AGAINST |

**New lines:**

- **`SV2-P70`** (wave 0, the door; up to two batches; risk H). Starts at once. Place: directly before SV2-B08, the
  first open line of the queue.

  ```
  | todo | SV2-P70 | plan | opus | xhigh | - | - | Amend System_V2_Implementation: read again the two held batches SV2-B13 (the door of the Administration) and SV2-B14 (the machine's verbs make-admin, end-admin, recover-admin, status) for an administrator who is a person with a gardening account. Superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 11_ANSWERS.md sections 3.1, 3.2, 3.4 and 3.6; decisions EA-01, EA-02, EA-56, EA-57 and D-2026-12-30-159 to -161. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md; rule 3 for the two lines. Scope: the right is a row in server_admin that names an account; make-admin names an account that exists and still makes the first one on a new installation; the web's door and its cookie stay whole; the guard is written so that a second carrier can join it (the desktop's end is SV2-P79, not planned here); of D-2026-12-25-186, section 3 is no longer the common case, the sentence of section 4 about accounts.py and server_admin goes, section 8 stays: record it by a decision file that names that file. Say in the journal what SV2-B21 has to know: an administrator is a person in its list. Constraints: SV2-B07 to SV2-B12 stand; nothing built is planned again. Done when: both lines are todo again or replaced, no open line of this queue waits for a held one, each row of the two batches cites its decision. Risk H; opus at xhigh: the administrator's door is security. Commit line: plan: System_V2_Implementation - the door read again |
  ```
- **`SV2-P71`** (wave 1, slice `E-SV1`; up to two batches; risk M). Starts when the batches of `SC2-P75` are built and
  `SV2-B12` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P71 | plan | opus | high | - | SC2-P75*, SV2-B12 | Plan into System_V2_Implementation slice E-SV1 of the ecosystem V2 design, gardens at a glance: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 7, 03_DOMAIN.md sections 7 and 8. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: counts on the list of gardens (EA-07: counts, no pooled list); the last exchange per sign-in and garden on my sign-ins (EA-31: my own devices by name, of other members only name, kind of app and time). The kind of app on an act is not planned here: SV2-P35 plans it with the stamp it belongs to. Constraints: each batch requires the announced batch of SC2-P75 that it serves; a new route or list joins the isolation matrix; SV2-P67 builds on the store of the last exchange. Done when: both parts are batches with their export rows, or the journal names the batch that built a part already. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-SV1 gardens at a glance |
  ```
- **`SV2-P72`** (wave 2, slice `E-SV2`; up to three batches; risk H). Starts when the batches of `SC2-P74` are built
  and `SVGP2-B01` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P72 | plan | opus | xhigh | - | SC2-P74*, SVGP2-B01 | Plan into System_V2_Implementation slice E-SV2 of the ecosystem V2 design, areas and placement, the first of two releases: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md sections 3 to 6 (section 4: step 1), 03_DOMAIN.md sections 1 to 4 and 11. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the area's fields served and an area made by the phone by its name; the pull gives Android the plan, its shapes and the garden's own objects (scope read); the plant's new fields planned_for, acquired_on and capture_open; the plan with a year as a filter over the lives of plants. Not here: the phone's placement, which is SV2-P90. Decisions: EA-12, EA-25, EA-27, EA-41, EA-42. Constraints: migrations are additive; every new field, route and pull type joins the isolation matrix; a client that knows none of it works as before; each batch requires the announced batch of SC2-P74 it serves; record by a decision file what EA-12 changes of Garden_Planner_V2/SCOPE.md. Done when: each record of the table in 03_DOMAIN.md section 11 that this release serves has a batch and its export row. Opus at xhigh: sync and schema. Risk H. Commit line: plan: System_V2_Implementation - E-SV2 areas and placement, first release |
  ```
- **`SV2-P73`** (wave 2, slice `E-SV3`; one batch; risk M). Starts when the batches of `SC2-P75` are built and
  `SV2-B29` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P73 | plan | opus | high | - | SC2-P75*, SV2-B29 | Plan into System_V2_Implementation slice E-SV3 of the ecosystem V2 design, the season for Now: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 12. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the route of the season for Now and its cases, for the web; phone and desktop compute Now themselves from the shared cases. Constraints: it requires the announced batch of SC2-P75 and gives no advice. Done when: one batch with its export row. One batch. Risk M. Commit line: plan: System_V2_Implementation - E-SV3 the season for Now |
  ```
- **`SV2-P74`** (wave 3, slice `E-SV4`; up to three batches; risk H). Starts when the batches of `SC2-P75` are built,
  `SV2-B05` is built, `SV2-B09` is built and `SV2-B29` is built. Place: at the end of the queue, in the order of this
  section.

  ```
  | todo | SV2-P74 | plan | opus | high | - | SC2-P75*, SV2-B05, SV2-B09, SV2-B29 | Plan into System_V2_Implementation slice E-SV4 of the ecosystem V2 design, enrichment on the Server, providers and runs: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 1, 03_DOMAIN.md section 5, 07_SECURITY.md section 4. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the first set of plant sources with recorded real answers, their limits, a run with pause, resume and stop, the state of the sources. Decisions: EA-06, EA-54, EA-47. Constraints: the first sources need no key and their terms allow keeping a fact with its source: name them from the audit's research (superproject docs/audits/2026-12-24_AUDIT_master-audit/areas/raw/07_research.md) in a decision file marked for the operator's veto, and gate nothing on it; a source is asked with a species' name and never with anything of a garden or a member, and one test a provider shows the request; no key is needed, read or logged; jobs run on the scheduler of SV2-B09; record what EA-06 widens of D-2026-12-25-153 and D-2026-12-25-89. The taking rule and the proposals are SV2-P75. Done when: runs and the sources' state are batches with their export rows. Risk H. Commit line: plan: System_V2_Implementation - E-SV4 providers and runs |
  ```
- **`SV2-P75`** (wave 3, slice `E-SV5`; up to two batches; risk H). Starts when the batches of `SV2-P74` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P75 | plan | opus | high | - | SV2-P74* | Plan into System_V2_Implementation slice E-SV5 of the ecosystem V2 design, enrichment on the Server, proposals: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 1, 03_DOMAIN.md section 5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the taking rule (an empty fact that sources agree on is taken, everything else is kept as a proposal), the store of proposals and its route, closing a proposal by a confirmed fact, undoing what a run took, the monthly look. Decisions: EA-06, EA-48 (any editor of a garden that uses the species settles; the value holds in every garden that shares it). Constraints: a person's correction wins over every source; a taken fact keeps its source; no safety fact comes from a keyword; a viewer settles nothing. Done when: each part is in a batch with its export row. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-SV5 proposals |
  ```
- **`SV2-P76`** (wave 3, slice `E-SV6`; up to two batches; risk M). Starts when the batches of `SC2-P75` are built and
  `SV2-B06` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P76 | plan | opus | high | - | SC2-P75*, SV2-B06 | Plan into System_V2_Implementation slice E-SV6 of the ecosystem V2 design, To check, one list of three kinds: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 2, 03_DOMAIN.md section 6. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the summary's three counts, the captures filter (plants marked capture_open), the label's reading on the picture, the conflict's two sides with who, when and kind of app. Decisions: EA-10, EA-18, EA-27. Constraints: no entity of its own; the review's address stays (R-A4 names it, EA-18 changes the name only); an unconfirmed reading is kept beside its photo and is never a fact; each list joins the isolation matrix. Done when: each part is in a batch with its export row. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-SV6 To check |
  ```
- **`SV2-P77`** (wave 4, slice `E-SV7`; up to two batches; risk H). Starts when the batches of `SC2-P75` are built,
  `SV2-B09` is built, `SV2-B13` is built and `SV2-B21` is built. Place: at the end of the queue, in the order of this
  section.

  ```
  | todo | SV2-P77 | plan | opus | high | - | SC2-P75*, SV2-B09, SV2-B13, SV2-B21 | Plan into System_V2_Implementation slice E-SV7 of the ecosystem V2 design, the rules of the service: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 10, 03_DOMAIN.md section 9, 11_ANSWERS.md section 3.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the registry of rules, the two routes GET /admin/rules and PUT /admin/rules/{key} behind the administrator's guard, the cache, the log line of a change, what a client may know of a rule. Not built: the machine's verbs rules show and rules set. Decisions: EA-03, EA-01. Constraints: the enrichment's switch becomes a rule; both routes join the refusal matrix; record by a decision file what EA-03 reverses of R-A42 and widens of D-2026-12-25-153 section 2. Done when: registry and routes are batches with their export row. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-SV7 the rules of the service |
  ```
- **`SV2-P78`** (wave 4, slice `E-SV8`; up to three batches; risk H). Starts when `SV2-B14` is built and `SV2-B20` is
  built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P78 | plan | opus | high | - | SV2-B14, SV2-B20 | Plan into System_V2_Implementation slice E-SV8 of the ecosystem V2 design, the machine, to read: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 05_OPERATIONS.md sections 1 to 3 and 11, 11_ANSWERS.md section 3.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the protocol of admin.py with JSON and version, the verbs status, services, logs and jobs, the key's line, the machine's log. Not built: the verbs marked (door) in 05_OPERATIONS.md section 3 (people, gardens list, rules show, rules set) and the door inside the API's container. Decisions: EA-04, EA-37 (the local kind on every host, SSH proven against a Linux host). Constraints: the channel adds no network door; nothing runs elevated; no secret is printed or logged; a verb never touches the operator's data. Done when: each verb is in a batch and the protocol's version is fixed in one place. Risk H. Commit line: plan: System_V2_Implementation - E-SV8 the machine, to read |
  ```
- **`SV2-P79`** (wave 4, slice `E-SV9`; up to two batches; risk H). Starts when the batches of `SC2-P75` are built,
  `SV2-B13` is built, `SV2-B14` is built and `SV2-B21` is built. Place: at the end of the queue, in the order of this
  section.

  ```
  | todo | SV2-P79 | plan | opus | xhigh | - | SC2-P75*, SV2-B13, SV2-B14, SV2-B21 | Plan into System_V2_Implementation slice E-SV9 of the ecosystem V2 design, the administrator's session for the desktop: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 11_ANSWERS.md sections 3.2 and 3.5, 07_SECURITY.md sections 1, 3 and 7. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the sign-in in the system's browser with its hand-over to the desktop's loopback address (a code good once and for a minute, exchanged with the desktop's secret for the session's secret), the session row marked as a desktop's with the computer's name, the guard's second carrier (a header of its own), the refusal matrix with the lines of that carrier, is-an-administrator in GET /me/server. Decisions: EA-01, EA-56, D-2026-12-30-160. Constraints: the Server accepts a loopback address and no other; the garden's token is refused on every administrative route; the web's door and its cookie stay whole; no secret in a log or an example; record by a decision file what changes of D-2026-12-25-186 sections 2 and 4. Done when: the hand-over and the guard are batches with their export rows. At most two batches. Opus at xhigh: security. Risk H. Commit line: plan: System_V2_Implementation - E-SV9 the administrator's session for the desktop |
  ```
- **`SV2-P80`** (wave 4, slice `E-SV10`; up to three batches; risk H). Starts when the batches of `SV2-P78` are built
  and `SV2-B26` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P80 | plan | opus | xhigh | - | SV2-P78*, SV2-B26 | Plan into System_V2_Implementation slice E-SV10 of the ecosystem V2 design, the machine: backup by hand and restore R1: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 05_OPERATIONS.md sections 4, 5 and 11. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: a backup by hand; restore stage R1 as a job (a safety backup under its own name, stop api and worker, load both databases, put the photos back, realm-step, the smoke) with restore preview in numbers per garden; the photos that are missing. Decisions: EA-33, EA-50 (restore run only with the number of the preview of the same backup and the server's address typed), EA-52, EA-49. Constraints: the preview names gardens and counts, never a plant or a photo; nothing is merged into a living garden; every step is tried on the test's own install: never the operator's data, a real volume or an image. Done when: backup, preview, restore and the missing photos are batches. Opus at xhigh: the user's data. Risk H. Commit line: plan: System_V2_Implementation - E-SV10 backup by hand and restore R1 |
  ```
- **`SV2-P81`** (wave 4, slice `E-SV11`; up to two batches; risk H). Starts when the batches of `SV2-P78` are built
  and the batches of `SV2-P74` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P81 | plan | opus | high | - | SV2-P78*, SV2-P74* | Plan into System_V2_Implementation slice E-SV11 of the ecosystem V2 design, the machine: configuration, keys of plant sources, the database's tools: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 05_OPERATIONS.md sections 6 and 8. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: config show, config set for known keys with a history, config apply; keys of plant sources entered at the desktop and kept in the machine's .env; db status, check and tidy. Decisions: EA-34, EA-35, EA-36. Constraints: the install's own secrets are not offered; a key is never printed, logged or returned; tidy removes nothing while the switch of R-A28 is off; photos without a plant are a number. Done when: each verb is in a batch. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-SV11 configuration, keys and the database's tools |
  ```
- **`SV2-P82`** (wave 5, slice `E-SV12`; up to three batches; risk H). Starts when the batches of `SV2-P80` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P82 | plan | opus | xhigh | - | SV2-P80* | Plan into System_V2_Implementation slice E-SV12 of the ecosystem V2 design, the machine: update: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 05_OPERATIONS.md section 7, 11_ANSWERS.md section 4. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: update setup and the daily look (update check on the host's own scheduler, its result in the status file), look now, apply in five steps, back. Decisions: EA-05, EA-55, EA-37. Settle first where the web app's build comes from at an update: take a way that needs no publishing and no money and record it; if every way needs one of them the row is gated and the question goes to .tmp/orchestrator/question.md. Constraints: the host's entry exists only after an administrator switched it on, made as the install's user, without elevation; the look never fetches or builds; one request a day for the list of tags and nothing of the server in it; an update comes from the checkout's own remote only; a migration is never undone by running it backwards. Done when: look, apply and back are batches. Opus at xhigh: a failed update loses a household's server. Risk H. Commit line: plan: System_V2_Implementation - E-SV12 update |
  ```
- **`SV2-P83`** (wave 5, slice `E-SV13`; up to two batches; risk H). Starts when the batches of `SV2-P80` are built,
  the batches of `SC2-P36` are built and the batches of `SV2-P39` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | SV2-P83 | plan | opus | high | - | SV2-P80*, SC2-P36*, SV2-P39* | Plan into System_V2_Implementation slice E-SV13 of the ecosystem V2 design, restore R2, one garden into a copy: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 05_OPERATIONS.md section 5 (stage R2). Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the backup is loaded into a scratch database, one garden is written as a garden archive and read in as a new garden of a member who is named. Decisions: EA-33, EA-44. Constraints: the writer and the reader are those of SC2-P36 and SV2-P39; the real database is never touched; no data of one garden appears in another. Done when: the stage is planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-SV13 restore into a copy |
  ```
- **`SV2-P84`** (wave 5, slice `E-SV14`; up to two batches; risk H). Starts when the batches of `SC2-P84` are built
  and `PY2-B04` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P84 | plan | opus | high | - | SC2-P84*, PY2-B04 | Plan into System_V2_Implementation slice E-SV14 of the ecosystem V2 design, the garden's trash: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 05_OPERATIONS.md section 5 (stage R3). Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: a member puts a deleted record back as an ordinary change that syncs, across devices. Read first the PyApp's batch PY2-B04 with its decision, and the batches of SC2-P84. Decision: EA-33. Constraints: nothing is written from a backup into a living garden; a put-back joins the isolation matrix. The pages of the web and the desktop have no slice in the roadmap: name what they need as findings for the Dashboard and the PyApp. Done when: the Server's part is planned in batches with its export row. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-SV14 the garden's trash |
  ```
- **`SV2-P86`** (wave 5, slice `E-SV16`; one batch; risk H). Starts when the batches of `SV2-P82` are built and
  `SV2-B26` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P86 | plan | opus | high | - | SV2-P82*, SV2-B26 | Plan into System_V2_Implementation slice E-SV16 of the ecosystem V2 design, Install tonight: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 11_ANSWERS.md section 4. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: an update ordered by the administrator for one night: the order in the machine's own state (which version, who, when), started after that night's backup has ended well, back by itself on a red check, dropped with its reason (the backup failed, the version is no longer the newest, another job runs), withdrawn until it starts, what the morning shows. Decisions: EA-58, EA-05. Settle the hour, and try a backup that runs long. Constraints: the order is good for one night and never repeats; nothing is installed without an order. Done when: one batch holds it. One batch. Risk H. Commit line: plan: System_V2_Implementation - E-SV16 Install tonight |
  ```
- **`SV2-P90`** (wave 5, slice `E-SV2`; one batch; risk H). Starts when the batches of `SV2-P72` are built and the
  batches of `SC2-P82` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SV2-P90 | plan | opus | xhigh | - | SV2-P72*, SC2-P82* | Plan into System_V2_Implementation slice E-SV2 of the ecosystem V2 design, areas and placement, the second release: the phone's placement: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.2, 04_SERVER.md section 4 (step 2), 03_DOMAIN.md sections 2 and 11. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the Server serves the plan fields of a plant to Android and takes the merge unit placement from it. The phone never writes a shape, an object or the plan record. Decision: EA-12, step 2, which reverses the sentence that Android's pushes leave the placement unchanged (Garden_Planner_V2/SCOPE.md here): record it by a decision file that names the sentence. Constraints: a plan changed at the desk meanwhile cannot conflict with a placement; a plant placed on two devices merges as placement apart from record. Done when: one batch with its export row. One batch. Opus at xhigh: sync. Risk H. Commit line: plan: System_V2_Implementation - E-SV2 the phone's placement |
  ```

**Lines read again** (rule 4):

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `SV2-P35` | ideas | read again | `SC2-P75*` | SV2-P21*, SC2-P34, SC2-P75* | S-NONAME, S-AGAINST, S-STAMP |
| `SV2-P67` | admin | read again | `SV2-P71*` | SV2-P64, SV2-P70, SV2-P71* | S-GLANCE |
| `SV2-P64` | admin | read again | `SV2-P70` | SV2-P63, SV2-P22*, SV2-P70 | S-ACTS |
| `SV2-P65` | admin | read again | `SV2-P70` | SV2-P62, SC2-P62, SV1-P05*, SV2-P70 | S-ADMIN |
| `SV2-P66` | admin | read again | `SV2-P70` | SV2-P64, SV2-P39*, SV2-P21*, SV2-P70 | S-ADMIN |

### Dashboard

Every new line waits for the frame, and the frame for `v1-final`.

**Lines that stay:**

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `WD2-P03` | runbook | stays | - | WD1-P04, SY1-O01, WD2-P71* | - |
| `WGP2-P02` | runbook | stays | - | WGP2-P01*, SCGP2-P02 | - |
| `WGP2-P03` | runbook | stays | - | WGP2-P01* | - |
| `WGP2-P04` | runbook | stays | - | WGP2-P01*, SCGP2-P03, SVGP2-P01* | - |
| `WGP2-P06` | runbook | stays | - | WGP2-P04, SVGP2-P01* | - |
| `WD2-P23` | order | stays | - | - | - |
| `WGP2-P21` | order | stays | - | - | - |
| `WGP2-P22` | order | stays | - | - | - |
| `WGP2-P23` | order | stays | - | - | - |
| `WD2-P37` | ideas | stays | - | WD2-P03*, WD2-P01* | - |
| `WD2-P38` | ideas | stays | - | WD2-P36, SC2-P41*, SY1-O01 | - |

**New lines:**

- **`WD2-P71`** (wave 1, slice `E-WD1`; up to three batches; risk H). Starts when the batches of `SC2-P72` are built
  and `v1-final` is set (`SY1-O01`). Place: at the end of the queue, in the order of this section.

  ```
  | todo | WD2-P71 | plan | opus | xhigh | - | SC2-P72*, SY1-O01 | Plan into System_V2_Implementation slice E-WD1 of the ecosystem V2 design, the web's frame: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 02_EXPERIENCE.md sections 1.1 and 3.1, 06_CLIENTS.md sections 1 and 5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the frame and nothing new in it: the garden in the address (a short stable id, old addresses redirect), the sidebar with six destinations and the group Data, the garden button (what WD2-B04 built moves into it), the top bar with Add and the command field, the page bar, the sync line; every page of today moved at once to its place; Settings split; Search retired; the pin of design 2.0.0 with every version since the last pin (the re-pins WDM1-P06 and WDM1-P07 are not planned). Decisions: EA-17, EA-21, EA-23, EA-30, EA-39, EA-45, EA-47, EA-51. Constraints: what 06_CLIENTS.md section 5 says a frame leaves behind; an entry whose page does not exist is absent; if three batches do not hold it, split by region, never by page; record what EA-21 reverses of D-2026-12-25-160. WD2-P33 and WD2-P64 are read again after this slice (rule 4). Done when: every page contract of today has its batch. Opus at xhigh: every page moves at once. Risk H. Commit line: plan: System_V2_Implementation - E-WD1 the frame |
  ```
- **`WD2-P72`** (wave 2, slice `E-WD2`; up to three batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P73` are built and the batches of `SC2-P83` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P72 | plan | opus | high | - | WD2-P71*, SC2-P73*, SC2-P83* | Plan into System_V2_Implementation slice E-WD2 of the ecosystem V2 design, Today and Tasks: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 02_EXPERIENCE.md sections 1.1 and 3.1, 04_SERVER.md section 12. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Today with Now and the count to check; Tasks as List and Month with add, change, delete and one act for several. Read again the held batch WD2-B01 (rule 3). Decision: EA-21 (the task list leaves Calendar). Constraints: Now comes from the served route of SC2-P83; each batch requires the page-contract batch of SC2-P73 it builds; the care plan, the watering round and the frost warning are WD2-P31, WD2-P32 and WD2-P04, read again after this slice (rule 4). Done when: both pages are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD2 Today and Tasks |
  ```
- **`WD2-P73`** (wave 2, slice `E-WD3`; up to three batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P73` are built and the batches of `SC2-P82` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P73 | plan | opus | high | - | WD2-P71*, SC2-P73*, SC2-P82* | Plan into System_V2_Implementation slice E-WD3 of the ecosystem V2 design, Garden: Areas, Plan, Plan and plants: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 03_DOMAIN.md sections 1 and 2, 04_SERVER.md section 3, 02_EXPERIENCE.md section 3.1. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Areas with size, soil, free space and No place yet; the Plan in the frame; Plan and plants. Read again the held batch WD2-B02 (rule 3): its part for areas is planned here, and the journal names for WD2-P74 what is left of its part for the plant. Decisions: EA-17, EA-40 (the rotation line states what stood there), EA-42. Constraints: the fields are those served by SC2-P82; layers and years are WD2-P81; the planner's own slices (the WGP2 lines) are not planned here, and WGP2-P01 is read again after this slice (rule 4). Done when: the three views are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD3 Garden |
  ```
- **`WD2-P74`** (wave 2, slice `E-WD4`; up to three batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P73` are built and the batches of `SC2-P01` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P74 | plan | opus | high | - | WD2-P71*, SC2-P73*, SC2-P01* | Plan into System_V2_Implementation slice E-WD4 of the ecosystem V2 design, Plants and the plant page: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 02_EXPERIENCE.md sections 1.1 and 3.1, 10_TRACE.md section 4. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Plants as Pictures and List with a selection; the plant page with its eight parts; Add › Plant in three steps. Read again the held batch WD2-B03 (rule 3), and what the journal of WD2-P73 left of WD2-B02 for the plant. Constraints: one picture rule in all clients; pictures and facts come from the contract step of SC2-P01; WD2-P01 (pictures, facts, Your photos) and the tags of WD2-P21 are read again after this slice (rule 4). Done when: lists, page and the add flow are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD4 Plants and the plant page |
  ```
- **`WD2-P75`** (wave 2, slice `E-WD5`; up to two batches; risk M). Starts when the batches of `WD2-P71` are built and
  the batches of `SC2-P73` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | WD2-P75 | plan | opus | high | - | WD2-P71*, SC2-P73* | Plan into System_V2_Implementation slice E-WD5 of the ecosystem V2 design, Harvest and Year: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 02_EXPERIENCE.md section 3.1. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the page Harvest, and the page Year. Constraints: the harvest's log of WD2-P21 and the year of WD2-P35 are read again after this slice (rule 4); Year is planned here only where its route is served by then (a batch of SC2-P39 after SV2-P36), else its place is left and WD2-P35 builds it. Done when: Harvest is planned, and the journal says where Year stands. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD5 Harvest and Year |
  ```
- **`WD2-P76`** (wave 3, slice `E-WD6`; up to three batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P76` are built and the batches of `SC2-P82` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P76 | plan | opus | high | - | WD2-P71*, SC2-P76*, SC2-P82* | Plan into System_V2_Implementation slice E-WD6 of the ecosystem V2 design, Wishes and plantings: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 03_DOMAIN.md section 4, 04_SERVER.md section 6. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Wishes with the checks of a place and the shopping list; the Pipeline with its six stages; the Seed box as a view. Decision: EA-25. Constraints: a wish is a plant with the status planned and no new entity; the stages are computed by the shared cases, never stored; WD2-P36 (problems, seeds, names) is read again after this slice (rule 4). Done when: the three views are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD6 Wishes and plantings |
  ```
- **`WD2-P77`** (wave 3, slice `E-WD7`; up to three batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P76` are built, the batches of `SC2-P85` are built and the batches of `SC2-P86` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | WD2-P77 | plan | opus | high | - | WD2-P71*, SC2-P76*, SC2-P85*, SC2-P86* | Plan into System_V2_Implementation slice E-WD7 of the ecosystem V2 design, To check: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 03_DOMAIN.md section 6, 04_SERVER.md sections 1 and 2. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: To check with its three kinds: Values (proposals), Captures, Edited twice settled per value. Decisions: EA-10, EA-18, EA-27, EA-48. Constraints: served by the batches of SC2-P85 and SC2-P86; a viewer settles nothing; a settled value holds in every garden that shares the species, and the page says so. Done when: the three kinds are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD7 To check |
  ```
- **`WD2-P78`** (wave 3, slice `E-WD8`; up to two batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P76` are built and the batches of `SC2-P85` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P78 | plan | opus | high | - | WD2-P71*, SC2-P76*, SC2-P85* | Plan into System_V2_Implementation slice E-WD8 of the ecosystem V2 design, Enrichment: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 04_SERVER.md section 1. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: runs, their progress, the sources' state, what was taken and what a run's undo gives back. Decision: EA-06. Constraints: served by the batches of SC2-P85; the page starts nothing that the Server's rule switched off. Done when: the page is planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD8 Enrichment |
  ```
- **`WD2-P79`** (wave 4, slice `E-WD9`; up to two batches; risk H). Starts when the batches of `SC2-P77` are built,
  the batches of `SC2-P87` are built and the batches of `WD2-P61` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P79 | plan | opus | high | - | SC2-P77*, SC2-P87*, WD2-P61* | Plan into System_V2_Implementation slice E-WD9 of the ecosystem V2 design, the Administration in the frame: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 04_SERVER.md section 10, 05_OPERATIONS.md section 9, 11_ANSWERS.md section 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the Administration's pages as tabs in the frame; the page Rules; the state of plant sources, backups and the database, to read. Decisions: EA-01, EA-02, EA-03, EA-32, EA-57. Constraints: it builds on the batches of WD2-P61; the web never asks for a version and never starts anything on the machine: it shows what the machine reported; numbers and names only; the matrix of accounts and gardens is to read; WD2-P62 and WD2-P63 are read again after this slice (rule 4). Done when: tabs, Rules and the states are planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-WD9 the Administration in the frame |
  ```
- **`WD2-P80`** (wave 3, slice `E-WD10`; up to two batches; risk M). Starts when the batches of `WD2-P71` are built,
  the batches of `SC2-P76` are built and the batches of `SC2-P81` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | WD2-P80 | plan | opus | high | - | WD2-P71*, SC2-P76*, SC2-P81* | Plan into System_V2_Implementation slice E-WD10 of the ecosystem V2 design, the garden menu's pages and the sync panel: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 03_DOMAIN.md sections 7 and 8, 04_SERVER.md section 7. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Garden settings with people and invitations, the counts in the garden menu, my devices, the garden's last acts, the sync panel. Decisions: EA-07, EA-28, EA-29, EA-31. Constraints: invitations as recorded, by link, as viewer or editor; no short code; of other members only name, kind of app and time; served by the batches of SC2-P81; WD2-P22 and WD2-P34 are read again after this slice (rule 4). Done when: menu, settings and panel are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD10 the garden menu and the sync panel |
  ```
- **`WD2-P81`** (wave 5, slice `E-WD11`; up to two batches; risk M). Starts when the batches of `WD2-P73` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | WD2-P81 | plan | opus | high | - | WD2-P73* | Plan into System_V2_Implementation slice E-WD11 of the ecosystem V2 design, layers and years on the plan: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.3, 03_DOMAIN.md section 3, 04_SERVER.md section 5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the layer switches and the year chips of the plan's bar. Decision: EA-41 (a year is a filter over the lives of plants). Constraints: the planner's layers of WGP2-P01 are the same function: read its batches first and plan no part twice; the year of WGP2-P05 is read again after this slice (rule 4). Done when: both are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-WD11 layers and years |
  ```

**Lines read again** (rule 4):

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `WD2-P01` | runbook | read again | `WD2-P74*` | WD1-P04, SC2-P01*, WD2-P74* | S-PAGE |
| `WD2-P04` | runbook | read again | `WD2-P72*` | WD1-P04, SV2-P03*, WD2-P72* | S-PAGE |
| `WGP2-P01` | runbook | read again | `WD2-P73*` | WGP1-P04*, SCGP2-P01*, WD2-P73* | S-LAYERS |
| `WGP2-P05` | runbook | read again | `WD2-P81*` | WGP2-P02*, SCGP2-P03*, SC2-P02*, WD2-P81* | S-YEAR |
| `WD2-P21` | order | read again | `WD2-P74*`, `WD2-P75*` | WD1-P04, SC2-P22*, SC2-P21, WD2-P74*, WD2-P75* | S-PAGE |
| `WD2-P22` | order | read again | `WD2-P80*` | WD2-P20, SC2-P23*, SC2-P21, WD2-P80* | S-PAGE |
| `WD2-P31` | ideas | read again | `WD2-P72*` | WD1-P04, SC2-P37*, WD2-P72* | S-PAGE |
| `WD2-P32` | ideas | read again | `WD2-P72*` | WD2-P31*, WD2-P04*, WD2-P01*, SC2-P39*, WD2-P72* | S-PAGE |
| `WD2-P33` | ideas | read again | `WD2-P71*` | WD1-P04, SC2-P38*, WD2-P71* | S-FRAME |
| `WD2-P34` | ideas | read again | `WD2-P80*` | WD1-P04, SC2-P39*, WD2-P80* | S-PAGE |
| `WD2-P35` | ideas | read again | `WD2-P75*` | WD1-P04, SC2-P39*, WD2-P75* | S-PAGE |
| `WD2-P36` | ideas | read again | `WD2-P76*` | WD1-P04, SC2-P39*, WD2-P76* | S-PAGE |
| `WD2-P61` | admin | read again | `WD2-P71*` | WD1-P04, SC2-P61*, SC2-P63*, WD2-P71* | S-ADMINPAGE |
| `WD2-P62` | admin | read again | `WD2-P79*` | WD2-P61*, SC2-P63*, WD2-P79* | S-ADMINPAGE |
| `WD2-P63` | admin | read again | `WD2-P79*` | WD2-P62*, SC2-P64*, WD2-P79* | S-ADMINPAGE |
| `WD2-P64` | admin | read again | `WD2-P71*` | WD2-P62*, SC2-P64*, WD2-P71* | S-ADMINPAGE |

### PyApp

Every new line waits for the frame, and the frame for `v1-final`. `PY2-P85` (the administrator in the desktop) opens
the group System: `PY2-P80` requires its first batch by id.

**Lines that stay:**

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `PY2-P03` | runbook | stays | - | PY1-P12, SY1-O01, PY2-P71* | - |
| `PYGP2-P02` | runbook | stays | - | PYGP2-P01*, SCGP2-P02 | - |
| `PYGP2-P03` | runbook | stays | - | PYGP2-P01* | - |
| `PYGP2-P04` | runbook | stays | - | PYGP2-P01*, SCGP2-P03, SVGP2-P01* | - |
| `PYGP2-P06` | runbook | stays | - | PYGP2-P04, SVGP2-P01* | - |
| `PYGP2-P20` | order | stays | - | - | - |
| `PYGP2-P21` | order | stays | - | - | - |
| `PYGP2-P22` | order | stays | - | - | - |
| `PY2-P37` | ideas | stays | - | PY2-P35, SC2-P41*, SY1-O01 | - |

**New lines:**

- **`PY2-P71`** (wave 1, slice `E-PY1`; up to three batches; risk H). Starts when the batches of `SC2-P72` are built
  and `v1-final` is set (`SY1-O01`). Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P71 | plan | opus | xhigh | - | SC2-P72*, SY1-O01 | Plan into System_V2_Implementation slice E-PY1 of the ecosystem V2 design, the desktop's frame: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 02_EXPERIENCE.md sections 1.2 and 3.2, 06_CLIENTS.md sections 2.1 and 5, 04_SERVER.md section 11. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the frame and nothing new in it: pages with addresses, Back and Forward with their list, the breadcrumb, the command field, the sidebar's groups in the web's order, the status bar as the one home of the sync state, the menu bar hidden and shown by Alt with today's keys, pages built at first visit; every page of today moved at once to its place; the pin of design 2.0.0 with every version since the last pin (PYDM1-P06 and PYDM1-P07 are not planned). Read again the held batch PY2-B03 (rule 3). Decisions: EA-16, EA-17, EA-22, EA-23, EA-45, EA-47, EA-51. Constraints: what 06_CLIENTS.md section 5 says a frame leaves behind; the group System is absent until PY2-P85; split by region, never by page; PY2-P61 is read again after this slice (rule 4). Done when: every page contract of today has its batch. Opus at xhigh: every page moves at once. Risk H. Commit line: plan: System_V2_Implementation - E-PY1 the frame |
  ```
- **`PY2-P72`** (wave 1, slice `E-PY2`; up to two batches; risk H). Starts when the batches of `PY2-P71` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P72 | plan | opus | high | - | PY2-P71* | Plan into System_V2_Implementation slice E-PY2 of the ecosystem V2 design, sync by itself, and the sync panel: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 06_CLIENTS.md section 2.2, 04_SERVER.md section 11. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the desktop syncs by itself, silently, with Sync now kept; the sync panel. Decision: EA-08. Constraints: with --offline no request leaves; a sync never interrupts an edit and never mixes two gardens; the status bar stays the one home of the sync state. Done when: both are planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY2 sync by itself |
  ```
- **`PY2-P73`** (wave 2, slice `E-PY3`; up to two batches; risk H). Starts when the batches of `PY2-P71` are built,
  `PY2-B07` is built and `PY2-B08` is built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P73 | plan | opus | high | - | PY2-P71*, PY2-B07, PY2-B08 | Plan into System_V2_Implementation slice E-PY3 of the ecosystem V2 design, another garden in place: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 06_CLIENTS.md section 2.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the handover between two processes that looks like a switch in place; the garden menu with counts; Garden settings. Read again the held batch PY2-B09 (rule 3). Decisions: EA-07, EA-09, EA-28, EA-29. Constraints: one process, one library; no data of one garden in another; measure how long the handover takes and say it in the journal; record what EA-09 changes of D-2026-12-28-20 section 5.3; PY2-P22 is read again after this slice (rule 4). Done when: handover, menu and settings are planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY3 another garden in place |
  ```
- **`PY2-P74`** (wave 2, slice `E-PY4`; up to three batches; risk M). Starts when the batches of `PY2-P71` are built
  and the batches of `SC2-P73` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P74 | plan | opus | high | - | PY2-P71*, SC2-P73* | Plan into System_V2_Implementation slice E-PY4 of the ecosystem V2 design, Today, Tasks, Harvest and Year: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 02_EXPERIENCE.md sections 1.2 and 3.2. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the four pages on the desktop. Constraints: Now is computed locally from the shared cases; each batch requires the page-contract batch of SC2-P73 it builds; PY2-P20 (harvest, tags), PY2-P31 (series), PY2-P32 (the round, the hand-over sheet) and PY2-P34 (the year, who did it) are read again after this slice (rule 4). Done when: the four pages are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-PY4 Today, Tasks, Harvest and Year |
  ```
- **`PY2-P75`** (wave 2, slice `E-PY5`; up to three batches; risk M). Starts when the batches of `PY2-P71` are built,
  the batches of `SC2-P73` are built and the batches of `SC2-P82` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | PY2-P75 | plan | opus | high | - | PY2-P71*, SC2-P73*, SC2-P82* | Plan into System_V2_Implementation slice E-PY5 of the ecosystem V2 design, Garden: Areas, Plan and plants: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 03_DOMAIN.md sections 1 and 2, 06_CLIENTS.md section 2.1. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Areas; Plan and plants with the plant as a property grid; one value edited in place, creating stays a dialog. Read again the held batch PY2-B06 (rule 3). Decisions: EA-17, EA-40, EA-42, EA-46. Constraints: the area's fields are those served by SC2-P82; layers and years are PY2-P84; the planner's slice GP2-B (PYGP2-P01) is read again after this slice (rule 4). Done when: the views are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-PY5 Garden |
  ```
- **`PY2-P76`** (wave 2, slice `E-PY6`; up to three batches; risk M). Starts when the batches of `PY2-P71` are built
  and the batches of `SC2-P73` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P76 | plan | opus | high | - | PY2-P71*, SC2-P73* | Plan into System_V2_Implementation slice E-PY6 of the ecosystem V2 design, Plants and the plant page: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 02_EXPERIENCE.md sections 1.2 and 3.2. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Plants as Pictures and List, the table with what will change before it is written, the plant page. Read again the held batches PY2-B02 and PY2-B05 (rule 3). Constraints: one picture rule in all clients; a work on a selection shows what will change first; PY2-P01 is read again after this slice (rule 4). Done when: lists, table and page are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-PY6 Plants and the plant page |
  ```
- **`PY2-P77`** (wave 3, slice `E-PY7`; up to two batches; risk M). Starts when the batches of `PY2-P71` are built,
  the batches of `SC2-P76` are built and the batches of `SC2-P82` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | PY2-P77 | plan | opus | high | - | PY2-P71*, SC2-P76*, SC2-P82* | Plan into System_V2_Implementation slice E-PY7 of the ecosystem V2 design, Wishes and plantings: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 03_DOMAIN.md section 4. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the Pipeline; the Seed box as a view. Decision: EA-25. Constraints: the stages are computed by the shared cases, never stored; PY2-P35 is read again after this slice (rule 4). Done when: both are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-PY7 Wishes and plantings |
  ```
- **`PY2-P78`** (wave 3, slice `E-PY8`; up to three batches; risk H). Starts when the batches of `PY2-P71` are built,
  the batches of `SC2-P76` are built, the batches of `SC2-P85` are built and the batches of `SC2-P86` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P78 | plan | opus | high | - | PY2-P71*, SC2-P76*, SC2-P85*, SC2-P86* | Plan into System_V2_Implementation slice E-PY8 of the ecosystem V2 design, To check, and enrichment through the Server: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 06_CLIENTS.md section 2.5, 04_SERVER.md sections 1 and 2. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: To check with the merge page (Values, Captures, Edited twice); Enrichment through the Server for a library that is bound to one. Decisions: EA-06, EA-10, EA-18, EA-27, EA-48. Constraints: a library without a Server keeps the desktop as its worker; served by the batches of SC2-P85 and SC2-P86; providers with a key move to the Server, and PY2-P02 is read again after this slice against that (rule 4). Done when: both are planned in batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY8 To check and Enrichment |
  ```
- **`PY2-P79`** (wave 5, slice `E-PY9`; up to three batches; risk M). Starts when the batches of `SC2-P77` are built
  and the batches of `PY2-P76` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P79 | plan | opus | high | - | SC2-P77*, PY2-P76* | Plan into System_V2_Implementation slice E-PY9 of the ecosystem V2 design, Queries and recipes; Import and export: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 06_CLIENTS.md section 2.5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: saved queries and recipes; the page Import and export. Decisions: EA-43 (in the library, not synced), EA-44. Constraints: a query reads and never writes; PY2-P36 (the garden export, the table) is read again after this slice (rule 4). Done when: both pages are planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-PY9 Queries, recipes, import and export |
  ```
- **`PY2-P80`** (wave 4, slice `E-PY10`; up to three batches; risk H). Starts when `PY2-P85` is planned, the batches
  of `SC2-P77` are built and the batches of `SV2-P78` are built. Place: at the end of the queue, in the order of this
  section.

  ```
  | todo | PY2-P80 | plan | opus | high | - | PY2-P85, SC2-P77*, SV2-P78* | Plan into System_V2_Implementation slice E-PY10 of the ecosystem V2 design, the channel to the machine; Health; Server: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 05_OPERATIONS.md sections 1 to 3, 06_CLIENTS.md section 2.4, 11_ANSWERS.md section 3.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the channel (admin.py as a local process, or over SSH with the person's own key; the app keeps no key), and the pages Health and Server with the live log. Decisions: EA-01, EA-04, EA-37. Constraints: the pages stand in the group System that the first batch of PY2-P85 shows: require that batch by id; without the channel a page says Set up this server's machine; when the Server does not answer, the machine's pages open on the key alone, after one line that says so; nothing runs elevated; nothing of a key or a config file is shown beyond what a page names. Done when: channel and pages are planned in batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY10 the channel, Health, Server |
  ```
- **`PY2-P81`** (wave 4, slice `E-PY11`; up to two batches; risk H). Starts when the batches of `PY2-P80` are built
  and the batches of `SV2-P80` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P81 | plan | opus | high | - | PY2-P80*, SV2-P80* | Plan into System_V2_Implementation slice E-PY11 of the ecosystem V2 design, Backups and Restore: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 05_OPERATIONS.md sections 4 and 5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: a backup by hand; restore R1 in its three steps with the preview in numbers; the photos that are missing. Decisions: EA-33, EA-50, EA-52. Constraints: restore run only with the preview's number and the server's address typed; the page says what is lost before the last step; every step is tried against the test's own install, never the operator's. Done when: both pages are planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY11 Backups and Restore |
  ```
- **`PY2-P82`** (wave 4, slice `E-PY12`; up to two batches; risk H). Starts when the batches of `PY2-P80` are built
  and the batches of `SV2-P81` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P82 | plan | opus | high | - | PY2-P80*, SV2-P81* | Plan into System_V2_Implementation slice E-PY12 of the ecosystem V2 design, Configuration, Plant sources and keys, Database: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 05_OPERATIONS.md sections 6 and 8, 11_ANSWERS.md section 3.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Configuration (Server, by the channel; This app), Plant sources and keys, Database and storage. Decisions: EA-34, EA-35, EA-36. Constraints: a key is typed and never shown again; the sentence stored encrypted is not written; Configuration › Service rules is PY2-P85's. Done when: the pages are planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY12 Configuration, keys, Database |
  ```
- **`PY2-P83`** (wave 5, slice `E-PY13`; up to three batches; risk H). Starts when the batches of `PY2-P80` are built
  and the batches of `SV2-P82` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P83 | plan | opus | high | - | PY2-P80*, SV2-P82* | Plan into System_V2_Implementation slice E-PY13 of the ecosystem V2 design, Updates: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 05_OPERATIONS.md section 7, 11_ANSWERS.md section 4. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the build that runs, the switch of the daily look, Look now, apply in five steps with back, and Install tonight. Decisions: EA-05, EA-55, EA-58. Constraints: the switch says what is sent; nothing is installed by itself; the last batch, Install tonight, requires the batches of SV2-P86 by id. Done when: the page is planned in batches. Risk H. Commit line: plan: System_V2_Implementation - E-PY13 Updates |
  ```
- **`PY2-P84`** (wave 5, slice `E-PY14`; up to two batches; risk M). Starts when the batches of `PY2-P75` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | PY2-P84 | plan | opus | high | - | PY2-P75* | Plan into System_V2_Implementation slice E-PY14 of the ecosystem V2 design, layers and years on the plan: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 03_DOMAIN.md section 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the layer switches and the year chips of the plan's bar. Decision: EA-41. Constraints: the year of PYGP2-P05 is the same function and is read again after this slice (rule 4); what PYGP2-P01 built of the layers is not planned twice. Done when: both are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-PY14 layers and years |
  ```
- **`PY2-P85`** (wave 4, slice `E-PY15`; up to two batches; risk H). Starts when the batches of `PY2-P71` are built,
  the batches of `SC2-P77` are built and the batches of `SC2-P89` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | PY2-P85 | plan | opus | xhigh | - | PY2-P71*, SC2-P77*, SC2-P89* | Plan into System_V2_Implementation slice E-PY15 of the ecosystem V2 design, the administrator in the desktop: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.4, 11_ANSWERS.md sections 3.2 and 3.3, 07_SECURITY.md section 7. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: first the sign-in that opens System (the system's browser, the loopback hand-over, the session's secret in memory only), when the group shows (GET /me/server, remembered) and what it does when the Server does not answer; then Users and gardens by the Administration's routes; then Configuration › Service rules. Decisions: EA-01, EA-02, EA-03, EA-32, EA-56, EA-57. Constraints: the secret is never in the key store, a file, the library or a log; Leave Administration and closing the app end the session; the batch of Users and gardens requires SV2-B22 and, for its acts, the served batches of SV2-P64; the batch of Service rules requires the batch of SC2-P87; the first batch requires neither. Done when: the three parts are batches. Opus at xhigh: security. Risk H. Commit line: plan: System_V2_Implementation - E-PY15 the administrator in the desktop |
  ```

**Lines read again** (rule 4):

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `PY2-P01` | runbook | read again | `PY2-P76*` | PY1-P12, SC2-P01*, PY2-P76* | S-PAGE |
| `PY2-P02` | runbook | read again | `PY2-P78*` | PY1-P12, PY2-B01, PY2-P76*, PY2-P78* | S-KEYS |
| `PYGP2-P01` | runbook | read again | `PY2-P75*` | PYGP1-P02*, SCGP2-P01*, PY2-P75* | S-PAGE |
| `PYGP2-P05` | runbook | read again | `PY2-P84*` | PYGP2-P02*, SCGP2-P03*, SC2-P02*, PY2-P84* | S-YEAR |
| `PY2-P20` | order | read again | `PY2-P74*` | PY1-P12, SC2-P22*, SC2-P21, PY2-P74* | S-PAGE |
| `PY2-P22` | order | read again | `PY2-P73*` | PY2-P21, PY2-B07, PY2-B08, PY2-P73*, SC2-P23*, SC2-P21 | S-PAGE |
| `PY2-P31` | ideas | read again | `PY2-P74*` | PY1-P12, SC2-P37*, PY2-P74* | S-PAGE |
| `PY2-P32` | ideas | read again | `PY2-P74*` | PY2-P31*, SC2-P39*, PY2-P74* | S-PAGE |
| `PY2-P34` | ideas | read again | `PY2-P74*` | PY1-P12, SC2-P39*, PY2-P74* | S-PAGE |
| `PY2-P35` | ideas | read again | `PY2-P77*` | PY2-P31*, SC2-P39*, PY2-P77* | S-PAGE |
| `PY2-P36` | ideas | read again | `PY2-P79*` | PY1-P12, SC2-P36*, PY2-P21, PY2-B07, PY2-B08, PY2-P73*, PY2-P79* | S-AGAINST, S-PAGE |
| `PY2-P61` | admin | read again | `PY2-P71*` | PY1-P12, SC2-P62*, PY2-P71* | S-ADMINPAGE |

### AndroidApp

Every new line waits for the bar, and the bar for `v1-final`. `AN2-P73` replaces `AN2-P04`, which is never queued.

**Lines that stay:**

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `AN2-P05` | runbook | stays | - | AN1-P05, SY1-O01, AN2-P71* | - |
| `AN2-P36` | ideas | stays | - | AN2-P35, SC2-P41*, SY1-O01 | - |

**New lines:**

- **`AN2-P71`** (wave 1, slice `E-AN1`; up to three batches; risk H). Starts when the batches of `SC2-P72` are built
  and `v1-final` is set (`SY1-O01`). Place: at the end of the queue, in the order of this section.

  ```
  | todo | AN2-P71 | plan | opus | xhigh | - | SC2-P72*, SY1-O01 | Plan into System_V2_Implementation slice E-AN1 of the ecosystem V2 design, the phone's bar and Today: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 02_EXPERIENCE.md sections 1.3 and 3.3, 06_CLIENTS.md sections 3 and 5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the bar and nothing new in it: five entries Today · Garden · capture · Plants · More; the centre entry opens the capture sheet over today's flows and owns no page; the garden in every header with Your gardens; Garden as the list of areas; All tasks one step in; More in its new order; every page of today moved at once to its place; the pin of design 2.0.0 with every version since the last pin (ADM1-P06 and ADM1-P07 are not planned). Read again the held batches AN2-B07 and AN2-B09 (rule 3). Decisions: EA-13, EA-14, EA-17, EA-19, EA-24, EA-45, EA-51. Constraints: what 06_CLIENTS.md section 5 says a frame leaves behind; the word spoken on the capture sheet goes; AN2-P06, AN2-P25, AN2-P33, AN2-P35 and AN2-P61 are read again after this slice (rule 4). Done when: every page contract of today has its batch. Opus at xhigh: every page moves at once. Risk H. Commit line: plan: System_V2_Implementation - E-AN1 the bar and Today |
  ```
- **`AN2-P72`** (wave 2, slice `E-AN2`; up to two batches; risk M). Starts when the batches of `AN2-P71` are built and
  the batches of `SC2-P73` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | AN2-P72 | plan | opus | high | - | AN2-P71*, SC2-P73* | Plan into System_V2_Implementation slice E-AN2 of the ecosystem V2 design, Plants as pictures, and the plant page: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 02_EXPERIENCE.md sections 1.3 and 3.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Plants as pictures; the plant page with its eight parts and the photos. Constraints: one picture rule in all clients, never a label photo by itself; each batch requires the page-contract batch of SC2-P73 it builds; AN2-P01, AN2-P02 and AN2-P32 are read again after this slice (rule 4). Done when: both are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-AN2 Plants and the plant page |
  ```
- **`AN2-P73`** (wave 2, slice `E-AN3`; up to three batches; risk H). Starts when the batches of `AN2-P71` are built,
  the batches of `SC2-P76` are built and the batches of `SC2-P82` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | AN2-P73 | plan | opus | high | - | AN2-P71*, SC2-P76*, SC2-P82* | Plan into System_V2_Implementation slice E-AN3 of the ecosystem V2 design, the plan to read: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 04_SERVER.md section 4 (step 1), 06_CLIENTS.md section 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the tables, the pull of the plan, its shapes and the garden's own objects, the canvas with the shared geometry cases, the peek of a plant on the plan. It replaces AN2-P04, which is never queued. Decision: EA-12, step 1. Constraints: the phone writes nothing of the plan, and placing stays by the list of areas; one pull from the start, with a plan of up to 2,000 plants; without reception the plan last pulled is drawn; record by a decision file what EA-12 changes of this package's SCOPE.md (the phone never edits the garden plan). Done when: tables, pull, canvas and peek are planned in batches. Risk H. Commit line: plan: System_V2_Implementation - E-AN3 the plan to read |
  ```
- **`AN2-P74`** (wave 3, slice `E-AN4`; up to three batches; risk M). Starts when the batches of `AN2-P71` are built,
  the batches of `SC2-P76` are built, the batches of `SC2-P82` are built and the batches of `SC2-P86` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | AN2-P74 | plan | opus | high | - | AN2-P71*, SC2-P76*, SC2-P82*, SC2-P86* | Plan into System_V2_Implementation slice E-AN4 of the ecosystem V2 design, capture as drawn: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 06_CLIENTS.md section 3, 03_DOMAIN.md section 6. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the label, check what was read, the place from the list of areas, saved, by name, To finish. Decisions: EA-14, EA-26 (a label is read on the phone only), EA-27. Constraints: the reading of a label (AN2-P23: measured first, the parser, the genus list) belongs to this flow: plan it here as far as the flow needs it, and AN2-P23 is read again after this slice for what is left (rule 4); a capture is a plant marked capture_open; no photo leaves the house. Done when: the flow is planned in batches. Risk M. Commit line: plan: System_V2_Implementation - E-AN4 capture as drawn |
  ```
- **`AN2-P75`** (wave 5, slice `E-AN5`; up to two batches; risk H). Starts when the batches of `AN2-P73` are built and
  the batches of `SC2-P90` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | AN2-P75 | plan | opus | high | - | AN2-P73*, SC2-P90* | Plan into System_V2_Implementation slice E-AN5 of the ecosystem V2 design, place and move a plant on the plan: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 04_SERVER.md section 4 (step 2), 06_CLIENTS.md section 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: a pin on the plan, written as the unit placement by the shared place rule. Decision: EA-12, step 2. Constraints: the phone has no code that writes a shape; without reception a placement waits in the queue; record by a decision file what EA-12 reverses of this package's SCOPE.md. Done when: placing and moving are planned in batches. At most two batches. Risk H. Commit line: plan: System_V2_Implementation - E-AN5 placing on the plan |
  ```
- **`AN2-P76`** (wave 5, slice `E-AN6`; up to two batches; risk M). Starts when the batches of `AN2-P73` are built.
  Place: at the end of the queue, in the order of this section.

  ```
  | todo | AN2-P76 | plan | opus | high | - | AN2-P73* | Plan into System_V2_Implementation slice E-AN6 of the ecosystem V2 design, layers and years on the phone's plan: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 03_DOMAIN.md section 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the layers and the years of the plan on the phone. Decisions: EA-14, EA-41. Constraints: a year is a filter over the lives of plants; nothing is written. Done when: both are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-AN6 layers and years |
  ```
- **`AN2-P77`** (wave 2, slice `E-AN7`; up to two batches; risk M). Starts when the batches of `AN2-P71` are built and
  the batches of `SC2-P73` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | AN2-P77 | plan | opus | high | - | AN2-P71*, SC2-P73* | Plan into System_V2_Implementation slice E-AN7 of the ecosystem V2 design, Tasks and harvest: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 02_EXPERIENCE.md sections 1.3 and 3.3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: all tasks, one act for several, a task done, the harvest keypad. Decision: EA-19. Constraints: each batch requires the page-contract batch of SC2-P73 it builds; AN2-P03 (a task of one's own, one tap for a bed) and AN2-P21 (the harvest with its amount, a new name without a connection) are read again after this slice (rule 4). Done when: the pages are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-AN7 Tasks and harvest |
  ```
- **`AN2-P78`** (wave 3, slice `E-AN8`; up to two batches; risk M). Starts when the batches of `AN2-P71` are built,
  the batches of `SC2-P76` are built and the batches of `SC2-P81` are built. Place: at the end of the queue, in the
  order of this section.

  ```
  | todo | AN2-P78 | plan | opus | high | - | AN2-P71*, SC2-P76*, SC2-P81* | Plan into System_V2_Implementation slice E-AN8 of the ecosystem V2 design, Gardens and sync with devices; the tag pages: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 03_DOMAIN.md section 7, 04_SERVER.md section 7. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: Gardens and sync with the devices; scan a tag, an unknown tag, link a tag. Decisions: EA-07, EA-15, EA-28, EA-29, EA-31. Constraints: of other members only name, kind of app and time; served by the batches of SC2-P81; AN2-P22 (tags and codes) and AN2-P34 are read again after this slice (rule 4), and what a tag carries is checked there. Done when: the pages are planned in batches. At most two batches. Risk M. Commit line: plan: System_V2_Implementation - E-AN8 Gardens, sync and tags |
  ```
- **`AN2-P79`** (wave 2, slice `E-AN9`; one batch; risk L). Starts when the batches of `AN2-P71` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | AN2-P79 | plan | opus | high | - | AN2-P71* | Plan into System_V2_Implementation slice E-AN9 of the ecosystem V2 design, the size garden, and light by day: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md section 2.5, 02_EXPERIENCE.md sections 4 and 5. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: the size step garden as a setting; light by day as a choice of Appearance, by the clock. Decision: EA-15. Constraints: usable at 360 dp and font scale 2.0 in both sizes; the tokens are those of design 2.0.0. Done when: one batch holds both. One batch. Risk L. Commit line: plan: System_V2_Implementation - E-AN9 the size garden and light by day |
  ```

**Lines read again** (rule 4):

| Line | From | Verdict | Read against | Requires in its queue | Sentences |
|---|---|---|---|---|---|
| `AN2-P01` | runbook | read again | `AN2-P72*` | AN1-P05, SC2-P01*, AN2-P72* | S-PAGE |
| `AN2-P02` | runbook | read again | `AN2-P72*` | AN2-P01*, AN2-P72* | S-PAGE |
| `AN2-P03` | runbook | read again | `AN2-P77*` | AN1-P05, SC2-P03*, AN2-P77* | S-PAGE |
| `AN2-P06` | runbook | read again | `AN2-P71*` | AN1-P05, SV2-P03*, AN2-P71* | S-FRAME |
| `AN2-P21` | order | read again | `AN2-P77*` | AN2-P20, SC2-P22*, AN2-P77* | S-PAGE |
| `AN2-P22` | order | read again | `AN2-P78*` | AN2-P20*, SC2-P22*, AN2-P78* | S-PAGE |
| `AN2-P23` | order | read again | `AN2-P74*` | AN2-P20*, AN2-P74* | S-PAGE |
| `AN2-P25` | order | read again | `AN2-P71*` | AN2-P24, AN2-B05, AN2-B06, SC2-P23*, SC2-P21, AN2-P71* | S-FRAME |
| `AN2-P32` | ideas | read again | `AN2-P72*` | AN1-P05, SC2-P37*, AN2-P72* | S-PAGE |
| `AN2-P33` | ideas | read again | `AN2-P71*` | AN2-P32*, AN2-P06*, SC2-P39*, AN2-P71* | S-FRAME |
| `AN2-P34` | ideas | read again | `AN2-P78*` | AN2-P32*, SC2-P38*, SC2-P39*, AN2-P78* | S-PAGE |
| `AN2-P35` | ideas | read again | `AN2-P71*` | AN2-P32*, SC2-P39*, AN2-P20*, AN2-P23*, AN2-P71* | S-AGAINST, S-FRAME |
| `AN2-P61` | admin | read again | `AN2-P71*` | AN1-P05, SC2-P62*, AN2-P71* | S-ADMINPAGE |

### Workspace

One checkpoint after each wave (`E-WS2`); each line plans one batch `SY2-B<nn>`. `E-WS1` is this runbook, the decision
files and the package's `SCOPE.md`.

**New lines:**

- **`SY2-P71`** (wave 1, slice `E-WS2`; one batch; risk L). Starts when the batches of `WD2-P71` are built, the
  batches of `PY2-P71` are built, the batches of `PY2-P72` are built and the batches of `AN2-P71` are built. Place: at
  the end of the queue, in the order of this section.

  ```
  | todo | SY2-P71 | plan | opus | high | - | WD2-P71*, PY2-P71*, PY2-P72*, AN2-P71* | Plan into System_V2_Implementation the checkpoint after wave 1 of the ecosystem V2 design: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md sections 2.6 (E-WS2) and 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: one batch SY2-B<nn> that observes across the clients: the three frames side by side: every page of today reachable in each client's new frame, the same words on all three (02_EXPERIENCE.md section 2), and a client in the old frame beside one in the new on one Server. Constraints: it observes and records; a failed observation becomes a finding for the suite that owns it, never a repair here; the row names the skill it runs under and the batch head its locks; nothing of the operator's data is touched. Done when: the batch and its queue line exist. Risk L. Commit line: plan: System_V2_Implementation - E-WS2 the checkpoint after wave 1 |
  ```
- **`SY2-P72`** (wave 2, slice `E-WS2`; one batch; risk L). Starts when the batches of `WD2-P72` are built, the
  batches of `WD2-P73` are built, the batches of `WD2-P74` are built, the batches of `WD2-P75` are built, the batches
  of `PY2-P73` are built, the batches of `PY2-P74` are built, the batches of `PY2-P75` are built, the batches of
  `PY2-P76` are built, the batches of `AN2-P72` are built, the batches of `AN2-P73` are built, the batches of
  `AN2-P77` are built and the batches of `AN2-P79` are built. Place: at the end of the queue, in the order of this
  section.

  ```
  | todo | SY2-P72 | plan | opus | high | - | WD2-P72*, WD2-P73*, WD2-P74*, WD2-P75*, PY2-P73*, PY2-P74*, PY2-P75*, PY2-P76*, AN2-P72*, AN2-P73*, AN2-P77*, AN2-P79* | Plan into System_V2_Implementation the checkpoint after wave 2 of the ecosystem V2 design: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md sections 2.6 (E-WS2) and 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: one batch SY2-B<nn> that observes across the clients: a plant placed by the list of areas on the phone stands in the same area on the web and the desktop; Today, Tasks, Harvest and the plant page say the same on three clients; one plan drawn by three renderers. Constraints: it observes and records; a failed observation becomes a finding for the suite that owns it, never a repair here; the row names the skill it runs under and the batch head its locks; nothing of the operator's data is touched. Done when: the batch and its queue line exist. Risk L. Commit line: plan: System_V2_Implementation - E-WS2 the checkpoint after wave 2 |
  ```
- **`SY2-P73`** (wave 3, slice `E-WS2`; one batch; risk L). Starts when the batches of `WD2-P76` are built, the
  batches of `WD2-P77` are built, the batches of `WD2-P78` are built, the batches of `WD2-P80` are built, the batches
  of `PY2-P77` are built, the batches of `PY2-P78` are built, the batches of `AN2-P74` are built and the batches of
  `AN2-P78` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SY2-P73 | plan | opus | high | - | WD2-P76*, WD2-P77*, WD2-P78*, WD2-P80*, PY2-P77*, PY2-P78*, AN2-P74*, AN2-P78* | Plan into System_V2_Implementation the checkpoint after wave 3 of the ecosystem V2 design: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md sections 2.6 (E-WS2) and 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: one batch SY2-B<nn> that observes across the clients: a plant captured on the phone and finished at the desk; a run and its proposals, settled on the web and seen on the desktop; a wish on its way through the pipeline. Constraints: it observes and records; a failed observation becomes a finding for the suite that owns it, never a repair here; the row names the skill it runs under and the batch head its locks; nothing of the operator's data is touched. Done when: the batch and its queue line exist. Risk L. Commit line: plan: System_V2_Implementation - E-WS2 the checkpoint after wave 3 |
  ```
- **`SY2-P74`** (wave 4, slice `E-WS2`; one batch; risk L). Starts when the batches of `WD2-P79` are built, the
  batches of `PY2-P80` are built, the batches of `PY2-P81` are built, the batches of `PY2-P82` are built and the
  batches of `PY2-P85` are built. Place: at the end of the queue, in the order of this section.

  ```
  | todo | SY2-P74 | plan | opus | high | - | WD2-P79*, PY2-P80*, PY2-P81*, PY2-P82*, PY2-P85* | Plan into System_V2_Implementation the checkpoint after wave 4 of the ecosystem V2 design: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md sections 2.6 (E-WS2) and 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: one batch SY2-B<nn> that observes across the clients: the desktop's group System for an administrator who signed in; the rules on the web and the desktop; the garden's token refused where the Administration begins, as the clients see it. Constraints: it observes and records; a failed observation becomes a finding for the suite that owns it, never a repair here; the row names the skill it runs under and the batch head its locks; nothing of the operator's data is touched. Done when: the batch and its queue line exist. Risk L. Commit line: plan: System_V2_Implementation - E-WS2 the checkpoint after wave 4 |
  ```
- **`SY2-P75`** (wave 5, slice `E-WS2`; one batch; risk L). Starts when the batches of `AN2-P75` are built, the
  batches of `AN2-P76` are built, the batches of `WD2-P81` are built, the batches of `PY2-P84` are built, the batches
  of `PY2-P79` are built, the batches of `PY2-P83` are built, the batches of `SV2-P83` are built, the batches of
  `SV2-P84` are built and the batches of `SV2-P86` are built. Place: at the end of the queue, in the order of this
  section.

  ```
  | todo | SY2-P75 | plan | opus | high | - | AN2-P75*, AN2-P76*, WD2-P81*, PY2-P84*, PY2-P79*, PY2-P83*, SV2-P83*, SV2-P84*, SV2-P86* | Plan into System_V2_Implementation the checkpoint after wave 5 of the ecosystem V2 design: superproject PlantLibrary_Workspace/docs/plans/2026-12-30_PROPOSAL_ecosystem-v2-architecture, 09_ROADMAP.md sections 2.6 (E-WS2) and 3. Rules: section 1 of superproject docs/plans/2026-12-30_PROMPTS_master-runbook.md. Scope: one batch SY2-B<nn> that observes across the clients: a restore, the daily look and Install tonight on the test's own install, never the operator's; a plant placed on the phone's plan and seen at the desk; layers and years on three clients. Constraints: it observes and records; a failed observation becomes a finding for the suite that owns it, never a repair here; the row names the skill it runs under and the batch head its locks; nothing of the operator's data is touched. Done when: the batch and its queue line exist. Risk L. Commit line: plan: System_V2_Implementation - E-WS2 the checkpoint after wave 5 |
  ```

## 7. First steps, startable at once

1. **Pushed on 2026-12-30,** on the operator's word: `main` of the Workspace, the Server, the PyApp and the Dashboard,
   then the superproject's `master`. The AndroidApp's two commits stay with its open step `AN2-B10`: one of them is
   that step's own work, which goes out after its gate. The driver starts no step in a lane whose branch has commits
   that are not on its remote and are not its own; whoever leads the work pushes such a commit (section 8).
2. **`SV2-P70`** stands first in the Server's queue since 2026-12-30: the driver takes it at its next start. Behind it
   the Server's nineteen open lines run as they stand; six of them wait for what it sets back.
3. **SharedContracts,** as soon as its open step `SC2-B56` has closed: `SC2-P71`, `SC2-P72`, `SC2-P74` and `SC2-P01`
   at the end of its queue, by whoever supervises (`runbook_lines.py emit` prints them). They were not placed on
   2026-12-30, because the suite had an open step whose tree was not committed. Left alone, `SUP-10` places them.
4. **`SUP-10`** stands in the superproject's queue: when `SV2-P70` is done and no lane has a step, it puts every other
   line of section 6 into its queue.
5. Beside these, today's lines go on as they stand: the V1 release chain, the design migration's last lines, the
   Server's queue, the planner. The five `ADM1` lines of section 2.5 are free again.

## 8. What waits for the operator

Nothing here stops a line that does not depend on it. Each row says what it unlocks.

**Since the operator's word of 2026-12-30 the program runs unattended**
(`PlantLibrary_Workspace/implementation/System_V1_Implementation/decisions/2026-12/D-2026-12-30-162.md`). The session
that leads the work answers a session's question with the recommended option, does the operator's lines in the
operator's name once what they read is green (the sign-offs, the tag `v1-final`, the acknowledgements), and pushes,
merges and commits. The operator's alone stay: the listen with Narrator, a mail account, the budget, and what point 4
of that decision names: the user's data, a volume or an image, money, publishing, the keystore, anything elevated, a
line set to `skip`.

| Act | Unlocks |
|---|---|
| Sign the acceptance package of V1 and run the block that sets and pushes `v1-final` (`SY1-O01`, when `SY1-B05` has run). **Done in your name** by the session that leads the work, as soon as that step has run (`D-2026-12-30-162`) | the three frames `WD2-P71`, `PY2-P71`, `AN2-P71`, and behind them every client line of waves 1 to 5 and the five checkpoints; the lines `SV2-P02`, `PY2-P03`, `WD2-P03`, `AN2-P05` and the German texts (`SC2-P41` and its three client lines). No line of SharedContracts' and the Server's slices waits for it |
| Veto, if you disagree: the three points taken inside your answers (`D-2026-12-30-159` to `-161`, section 3; `Q-C2-859`) | nothing; silence means they stand. `SV2-P70` and `SV2-P64` read them |
| Veto, if you disagree: the first plant sources of the Server, once the plan act of `SV2-P74` has named them in its decision file | nothing; they stand unless you say otherwise |
| Say where the web app's build comes from at an update, only if the plan act of `SV2-P82` finds no way without publishing or money and asks (`Q-C2-860`) | the row of `SV2-P82` that is gated on it, and with it the last batches of `PY2-P83` and `SV2-P86` |
| Name a mail account (`EA-20`) | the weekly e-mail, slice `E-SV15`, which is not planned until then |
| Acknowledge `SV2-O01` once `SC2-P01` stands in SharedContracts' queue, and `SC2-O03` once `SC2-P72` has rewritten it (`drive.py ack`) | nothing; the two only leave your list |
| Listen once with Narrator (`PY1-O01`) | `PY1-B32.2`, and the second run of release readiness `SY1-B05.2` |
| Your sign-off of `AN-V2-ADD-02` (`AN2-O51`). **Given in your name** after a look at what its decision file names (`D-2026-12-30-162`) | `AN2-B04.2` |
| The budget: section 4 has the steps and the price of each wave | how far the program goes |

Carried from section 8 of the runbook of 2026-12-24 and section 7 of the handover of 2026-12-30, as they stand there;
not checked again for this runbook:

| Act | Unlocks |
|---|---|
| Veto, if you disagree: the decisions marked ◆ in section 3 of the runbook of 2026-12-24 and in the three design folders of `docs/plans/2026-12-25_PROPOSAL_features/` | nothing; silence means they stand |
| Sign off the Dashboard's gate report (`WDM1-B36`) and the AndroidApp's (`ADM1-B23.2`) | release readiness `SY1-B05` |
| GitHub, Dashboard and AndroidApp repositories: the variables and the token their CI needs to read SharedContracts | green remote CI |
| Remove the scratch volumes and images that the restore drill of `SV1-B06` left (the Server's `STATE.md`), and the two empty volumes that the handover of 2026-12-30 names: a volume, so yours | disk space only |
| Put the deny entries into your own `~/.claude/settings.json` (`SK-20` of the audit) | safety of hand-started sessions |
| Name a second place for the evidence store if you want a copy | nothing |
| The open questions `Q-C2-845` to `Q-C2-850` (`docs/plans/2026-12-22_REGISTER_open-questions.md`) | nothing: their defaults apply |

The driver pushes only what is its own. A commit of another session is pushed by whoever leads the work, the suites
first, the superproject last.

## 9. Ledger

| Step | What | Status |
|---|---|---|
| `SUP-1` | adopt the audit; driver safety and cheap speed-ups | done 2026-12-24 (the runbook of 2026-12-24, section 9) |
| `KIT-1` | Repo Hygiene Kit 0.4.0 | done 2026-12-24 (the same) |
| `SUP-2` | skills from one place | done 2026-12-24 (the same) |
| `SUP-3` | one gate per step | done 2026-12-24 (the same) |
| `SUP-4` | the driver without a supervisor | done 2026-12-24 (the same) |
| `SUP-5` | reviewer agent, evidence store | done 2026-12-24 (the same) |
| `SUP-6` | what no gate sees | done 2026-12-24 (the same) |
| `SUP-7` | the move script and its rehearsal | done 2026-12-24 (the same) |
| `SUP-8` | the flip | done 2026-12-31 (this commit): 1,347 files moved in seven repositories, Kit 0.4.0 in each, the two registers of FO-07 closed; `D-2026-12-31-17` to `-33` |
| `SUP-10` | every line of the program into its queue | done 2026-12-31 (this commit): 156 lines placed, seven stood in a queue already; four `requires` changed first (section 2.2, `D-2026-12-31-04`) |
| The decisions | `EA-01` to `EA-58` and three points for review, section 3 | recorded 2026-12-30: Workspace `a254d7f`, 61 decision files; the package's `SCOPE.md` amended |
| The driver | a held line that a plan act sets back counts among the lines that act wrote (rule 8) | done 2026-12-30, superproject `de19f8f`; in force at the driver's next start |
| The operator's word of 2026-12-30 | the program runs unattended; the operator's acts in their name (`D-2026-12-30-162`, section 8) | recorded 2026-12-30: Workspace `5cec3a3` |
| The push | what the planning session and the session before it had committed | done 2026-12-30: Workspace, Server, PyApp, Dashboard, then the superproject; the AndroidApp's goes out with its open step `AN2-B10` |
| First wave, Server | `SV2-P70` | in the queue since 2026-12-30 (Server `45f062f`) |
| First wave, SharedContracts | `SC2-P71`, `SC2-P72`, `SC2-P74`, `SC2-P01` | not placed on 2026-12-30: the suite had an open step (`SC2-B56`); placed by whoever supervises at its next border, else by `SUP-10` |
| Every other line of section 6 | | placed by `SUP-10`; from then on a line's status in its queue is the truth |
| V1 release | `PY1-B05`, `PY1-B10.3`, `AN1-B10`, `SY1-B10` to `SY1-B13`, `SY1-B04`, `SY1-B05`, `SY1-O01`, `SY1-B05.2` | in the queues |
