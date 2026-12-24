# PlantLibrary — Continuation runbook: resume after the pause, renew the process, finish V1 (stages `A`, `P`, `C`)

*Written 2026-12-14 (Fable 5.2, an operator-requested session) at superproject `9553d37`, from the measured state in
`SNAPSHOT_phase-c-status_2026-12-14.md` and the reconciliation in
`PROPOSAL_process-and-layout-reconciliation_2026-12-14.md`. It is the operator's entry point from today. It decides
nothing: every choice is the operator's and is recorded where section 2 says. It carries no proof: a batch's proof is
its rows' `validation` cells under `run-batch`, and each step below names its done-when, not how to test it.*

## 0. What this is

| | |
|---|---|
| Scope | (1) Stage `A`: bring the paused program to a clean, pushed, decided state. (2) Stage `P`: the process and layout renewal of the proposal, if the operator decides for it. (3) Stage `C`: the remaining V1 work, by lane, with what may run side by side |
| Not here | Row and batch status (each package's `TASK_CHECKLIST.md`); decision texts; test commands (the suite guides and the rows' `validation` cells); the reasons for the process changes (the proposal) |
| Relation to the Phase C runbook | `PROMPTS_phase-c-runbook_2026-12-03.md` stays the open program's runbook of record until step `A-2` records the operator's decisions. From then this file is the entry point, and step `P-2` changes the line of the superproject `CLAUDE.md` that names it. The stages `S2` to `S6` of the Phase C runbook live on as the lanes of section 6 here |
| Ledger of record | Section L here for the steps `A-…` and `P-…`; the packages' checklists for every batch |
| Questions | Until `A-2`: `REGISTER_operator-questions_2026-10-13.md`. After `A-2`, if decision 7 is taken: the open-questions page that step `P-2` creates |
| The three kits | Outside the repositories, read-only, on this machine under `G:\PhotoViewer_Work\`: `KIT_gate-and-driver-process_2026-12-14`, `KIT_lean-lane-adoption_2026-12-14`, `KIT_package-layout-v2-adoption_2026-12-10`. A session reads them where they lie and copies no file out of them |
| The paused orchestrator's notes | Outside the repositories: `G:\Programmierung\_orchestrator\` (`STATUS.md`, `queue.json`, `logs\`). Read-only from here on |

## 1. Where things stand

The snapshot has the detail. In six lines:

- Paused by the operator on 2026-12-05 22:22. No batch was cut off; every suite's content is clean.
- Three finished batches are committed in their suites and not integrated: Server `b21c825`, PyApp `cc9c4e3`,
  AndroidApp `ae16e7a`.
- 409 of 751 rows are `done`; 301 are open; about 75 planned batches remain, 40 of them in the PyApp.
- Server and SharedContracts are finished. All four parts can be tried by hand today (snapshot, section 4).
- About 160 answered questions wait for the operator's veto; one question is open (`Q-C2-626`).
- The process itself is the largest open choice: twelve decisions in the proposal's section 9.

## 2. Rules

1. **The binding rules are elsewhere.** The superproject `CLAUDE.md` and each suite guide bind every step. A prompt
   never overrides a skill or the hygiene block. Until step `P-2` lands, `run-batch`, `plan-batch` and the session
   rules are the ones in force today.
2. **Nothing of stage `P` is in force before the operator's decisions are recorded** (step `A-2`). A step of stage
   `P` that would rely on a decision the operator did not take is skipped, and what depends on it is named in its
   report.
3. **One fresh session per step**, in the step's working folder, on the model and effort its line names, with the
   fenced block pasted unchanged. A *Note* beside a block is for the operator and is never pasted.
4. **Each step ends** with its suite commits on `main`, then one superproject commit on `master` that moves the
   gitlinks and flips its row in section L, after the checks `CLAUDE.md` names for the edit made. A step pushes only
   where its block says so.
5. **Stage `P` needs a drained tree**: no batch in flight in a suite while a `P` step writes there. The pause gives
   that today; stage `C` starts only when section L says so.
6. **Models.** Opus 5.6 at high for every step, at xhigh for `P-2` (the text every later session obeys) and `P-4`
   (the script that pushes). After decision 8 is recorded, a batch runs on the model its queue line names.

## 3. The plan at a glance

| Stage | Steps | Side by side? | Who |
|---|---|---|---|
| `A` Resume | `A-1` integrate the three finished batches, push | alone, first | a session |
| | `A-2` the veto sitting, `Q-C2-626`, the twelve decisions | after `A-1` | **you**, with a session that records |
| | `A-3` your own acts: the keystore, the GitHub settings, the scratch volumes, the library copy | any time, beside everything | **you** |
| `P` Process | `P-1a` the gate script and the PyApp's gate (the canary) | alone | a session |
| | `P-1b` … `P-1f` the gates of Server, SharedContracts, Dashboard, AndroidApp, Workspace | **all five side by side** (five repositories), after `P-1a` | five sessions |
| | `P-2` the process text, seven repositories, one set of commits | alone, after every `P-1` | a session; **you read** the result |
| | `P-3a` the layout script and the PyApp canary package | alone, after `P-2` | a session |
| | `P-3b` the other packages | **one session per suite, side by side**, after `P-3a` | up to five sessions |
| | `P-4` the driver, its tests, the six queue files | beside `P-3b` (it writes the superproject only until its last act) | a session; **you watch** the first three steps |
| | `P-5` the nightly | after `P-4`; beside `P-6` | a session |
| | `P-6` the canary: five PyApp batches, then five in the other suites; the measurement | after `P-4` | the driver; a session reports |
| `C` Product | the lanes of section 6 | **one lane per suite side by side**; inside a suite strictly one after the other; the four resource locks decide what waits | the driver; **you** for the attended acts |

Estimated: stage `A` half a day with your sitting; stage `P` two working days; stage `C` set by the PyApp lane,
about 40 batches one after the other.

## 4. Stage `A` — resume

**`A-1` — integrate what finished after the pause** · Opus 5.5 · high · cwd the superproject (`master`) · writes the
register, the Phase C runbook's §Q.1b, the superproject gitlinks · precondition: none

```text
PlantLibrary superproject - integrate the three batches that finished after the pause (continuation runbook A-1,
rework/PROMPTS_continuation-runbook_2026-12-14.md).
Scope: Server b21c825 (SV1-B06 closing run), PyApp cc9c4e3 (PY1-B25), AndroidApp ae16e7a (AN1-B05). Each is one
commit ahead of its gitlink and of origin/main. Nothing else is integrated and no batch is started.
Read first: CLAUDE.md session rules 5 to 7; the head and "Running" table of G:\Programmierung\_orchestrator\STATUS.md
(it reserves the question ids: 805-807 for AN1-B05, 808-810 for PY1-B25, 814-815 for the Server run); the final
result record of each child's log under G:\Programmierung\_orchestrator\logs\ for the question rows it proposed;
each suite's STATE.md entry and evidence file for its batch.
Do: (1) confirm each of the three suites is on main and its content is clean (files under design/ that differ in
line endings only are the known state: git diff --ignore-cr-at-eol is empty); (2) write the proposed rows into
rework/REGISTER_operator-questions_2026-10-13.md under the reserved ids, in the register's own row form, each
"answered by the orchestrator under the operator's standing instruction (Q-G-03), listed for veto", and mirror them
in rework/PROMPTS_phase-c-runbook_2026-12-03.md section Q.1b; an id a child did not use stays unused; (3) one
superproject commit that moves the three gitlinks and carries the register and the mirror, and flips row A-1 of
the continuation runbook's section L.
Constraints: no suite file is edited; no test, build or stack; a row whose proposed text is unclear is written as
the child wrote it and named in your report, never completed by you.
Done when: the superproject shows no change of its own (a suite still listed only for line-ending-only files under
design/ is the known state), the checks CLAUDE.md names before a commit are at zero, each moved
suite's main is pushed, each gitlink's commit is on its suite's remote, and master is pushed (plain git push).
Commit line: phase-c: integration after the pause - Server b21c825 (SV1-B06 done: SV-V1-SEC-01 closed on the O-4
sign-off), PyApp cc9c4e3 (PY1-B25 done: PY-V1-SYNC-09), AndroidApp ae16e7a (AN1-B05 done: AN-V1-MEDIA-01, -02);
Q-C2-805..815 (a) for veto
```

**`A-2` — the operator's sitting** · Opus 5.5 · high · cwd the superproject (`master`) · writes the register, the two
§Q mirrors, section L here · precondition `A-1`

```text
You are the operator session of the PlantLibrary continuation runbook (cwd the superproject, branch master;
rework/PROMPTS_continuation-runbook_2026-12-14.md step A-2). You record; you never answer a question yourself.
Read: rework/REGISTER_operator-questions_2026-10-13.md - every row whose State is open and every Q-C2 row whose
Answer says "answered by the orchestrator" with no "confirmed by the operator" line; the proposal
rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md section 9.
Walk the operator through three parts, in this order.
Part 1, the veto list, by groups and not row by row: first, one line each, every row that reads, widens, narrows or
amends a validation cell, a done-when, a package scope, a page contract or a contract schema, and every row marked
as a missed bound; then Q-C2-733 on its own (a veto reopens the walkthrough row); then the rest as one set per
suite, each with its count and its three most consequential rows named. For each group ask: confirmed, or which
rows are vetoed.
Part 2: Q-C2-626, with its options and what waits behind it.
Part 3: the twelve decisions of the proposal's section 9, one at a time, each with its recommendation and what
changes in which rule if it is taken.
Record the operator's words verbatim with the UTC time and the option they resolve to. A confirmation adds
"confirmed by the operator <date>: <words>, no veto" to each row's Answer cell. The twelve decisions become twelve
new rows at the next free Q-C2 ids, state answered, the operator's words in the Answer cell. Mirror the states in
the Phase C runbook's section Q. Flip row A-2 of the continuation runbook's section L and write, in its Note cell,
which of the twelve were taken.
Constraints: edit only the register, the Phase C runbook's section Q and the continuation runbook's section L; no
test of any kind; a vetoed row is recorded and left for a plan act, not acted on here.
Done when: no row is left unconfirmed without the operator having seen its group; the checks CLAUDE.md names before
a commit are at zero; one commit by pathspec, pushed.
Commit line: phase-c: operator - veto sitting and process decisions <date> (<ids>)
```

*Note:* the sitting is the only place where the 160 rows can still be reversed cheaply. Part 3 decides whether stage
`P` runs. If you want to try the apps before you decide, do that first: snapshot, section 4.

**`A-3` — your own acts, any time**

| Act | Unblocks |
|---|---|
| Create the AndroidApp release keystore outside the repository and name its path and passwords in the git-ignored `keystore.properties` (`Q-C2-772`, `Q-C2-781`) | the signed leg of `AN-V1-REL-01` |
| GitHub, Dashboard and AndroidApp repositories: the variables and token their CI needs to read the private SharedContracts repository | green remote CI |
| Remove the scratch volumes and images the restore drill and the clean install of `SV1-B06` left (listed in the Server's `STATE.md`) | disk only |
| Place a copy of a populated personal library at `PlantLibrary_PyApp/.tmp/pydm1/rtl-09/library.db` (`Q-C2-17`) | `PY-DM-RTL-09` |
| Start Docker Desktop and leave it running while stage `C` runs | every `STACK` step |

## 5. Stage `P` — the process and layout renewal

Runs only for the decisions taken at `A-2`. The proposal is the specification: its section 5 for the gate, 6 for the
driver, 7 for the texts, 4 for the layout. The order below must not be changed: the texts name the gate, and the
driver rests on the texts.

**`P-1a` — the gate script, and the PyApp's gate as the canary** · Opus 5.6 · high · cwd the superproject · writes
`scripts/gate/` here and the PyApp's gate settings, quarantine list and test settings · precondition `A-2` with
decisions 5 and 6 taken

```text
PlantLibrary - the gate, canary suite PyApp (continuation runbook P-1a,
rework/PROMPTS_continuation-runbook_2026-12-14.md).
Read first: the proposal rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md sections 3 and 5; the
operator's decisions as step A-2 recorded them; in the kit folders the runbook's section 0 names: the gate-and-driver
kit's sources/4_gate/ and its PLAN_fast-gate-and-slim-process, and the lean-lane kit's sources/scripts/gate/gate.py
and shards.py for the re-run of a red alone. The kits describe other repositories: port what the proposal takes,
copy no file.
Scope: (1) scripts/gate/gate.py in the superproject, standard library only, with its tests: it reads a suite's
settings file, runs every step, prints at most 25 lines, writes logs under the suite's .tmp/ and one JSON record,
and ends with 0, 1 or 2 as the proposal's section 5 says; (2) in PlantLibrary_PyApp: the settings file, parallel
test processes pinned to the performance cores with the process count measured at 1, 4 and 8, a timeout per test,
the quarantine list holding every red that is left, grouped by cause with its owner row, and the hook that makes a
listed test an expected failure, strictly.
Constraints: harness and settings only. No product file is edited, no assertion is weakened, no test is deleted; a
red that needs a product change is listed, not fixed. Every test process uses its own app data under .tmp
(Q-C2-346). The present closeout harness and the skills are not touched: they stay in force until P-2. One writer
per repository.
Done when: the PyApp's gate ends with 0 three times in a row with the same verdict, its seconds and process count
are in your report, one seeded defect makes it end with 1, and the gate's own tests pass.
Commit lines: "process: P-1a - gate settings, quarantine list, parallel run" in the PyApp; "process: P-1a - the gate
script; PyApp <sha>" in the superproject. Do not push.
```

**`P-1b` … `P-1f` — the other suites' gates** · Opus 5.6 · high · cwd each suite · five sessions side by side ·
precondition `P-1a`

```text
PlantLibrary_<Server|SharedContracts|Dashboard|AndroidApp|Workspace> - this suite's gate (continuation runbook
P-1<b|c|d|e|f>, ../rework/PROMPTS_continuation-runbook_2026-12-14.md).
Read first: the proposal ../rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md section 5, this suite's
row; ../scripts/gate/gate.py and the PyApp's settings file as the worked example; this suite's CLAUDE.md commands.
Scope: this suite's gate settings file with its machine-tier steps and its named real-tier steps; a quarantine list
(empty unless a red is left; then one line per test with its cause); where this suite's .gitattributes pins LF for
only part of design/, the lines that cover every path the Design Kit's sync writes, so that the tree reads clean.
Constraints: harness and settings only; no product file, no weakened assertion, no deleted test; the real tier is
declared, and run only if its lock is free and you say so in your report; ../scripts/gate/gate.py is not edited
here: a need is a finding for the superproject.
Done when: the gate ends with 0 three times in a row from this suite's folder inside the time you report, and
git status --porcelain is empty after your commit.
Commit line: process: P-1 - gate settings for <suite>. Do not push.
```

*Note:* the five sessions write five repositories, so they may run together. The superproject commit that moves the
five gitlinks and flips `P-1b` to `P-1f` is the last act of whichever session ends last, or yours with one sentence
to any session.

**`P-2` — the process text** · Opus 5.6 · xhigh · cwd the superproject · writes the skills, agents, `CLAUDE.md` and
`SCOPE.md` files of seven repositories · precondition every `P-1` done; decisions 2, 4, 7, 8, 9 as taken

```text
PlantLibrary - the process text in one set of commits (continuation runbook P-2,
rework/PROMPTS_continuation-runbook_2026-12-14.md).
Read first: the proposal's section 7 (the list of edits) and sections 3, 4 and 6; the operator's decisions as
recorded at A-2; in the gate-and-driver kit: PLAN_run-batch-skill-v2, sources/3_process-text/ (run-batch, plan-batch,
CLAUDE.md, SCOPE.md) as the worked example; in the layout kit: the guide's section 8.1; the present skills and the
seven CLAUDE.md files.
Scope: exactly the proposal's section 7 table, limited to the decisions taken: run-batch and plan-batch ported to
the new form with a version bump and a header note; the history line on validate-real-stack and its agent; the
reviewer's rule; the superproject CLAUDE.md "Workflow" and "Session rules" and its "Older wording" paragraph, and
its "Programs" line naming this runbook; each suite's CLAUDE.md without the process text it repeats; one-page
SCOPE.md for each active package; the open-questions page with the register and the Phase C runbook marked history
in rework/INDEX.md; the parity check's list. Edit once in the superproject, mirror byte for byte, one commit per
repository.
Constraints: a product rule, a standing invariant, a command or a suite parameter is never dropped: what leaves a
CLAUDE.md is process text only, and your report lists every removed paragraph with where its rule now lives or why
it ended. AGENTS.md and .codex/** are not touched. No package row, anchor or validation cell is edited: older text
is bridged by the "Older wording" paragraph. Hygiene block untouched.
Done when: every gate ends with 0; a search for the removed names finds no live instruction outside "Older wording";
the seven skill copies are byte-identical; your report gives each CLAUDE.md's lines before and after.
Commit lines: "process: P-2 - process text" in each suite; "process: P-2 - process text, seven repositories
(<suite> <sha>, ...)" in the superproject. Do not push: the operator reads first.
```

*Note:* read the new superproject `CLAUDE.md` session rules and one `SCOPE.md` page yourself before anything is
pushed. They are what every later session obeys.

**`P-3a` — the layout script and the canary package** · Opus 5.6 · high · cwd the superproject · writes
`scripts/layout/` here and PyApp `implementation/Design_Migration_V1` · precondition `P-2`; decision 9 taken

```text
PlantLibrary - package layout, STATE.md to a page: the script and the canary (continuation runbook P-3a,
rework/PROMPTS_continuation-runbook_2026-12-14.md).
Read first: the proposal's section 4; the layout kit's guide, sections 7.2 to 7.4 and 10 (its inventory is of
2026-12-03: measure again).
Scope: (1) the migration script and its separate checker under scripts/layout/ in the superproject, standard library
only, with the decision section's form, the id pattern and the log's order as parameters; (2) PyApp
implementation/Design_Migration_V1: decisions to decisions/<yyyy-mm>/<id>.md with the local ids kept, the log to
journal/STATE_<yyyy-mm>.md, every other section to one journal file, views/DECISIONS.md, and the STATE.md page
written by you from the old head, 200 lines at most; the receipt as a journal file; a tag layout-v1-final-PyApp-DM1
on the last commit before; (3) Workspace scripts/check_contract_version_drift.py reads journal/ too.
Constraints: bytes are moved, not rewritten: each file keeps its line endings; the three batch files are not
touched; every reader of STATE.md that a search finds is either changed or named in your report.
Done when: the checker says equal; the page is 200 lines or fewer; the static census still reads 0 errors.
Commit lines: "process: P-3a - layout P1, Design_Migration_V1" in the PyApp; "process: P-3a - layout script; PyApp
<sha>" in the superproject. Do not push.
```

**`P-3b` — the other packages** · Opus 5.6 · high · one session per suite, side by side · precondition `P-3a`

```text
PlantLibrary_<Suite> - package layout, STATE.md to a page (continuation runbook P-3b,
../rework/PROMPTS_continuation-runbook_2026-12-14.md).
Scope: with ../scripts/layout/ as P-3a left it, migrate each package of this suite that the proposal's section 4
table marks "yes": run the script in its dry form, read its report, run it, run the checker, write the page, write
the receipt, tag the last commit before. One commit per package.
Constraints: as P-3a; the script is not edited here: a need is a finding for the superproject.
Done when: the checker says equal for each package and each page is 200 lines or fewer.
Commit line: process: P-3b - layout P1, <package>. Do not push.
```

**`P-4` — the driver** · Opus 5.6 · xhigh · cwd the superproject · writes `scripts/orchestrator/` here and each
suite's `implementation/QUEUE.md` · precondition `P-2`; decisions 2, 3, 6 taken

```text
PlantLibrary - the driver for seven repositories (continuation runbook P-4,
rework/PROMPTS_continuation-runbook_2026-12-14.md).
Read first: the proposal's section 6; in the gate-and-driver kit: PLAN_cheap-orchestration, sources/5_driver/ whole
(drive.py, the templates, the tests with the stand-in executable, the example queue), and the proposal's section 6
findings 1, 2, 6 and 7; the paused orchestrator's launcher G:\Programmierung\_orchestrator\launch.ps1 for how the
executable is found on this machine.
Scope: scripts/orchestrator/ in the superproject: the driver with the verbs of the proposal's section 6, one lane
per suite, the four locks as files it holds, the checks after a step, the suite push, the gitlink commit and the
superproject push in that order, the version-only re-pin as a step without a session, its cost log; its tests with
a stand-in for the claude executable and scratch git repositories, no model; then implementation/QUEUE.md in each
suite, written from the open batches in the order of the continuation runbook's section 6, each line with its
model, locks and requires.
Constraints: standard library only; it never resets, stashes, cleans, force-pushes or deletes a branch, never
starts a second writer in a suite, never touches a volume or an image; a real-screen step prints its start and its
end. The queue files hold only batches that exist; a batch that needs a plan act first is a plan line.
Done when: the driver's tests pass; its dry form prints, for every lane, the step it would start and why the next
one waits; the queue files are committed.
Commit lines: "process: P-4 - queue" in each suite; "process: P-4 - the driver (<suite> <sha>, ...)" in the
superproject. Push after the operator has read the dry form's output.
```

*Note:* then start the driver for one step at a time, three times, and watch: the first step of the PyApp lane, one
step that takes `STACK`, one re-pin without a session. Tell the session that wrote the driver what you saw.

**`P-5` — the nightly** · Opus 5.6 · high · cwd the superproject · precondition `P-4`; decision 11 taken

```text
PlantLibrary - the nightly run (continuation runbook P-5, rework/PROMPTS_continuation-runbook_2026-12-14.md).
Scope: the driver's nightly verb: every suite's gate with its real tier, one suite after the other, holding all four
locks, at a pinned commit of each suite; a baseline of what was red on its first run, each baseline red with an
owner row or a queue line; one summary of at most 15 lines (newly red, newly green, still red) in the driver's
scratch; the command line for a Windows scheduled task, for the operator to register.
Constraints: no session is started by the nightly; it never runs beside a lane that holds a lock (it waits or
skips, and says so); it changes no tracked file.
Done when: one nightly has run to its end and its summary and baseline exist.
Commit line: process: P-5 - the nightly. Push.
```

**`P-6` — the canary and its measurement** · the driver, then Opus 5.6 · high · cwd the superproject · precondition
`P-4`

Run the first five PyApp steps of the queue under the driver, then five across the other suites. Then:

```text
PlantLibrary - the canary measured (continuation runbook P-6, rework/PROMPTS_continuation-runbook_2026-12-14.md).
Scope: one file rework/EVIDENCE_process-canary_<date>.md with its INDEX line: per canary step the tokens, turns,
minutes and gate seconds from the driver's cost log and the gate records; the medians against the proposal's
section 8 targets and against the baseline of its section 1; every step that needed a second run and why; the
largest remaining cost named. Read-only apart from that file.
Constraints: a miss is reported with its cause; no rule is proposed that the proposal does not name unless you say
why.
Done when: the file is committed and the checks CLAUDE.md names are at zero.
Commit line: process: P-6 - canary measured. Push.
```

## 6. Stage `C` — the remaining work, by lane

After `P-4` the queue files hold the order and the driver runs it; this table is what they were written from. If
stage `P` is not taken, the same lanes run as before (section 7). A lane is one suite; lanes run side by side;
inside a lane the steps run strictly in the order given.

| Lane | Order | Locks | Waits on |
|---|---|---|---|
| **PyApp** (the long pole, about 40 batches) | 1. the test tree: `PY1-B13`, `PY1-B15`, `-B16`, `-B17`, then `PY1-B14` again. 2. sync and planner findings: `PY1-B26` → `PYGP1-B23`; `PY1-B22`; `PYGP1-B21`; `PY1-B23`. 3. the design versions `PYDM1-B71` → `-B72` → `-B73` → `-B74`, then `PYGP1-B20`, `-B18`, `-B19`. 4. the GUI proof: `PYDM1-B51` to `-B59`, `-B60`, `-B65` to `-B67`. 5. V1: `PY1-B08`, `-B11`, `-B01`, `-B02`, `-B03`, `-B12`, `-B09`, `-B10`, `-B00`. 6. the gate batch `PYDM1-B29`. 7. `PY1-B05` | `DESKTOP` and `SCREEN` for the right-to-left and real-window legs and the walkthroughs; `STACK` for `PY1-B01`, `-B12`, `-B00` | the library copy for one row; the Narrator listen |
| **AndroidApp** | `AN1-B06` → `AN1-B07` → `AN1-B03` (rest) → `AN1-B17` → `AN1-B08`; the re-verify remainders `ADM1-B28`, `-B30` to `-B35`, `-B37`; `AN1-B15`, `AN1-B16`; the gate batch `ADM1-B23`; `AN1-B22` (signed leg); `AN1-B09` | `EMULATOR` throughout; `STACK` for most | the keystore for the signed leg |
| **Dashboard** | `WGP1-B10` → `WGP1-B12`; `WD1-B05` again; `WD1-B09`; a plan act for `WDM1-B18` and `-B20`, then both; `WD1-B10`; `WD1-B00`; the gate batch `WDM1-B36` | `STACK` for all but `WD1-B09` and the plan act | `Q-C2-626` for `WD1-B10`; your sign-off on the gate report |
| **Server** | a plan act for the enrichment cooldown row (`Q-C2-764`), then its batch; `SV-SYNC-REFDATA-01` once its decision is recorded | `STACK` from the start of any step that may edit `app/`, `deploy/` or a migration (`Q-C2-282`) | — |
| **SharedContracts** | only what a client lane asks for: at most one design step and one contract step per stage boundary | — | the client rows that ask |
| **Workspace** | `SY1-B03`; the convergence walkthrough a second time, after `PYGP1-B21` and `WGP1-B10`; then the release chain: `SY1-B04` together with AndroidApp `AN1-B10` → `SY1-B07` → `SY1-B05` | all four for the walkthroughs | every client lane; `PY1-B05`, `WD1-B05`, `AN1-B09`, `AN1-B22` |

**What may run side by side, and what may not.**

- Side by side: any two lanes, as long as they do not need the same lock. The PyApp's steps 1, 2 and 4 need no stack,
  so the PyApp runs beside whichever of AndroidApp, Dashboard and Server holds `STACK`.
- One after the other: everything inside one suite; every holder of `STACK` (the AndroidApp, the Dashboard, the
  Server's code rows, the PyApp's stack rows and the Workspace walkthroughs take turns); a contract step before the
  client rows that consume it; a design step before the re-pins that take it; the release chain.
- Never together: a Server step that may edit `app/`, `deploy/` or a migration and any other `STACK` holder; two
  walkthroughs on the screen; the nightly and a lane that holds a lock.
- The PyApp lane sets the end date. Nothing in another suite shortens it; the test-tree repair first does, because
  every later PyApp closeout meets those tests.

## 7. If stage `P` is not taken, or only partly

| Choice | What runs | What it costs |
|---|---|---|
| **Full** (recommended) | `A`, `P`, then `C` under the driver | two working days before the next product batch |
| **Minimum** | `A`, then decisions 7 and 10 only, recorded as register answers, then `C` under the old orchestrator | no process work; the question flood and the re-pin sessions end, the rest stays |
| **Unchanged** | `A`, then `C` under the old orchestrator | at the measured rates about 31 million tokens per finished batch and about 180 new question rows a day |

To resume the old orchestrator: a fresh session in the superproject with the prompt it was started from
(`G:\Programmierung\_transfer\PROMPT_orchestrator_phase-c_2026-12-03.md`) and one added sentence: "Resume from
`G:\Programmierung\_orchestrator\STATUS.md`; step `A-1` of the continuation runbook has integrated the three finished
children; continue from its `## Next` list." Its `queue.json` still names `AN1-B05` as holder of two locks; that
session ended, so the new session clears them first.

## 8. What waits on you

| What | When | Step |
|---|---|---|
| The veto sitting, `Q-C2-626`, the twelve decisions | now | `A-2` |
| The keystore, the GitHub settings, the scratch volumes, the library copy, Docker Desktop running | any time | `A-3` |
| Reading the new session rules and one scope page | after `P-2`, before its push | `P-2` |
| Watching the driver's first three steps | after `P-4` | `P-4` |
| Registering the nightly's scheduled task | after `P-5` | `P-5` |
| The Narrator listen for the planner (`Q-C2-459`); the audio listen of `PY-V1-DV-13` | when the PyApp lane reaches its gate batch | stage `C` |
| The sign-off on the Dashboard's gate report (`WDM1-B36`) | when the Dashboard lane reaches it | stage `C` |
| Being at the screen for `AN1-B10` with `SY1-B04`, if you want to see the acceptance run (it may run unattended, `Q-C2-454`) | at the release chain | stage `C` |
| The Design Kit release from the findings list (`O-8`) | not urgent | — |

## L. Ledger — flip as you go

Status vocabulary: `todo` · `running` · `done <date> — <repo> <sha>` · `skipped (<decision>)` · `held (<why>)`.
Batches are not listed: their checklists are the ledger.

| Step | Title | Status | Note |
|---|---|---|---|
| `A-1` | Integrate the three finished batches; push | done 2026-12-22 — superproject (this commit) | Server `b21c825`, PyApp `cc9c4e3`, AndroidApp `ae16e7a`; `Q-C2-805` to `-808` and `-814` (a) for veto; `-809`, `-810`, `-815` unused |
| `A-2` | The operator's sitting: veto list, `Q-C2-626`, twelve decisions | done 2026-12-22 — superproject (this commit) | 164 rows confirmed, no veto; `Q-C2-626` (a). All twelve decisions taken as recommended (`Q-C2-816` to `-827`), decision 8 (`Q-C2-823`) with Opus 5.6 and Sonnet 5.6 instead of 5.5; so no `P` step is skipped |
| `A-3` | The operator's own acts | todo | each act on its own |
| `P-1a` | The gate script; the PyApp's gate | done 2026-12-22 — superproject (this commit) | PyApp `b9a4c9e`; 8 processes, 283 to 329 s in the three final runs, 24 tests on the quarantine list |
| `P-1b` | Server gate | done 2026-12-22 — superproject (this commit) | Server `cbe3538`; 25 to 27 s in the three final runs, 8 processes; quarantine list empty, 15 files on the format list |
| `P-1c` | SharedContracts gate | done 2026-12-22 — superproject (this commit) | SharedContracts `27eec68`; 16 to 26 s; quarantine list empty; no real tier |
| `P-1d` | Dashboard gate | done 2026-12-22 — superproject (this commit) | Dashboard `4571339`; 67 to 78 s, 8 vitest workers; no red, 106 files on the format list. Finding for `gate.py`: a vitest or Gradle step has no quarantine and no run of a red alone (proposal section 5 names both); not needed today |
| `P-1e` | AndroidApp gate | done 2026-12-22 — superproject (this commit) | AndroidApp `c5ece7a`; 22 s with Gradle warm, about 3.5 min after a cold lint; the real step `instrumented` run once, green. One census literal in a test allowlisted |
| `P-1f` | Workspace gate | done 2026-12-22 — superproject (this commit) | Workspace `8763ff8`; 2 to 5 s; no real-tier step. Finding: the two package checks in `scripts/harness/` cannot read one suite alone, `scripts/gate_packages.py` narrows them. The `STACK` steps of all suites are declared, not run (Docker was down); 64 `design/` files of the PyApp still show as modified (line endings only), its `.gitattributes` does not cover them |
| `P-2` | The process text, seven repositories | done 2026-12-22 — superproject (this commit) | PyApp `9bdc41c`, Server `9491d4e`, SharedContracts `b985d2c`, Dashboard `afa33cc`, AndroidApp `27eeea0`, Workspace `33f6f9f`; **not pushed: the operator reads first**. Guides: superproject 210 to 146 lines, PyApp 546 to 394, Server 329 to 167, Dashboard 256 to 141, AndroidApp 218 to 117, SharedContracts 195 to 113, Workspace 158 to 66; the first four stay above the proposal's targets because what is left is product text. Findings: no later step carries the check of the batch-file grammar the proposal's section 4 promises (for `P-3a` or `P-4`); the gate runs neither the PyApp's `mypy` and offline smoke nor the Dashboard's `vite build`, so the sessions do; `scripts/harness/` of PyApp and Server waits for a retiring row |
| `P-3a` | Layout script; PyApp `Design_Migration_V1` | done 2026-12-22 — superproject (this commit) | PyApp `14bdf21`, Workspace `8cc3ab2`; not pushed. `STATE.md` 596 KB to a page of 90 lines; 117 decisions, 96 log entries; the checker says equal, the census output is the same as before. For `P-3b`: the settings of the other ten packages, each run dry, are in the head of `scripts/layout/migrate_state.py`; the census parser reads `STATE.md`, so the page keeps one dated line for each `blocked` or `deferred` row whose own cells do not say it (compare the census before and after); the Dashboard's `WD1-B10` reads the implementation base from its `Design_Migration_V1` `STATE.md`, so that page names it. Findings, not changed here: the skill `sync-contracts` still sends the adopted version to the "`STATE.md` continuation log"; the comments and one message of `tests/test_repo_hygiene.py` (PyApp, Server) name a `STATE.md` entry where a hygiene decision is meant; the drift check takes the first version number of an entry that says "contract", and so shows the design version for the three clients; no step carries the batch-file grammar check yet (the `P-2` finding) |
| `P-3b` | Layout, the other packages | done 2026-12-22 — superproject (this commit) | Server `d33ab95`; SharedContracts `8a10a72`; Workspace `089fe3e`; AndroidApp `6e236f5` (design migration), `32c16cd` (V1); Dashboard `00ed323` (design migration), `18bd129` and `1716e09` (planner), `8b68ca8` (V1); PyApp `08b71a6` (planner), `2487480` (V1); not pushed, nor the tags `layout-v1-final-<Suite>-<DM1, GP1 or V1>`. Ten packages; each receipt is the package's `journal/2026-12-22_layout-p1-migration.md`: the checker says equal, no row, batch or decision changed, the census reads as before. What the receipts found: (1) the census reads `STATE.md`, so each page keeps one dated line for each `blocked` or `deferred` row; the Dashboard's V1 page names seven blocked rows of `WD1-B10` in short form, because written in full the census counts that batch as done. (2) `SV-SYNC-REFDATA-01` waits only for the PyApp's `PY-V1-REFDATA-01`, its decision is recorded since 2026-07-14 (section 6 says otherwise). (3) AndroidApp: most re-verify remainders close only after `AN1-B16`; that batch waits for the capture naming `RC-A9A-11` in the skill `android-validation`; gated rows need a plan act first; `CLAUDE.md` there says 14 modules, there are 15. (4) Dashboard: `WD1-B10` needs a plan act before a row flips (`Q-C2-626` (a)). (5) Old "Durable status" sections were months out of date, the pages count the cells of 2026-12-22. (6) No step yet writes the line "history" into the finished packages' three old files (the proposal's section 4, rule 3). (2) to (4) are in the queues of `P-4` |
| `P-4` | The driver; the six queue files | done 2026-12-23 — superproject (this commit) | Queues: PyApp `5daac3a`, AndroidApp `ad30a43`, Dashboard `69766df`, Server `4b3c5fa`, SharedContracts `e95cbd9`, Workspace `b63c3a3`, `e877648`; 94 lines: 79 batch runs, 11 plan acts, 4 operator lines; **not pushed: the operator reads the dry form first**, then watches three steps. `scripts/orchestrator/`: 34 tests, no model; its `README.md` says how it is used. The dry form also names each line that no order of steps can start (requires in a circle); today there is none, and a plan act that writes one fails its check. Every row that is not `done` or `deferred` has a line, but `WD-V1-DS-01` and `-06`, which `WD1-P01` defers (`Q-B6a-23` (a)). Order changed against section 6: `PY1-B00` before `PY1-B01` and `-B02`, whose rows require it; the AndroidApp's remainders after `AN1-B16`, only their fixes before it; `AN1-B10` after `SY1-B04`. No re-pin line exists today (every pin is current, the PyApp's are batches): the third watched step comes with the next design version; the re-pin was replayed on a clone against the AndroidApp's `ad8863b`. The check of the batch-file form (the finding of `P-2` and `P-3a`) is in the driver. Findings: the first `run` pushes nothing of somebody else's, so the operator's push comes first; a line that needs several locks reserves none while it waits; the driver does not look whether Docker runs before a `STACK` step; the listen with Narrator (`PY1-O01`) lies on the way to the release; `CLAUDE.md`'s layout table does not name `scripts/orchestrator/` yet; the AndroidApp's `CONFIGURATION.md` lacks the `1.9.0` clause in its `decisions/` row. New question `Q-C2-828` |
| `P-5` | The nightly | done 2026-12-23 — superproject (this commit) | Dashboard `37eccdf` (queue line, eslint); **not pushed**: `P-2` and `P-4` wait for the operator's reading. `drive.py nightly` (`scripts/orchestrator/nightly.py`, its `README.md` section "The nightly"). First night 2026-12-23, 00:22 to 00:45, every real-tier step ran: AndroidApp, PyApp, Server, SharedContracts, Workspace green; Dashboard three live specs red. They are the baseline; owner: the new plan line `WGP1-P02` (`scripts/orchestrator/nightly_baseline.txt`). While the nightly waits or runs the driver starts no step. **The operator registers the task**: `python scripts/orchestrator/drive.py nightly --task` prints the command. Repaired on the way: the driver's `state.json` could not be read while it was replaced, nor replaced while it was read; a red Playwright run made the Dashboard's next gate red through eslint; `.tmp` was not on the root allowlist (`D-2026-12-23-01`). For review: a suite runs at its own `HEAD`, not at the gitlink (a difference is logged); a lock that a waiting Server step keeps skips the whole night; the nightly restarts the API and the worker, so that they run the Server's commit, and builds no image, so a changed dependency needs a build first; the PhotoViewer driver on the same disk is not looked for |
| `P-6` | The canary measured | done 2026-12-23 — superproject `648ef1c` | ten driver steps, all `done` on the first run (PyApp `PY1-B13`, `-B15`, `-B16`, `-B17`, `-B14`; `WGP1-P01`, `WGP1-B10`, `SV1-P01`, `SY1-B03`, `AN1-B06`); `rework/EVIDENCE_process-canary_2026-12-23.md`: token and minute medians met, three targets missed; row flipped by the orchestrator session |
| `C` | The lanes of section 6 | — | truth in each package's checklist |
| — | Closing line | 2026-12-24 | stage `C` and `A-3` are absorbed by `PROMPTS_master-runbook_2026-12-24.md` (sections 2, 6 and 8); nothing is started from this file any more |

## H. History

- 2026-12-14 — written at superproject `9553d37` on the operator's request to see what was done, what works, what is
  open and how to continue, and to reconcile the three process kits; the snapshot and the proposal were written in
  the same session. Nothing of stage `P` is in force.
- 2026-12-22 — rule 6 and the model lines of the stage `P` steps moved from Opus 5.5 to Opus 5.6 on the operator's word
  ("change the stage P steps to Opus 5.6 and push", 17:16 UTC, operator session 176d7c58; beside `Q-C2-823`). `A-1` and
  `A-2` keep the model they were written with.
