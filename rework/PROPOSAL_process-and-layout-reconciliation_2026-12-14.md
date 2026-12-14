# PROPOSAL — Batch execution, testing and package layout for PlantLibrary: three kits reconciled against the measured run (2026-12-14)

*Written 2026-12-14 (Fable 5.2, an operator-requested session; Fable because a wrong cut across seven repositories
costs weeks). Status: **a draft for the operator. Nothing in it is in force.** It changes no skill, no `CLAUDE.md`, no
package and no test. Inputs, all read-only: the three kits under `G:\PhotoViewer_Work\`
(`KIT_gate-and-driver-process_2026-12-14`, `KIT_lean-lane-adoption_2026-12-14`,
`KIT_package-layout-v2-adoption_2026-12-10`), and this repository set at superproject `9553d37`. Every figure about
PlantLibrary was measured for this file; section 10 says how and what was not looked at. The state of the work is
in `SNAPSHOT_phase-c-status_2026-12-14.md`; the steps that would carry this out are in
`PROMPTS_continuation-runbook_2026-12-14.md`.*

## 0. In short

- **The two execution kits answer a problem PlantLibrary does not have, and miss the one it has.** Both were built
  because a batch's proof took hours. Here a batch takes a median of 16 minutes and 10.7 million tokens, closeout
  included. That is already better than PhotoViewer after its reform (40 minutes, 18 million) and the Conductor's
  pilot (50 minutes, 13.5 million).
- **PlantLibrary's cost is in the number of sessions, not in their size.** 280 sessions ran for 161 batches. A
  finished batch cost 31 million tokens all in. A fifth of all tokens went to planning sessions, a ninth to re-pins
  of the design version, 6 % to the orchestrator session, and 432 questions went to the operator.
- **So the kits are adopted by their purpose, not as a set.** Taken: the driver script in place of the orchestrator
  session, the one-command gate, the session that commits on a green gate, the two kinds of question, one file per
  batch for new work, the `STATE.md` page with decision and journal files, the model by the row's risk, the short
  instruction files, and a nightly run of the real stack. Left out, each with its figure: tiers by seconds, a
  worktree per batch, the script that settles owed proof, the Conductor's unattended path.
- **Where the two execution kits contradict each other, PlantLibrary's shape decides** (section 2): seven
  repositories already isolate the work, so no worktrees; the suites' whole test sets are small, so the gate runs
  all of them and needs no tiers; a superproject needs one script that pushes and moves the gitlinks, so the driver.
- **The layout answer is a hybrid** (section 4): the `STATE.md` page, decision files and the journal now, in every
  active package; every batch planned from now on is one file; the three old batch files are not migrated, they
  drain and then become history.
- **Two additions no kit names**, each with its reason (section 3): a version-only design re-pin is done by a script,
  and a row waits on a fact the driver checks, not on a status word a plan session has to flip.
- **Expected effect:** about a third fewer tokens per finished batch, no supervising session, and a question list
  the operator can read. An estimate with its basis (section 8), to be checked on a canary of five batches.
- **Twelve decisions are the operator's** (section 9). The first is whether this comes before the next product batch.

## 1. The baseline, measured

Period: 2026-12-03 13:30 UTC to 2026-12-05 21:41 UTC, 56 hours, up to six sessions at a time. "Tokens" are context
tokens: input, output, cache reads and cache writes together, the kits' own measure.

| Finding | Figure |
|---|---|
| Sessions with a usage record | 280: one orchestrator, 9 other superproject sessions, 270 child sessions in the suites |
| Tokens, all sessions | 5,002 million |
| Batch sessions (`/run-batch`) | 181, for 161 different batch keys; 16 keys ran more than once |
| One batch session | median 10.7 million tokens, 16 minutes, 73 turns; a quarter above 19.9 million; a tenth above 39.8 million and 67 minutes |
| By suite, median tokens and minutes | AndroidApp 18.1 and 27; PyApp 14.8 and 25; Dashboard 10.1 and 13; Server 10.1 and 13; SharedContracts 4.0 and 7 |
| Planning sessions | 80: 42 `/plan-batch` and 38 "plan touch" sessions; about 1,000 million tokens, 20 % of all |
| Batch sessions by purpose | feature or fix 116 (71 % of batch tokens); design re-pin or design step 41 (15 %); GUI re-verification 17 (12 %) |
| Batch sessions on a batch of one row | 77 of 181; the median batch had two rows |
| Subagents | used in 178 of 181 batch sessions; 413 million tokens, 11.5 % of the batch sessions' tokens |
| Context at a session's first turn | 55,000 to 68,000 tokens, before it has read its batch |
| Context per turn, average | 145,000 tokens |
| The orchestrator session | 298 million tokens, 1,391 turns, 213,000 tokens of context per turn; 104 integration cycles, a hand-written script for each |
| The model | Opus 5.5 in every session; the rows' `model` cells were not used |
| The plan | 185 batches and 562 rows on 2026-12-03; 335 batches and 793 rows now |
| Questions | 432 `Q-C2` rows; 1 open; about 160 answered by the orchestrator and not confirmed |
| Whole test set, serial, from the duration histories | PyApp 1,027 s over 149 files (11 files above 15 s hold 510 s; one file 159 s); Server 103 s over 33 files |
| Reds carried | The known-failures ledgers are empty; the PyApp has four known failures with owner rows and tests that depend on their order (`PY1-B13` to `-B17`) |
| Rows whose proof is owed | 154 `needs-reverify`: PyApp 128, AndroidApp 26 |
| Package files | PyApp `Design_Migration_V1`: 2.38 MB in four control files, `STATE.md` 596 KB; `STATE.md` above 100 KB in six more packages |
| Instruction files | 1,912 lines and 129 KB over seven `CLAUDE.md` (PyApp 546 lines); `run-batch` 413 lines, `plan-batch` 260 |

**Three premises of the kits, held against these figures.**

1. *The proof is the bottleneck.* No. A whole batch takes 16 minutes. The PyApp's whole test set runs in 17 minutes
   one test after the other, the Server's in under two.
2. *A batch session is too expensive.* No. It is below both kits' results.
3. *An orchestrator session costs more than the work.* Not in tokens: 6 %. But it is the single point everything
   hangs on, it wrote 104 scripts by hand, and it is the reason the program stood still for nine days.

**Where the tokens went instead.** For each finished batch there were 1.7 sessions. The extra sessions were plan
acts for one finding at a time, re-pins of a version number in three clients, and second runs of a batch whose
condition was not met yet. Inside each session, the instruction text sent with every turn is about 40 % of the
average context.

## 2. The three kits side by side

| Topic | Gate and driver (PhotoViewer) | Lean lane (Conductor) | Layout v2 guide |
|---|---|---|---|
| Unit of planning | A batch of rows in a package; the three batch files stay, with line budgets | One brief of at most 60 lines; the package files are frozen history | One file per batch (stage P2), once the Conductor has built the tool |
| The proof | One command, binary; the whole fast tier in parallel; a slow tier by touched path | One command, binary; the fast tier, plus what the batch touched or its brief names; the whole set only at night | — |
| A red the batch did not cause | Listed in a strict quarantine file that can only shrink | Re-run once alone; green alone passes and is logged; a baseline list for reds at the start | — |
| Isolation | One checkout; a clean tree before and after each step | One worktree and one branch per batch; a script fast-forwards `main` | — |
| Who starts a batch | A driver script reads a queue file and starts one headless session per step | A person starts `/batch`; unattended only through the Conductor product, not proven yet | — |
| Who commits and pushes | The session commits on a green gate; the driver pushes after its own gate run | The session commits and its landing script pushes | — |
| Decisions | One file per decision, with its id | One dated line in a ledger; ids end | One file per decision (stage P1) |
| `STATE.md` | A page that is rewritten | Frozen | A page of six sections, at most 200 lines |
| Evidence | The gate's JSON record; a journal file of at most 40 lines | None beyond the brief's status | Journal files |

**Where they agree, and PlantLibrary takes it as it is:** one gate command with exit code 0 or not and at most 25
lines of output; no validator agent; no hand-written evidence for what a machine checked; a commit on green without
a confirmation; scripts for everything that needs no judgement; a short instruction file; the model chosen by risk;
old text bridged by one paragraph and never rewritten; measurement from the session records.

**Where they contradict each other, and what decides it here.**

| Contradiction | Decided by | Result for PlantLibrary |
|---|---|---|
| Package rows or briefs | 301 open rows already carry reviewed done-whens and validation cells; rewriting them costs more than running them | Open rows run where they are. New work is one file per batch |
| Whole fast tier or touched tests only | The whole sets are small (section 1) | The gate runs the suite's whole machine-checkable set. No tiers by seconds, no generated tier list |
| Quarantine list or re-run alone | The PyApp has both kinds of red: known ones with an owner, and load-dependent ones once tests run in parallel | Both: a strict list for known reds, one re-run alone for a red under parallel load |
| One checkout or a worktree per batch | Seven repositories with one writer each already give six parallel lanes; a worktree would need its own `.venv`, `node_modules` or Gradle cache | No worktrees |
| Driver script or manual `/batch` | A superproject needs the suite push, the gitlink commit and the superproject push in order after every batch | The driver. It is the proven part of that kit: 78 steps in 3.4 days |
| The layout guide is "superseded" in the Conductor | That holds where briefs replaced the packages. PhotoViewer applied stage P1 and it took `STATE.md` from 1.5 MB to a page | Stage P1 is applied. Stage P2's tool is not waited for: the Conductor no longer plans it |

## 3. Each part: taken, adapted, or left out

| Part | Verdict | Why, with the figure |
|---|---|---|
| The gate: one command, binary, a JSON record | **Adapt**: one gate script in the superproject, one small settings file per suite (section 5) | It is what the self-commit and the driver rest on, and it replaces the closeout's generations, chunks and duration-history merges |
| A timeout per test | **Take** | A hung test ends after 60 s instead of at a chunk's limit ("exit 124 at 300 s" in closeouts) |
| The shared wait budget | Leave out | The waits are short already: mostly 3 s, the largest 20 s |
| Strict quarantine list | **Take**, per test runner | It makes the PyApp's gate binary while `PY1-B13` to `-B17` are open; a listed test proves nothing |
| One re-run alone for a red under load | **Take** for parallel runs | PhotoViewer ended with 16 unnoticed `flaky` lines; the re-run logs each case instead |
| Tiers by seconds, a generated tier list, an `always` list | Leave out | Whole sets of 2 to 17 minutes serial |
| Two tiers: machine and real | **Take** | The real tier is what needs the stack, the emulator, the desktop or the screen. It runs when a row names it, at a stage's close, and nightly |
| The nightly | **Adapt**: one scheduled run over all suites with the real tier | Today a cross-suite break is found only when a batch trips over it (`Q-C2-242`, `Q-C2-510`). The nightly answers "does it all still work together" every morning without a session |
| A worktree per batch, the landing script | Leave out | Section 2 |
| The slim `run-batch` in six sections | **Port** into the `-pl` fork | The present text is 413 lines read by every batch |
| `plan-batch`: line budgets, a validation cell that is commands only, batches of 3 to 5 rows | **Port** | 77 of 181 batch sessions ran one row |
| One file per batch and a queue file | **Take** for new work (section 4) | A finding becomes one file of 60 lines written by one short act, in place of a plan session that edits four large files |
| The validator agent | **Remove** `validate-real-stack` and `real-stack-validator` | It repeats the session's own run; subagents are 11.5 % of batch tokens |
| The closeout reviewer | Keep, once per batch, only for a diff in product source | As both kits do |
| Hand-written evidence | **Replace** by the gate's record and one journal file of at most 40 lines | The evidence pack of a real-screen walkthrough stays: its screenshots are the proof |
| The session commits on a green gate | **Take** (decision 2) | It ends "propose the commit" and the integration cycle |
| The driver | **Adapt** for seven repositories (section 6) | Section 2 |
| The model by risk | **Take**, through the row's own `model` cell (decision 8) | Every row already names a tier; all 278 sessions ran Opus 5.5 |
| Two kinds of question | **Take**, with a line drawn for validation cells (decision 7) | 432 rows in 56 hours |
| Layout stage P1 | **Take** in every active package | Section 4 |
| Layout stage P2 by the Conductor's tool | Not waited for | The Conductor replaced it by briefs |
| The script that settles owed proof | Leave out | The owed rows' cells are several legs each (a median of 1,393 characters: pytest, the design audit, searches). Nine re-verification batches remain, about 165 million tokens; a script for composite cells would cost as much to build and prove |
| The short instruction file, the bridge paragraph | **Take** (section 7) | 55,000 to 68,000 tokens at the first turn |
| The Conductor's unattended path, a bind | Not now | Its canary is not measured; `Q-C2-03` (a) already keeps PlantLibrary out of band |
| The machine lease and the backup window | Replaced | By the four resource locks, held by the driver |

**Two rules no kit names.**

1. **A version-only re-pin is a script's work.** Where a client takes a new design version and changes nothing but
   the synced files and the pin, the driver runs the sync and the client's gate and commits. A session is started
   only when the version brings a change the client has to build. Reason: 41 batch sessions and their plan acts in
   three days. And a design step is collected: one Configuration version per stage boundary, not one per finding.
2. **A row waits on a fact, not on a word.** A batch's `Requires:` line names batches and rows; the driver starts the
   batch when they are `done`. The words `gated` and `blocked` stay only for what waits on the operator or on a
   decision. Reason: nine rows today are `blocked` or `gated` although every batch and row they name is `done`
   (`PY-V1-CLIENT-01`, `PY-V1-TAGS-01`, `WD-DM1-PAGE-14` to `-16`, `WD-DM1-WRITE-06`, `WD-GP1-LIST-02`,
   `WD-GP1-SYNC-01`, `WD-V1-CI-01`); a plan session would be needed only to change the word (three of them also
   need their detail planned).

## 4. The package layout

**The target, for each of the 13 packages that hold work.**

```text
implementation/<Package>/
  SCOPE.md             one page: hard scope, the standing invariants, the gate line
  STATE.md             the page: Status, Running, Holds, Open blockers, Open questions, Pointers; 200 lines at most; rewritten
  QUEUE.md             the open batches of this package in run order, one line each
  batches/<KEY>.md     one file per batch planned from now on: goal, model, requires, its rows with done-when and validation, outcome
  decisions/<yyyy-mm>/<id>.md   one file per decision; local ids (DMD-nn, DM-DEC-nn, GP-DEC-nn) keep their names
  journal/             STATE_<yyyy-mm>.md (the old history, moved unchanged) and <date>_<slug>.md (one file per new entry)
  views/DECISIONS.md   generated, one line per decision, never an input
  BATCH_PLAN.md  TASK_CHECKLIST.md  TASK_CONTEXT.md    as they are: the home of the rows planned before the change
  planning/ proposal/ handovers/ validation/           unchanged
```

**Three rules carry it.**

1. **State is rewritten, history is appended as files.** No session appends a dated entry to `STATE.md` again. A
   batch's durable note is one journal file. A decision is one file found by its id.
2. **New work is one file.** A batch planned after the change is `batches/<KEY>.md` and one line in `QUEUE.md`. Its
   rows live in it, each with status in its heading (`## Row <ID> [todo]`). Nothing new is added to the three old
   files.
3. **Old work drains in place.** A batch that is open in the old files today runs from them, and its rows' status
   stays the checklist cell. When a package's last old row is `done`, its three files get one first line, "history",
   and are never read for work again. Nothing is migrated row by row.

**What is migrated, and how.** Only `STATE.md`, by a script with a separate checker, as the layout guide's sections
7.3 and 7.4 describe: decisions to files (the table form of the `Design_Migration_V1` packages with their `DMD-nn`
ids is a parameter), the continuation log to month files, every other section to one journal file, a page written by
hand from it. The checker compares lines and ids and must say `equal`.

| Package | `STATE.md` today | Migrate |
|---|---|---|
| PyApp `Design_Migration_V1` | 596 KB | first, as the canary |
| Dashboard `Design_Migration_V1` | 437 KB | yes |
| AndroidApp `Design_Migration_V1` | 392 KB | yes |
| AndroidApp `System_V1_Implementation` | 120 KB | yes |
| PyApp `Garden_Planner_V1` | 115 KB | yes |
| Server `System_V1_Implementation` | 107 KB | yes |
| SharedContracts `System_V1_Implementation` | 102 KB | yes |
| PyApp `System_V1_Implementation` | 82 KB | yes |
| Dashboard `System_V1_Implementation`, `Garden_Planner_V1` | 69 KB, 54 KB | yes |
| Workspace `System_V1_Implementation` | 44 KB | yes |
| Server and SharedContracts `Garden_Planner_V1` | 20 KB each | no: finished and nearly page-sized; the skills fall back |
| Workspace `System_Design_Architecture`, `System_Integration_MVP`, `System_Tooling` | — | no: closed history |

**The superproject has the same illness in two files, and the same cure.** The question register (1.14 MB, one row
per line) and the Phase C runbook's mirror of it are state and history in one file. After the veto sitting both are
closed as history. From then on the open questions are one short page, rewritten: a line per open question, deleted
when it is answered, the answer recorded as a decision file in the package it concerns.

**What reads the old shape and must change with it.** Workspace `scripts/check_contract_version_drift.py` reads dated
continuation entries of each `STATE.md` and must also read `journal/`. The static census
(`scripts/harness/check_batch_packages.py`) parses the three old files with the Conductor's parser; it keeps doing
that for the old rows, and the new batch files get a small check of their own (a fixed grammar: the header lines,
the row headings, a validation block per row). The package contract tests in PyApp and Server only require that the
files exist. The hygiene checker names files only in the declared roots (`planning`, `proposal`, `handovers`), so
the new folders need no exemption.

## 5. The gate, per suite

One script in the superproject, `scripts/gate/gate.py`, started from a suite's folder. It reads that suite's
settings file, runs every step even after a red one, prints at most 25 lines, writes its logs to the suite's `.tmp/`
and one JSON record, and ends with 0 (green), 1 (red) or 2 (could not run). `--record <KEY>` writes the batch's
record; `--real <names>` adds the named real-tier steps.

| Suite | Machine tier: every batch | Real tier: when a row names it, at a stage's close, nightly | Lock |
|---|---|---|---|
| Server | `ruff check`, `ruff format --check`, the whole pytest set without the `stack` marker, the OpenAPI export check, hygiene | `pytest -m stack`, the migration-drift check, the live compose check | `STACK` |
| SharedContracts | the schema and example validators, the generated-client drift check, pytest, the design Configuration's static checks, hygiene | — | — |
| PyApp | `ruff`, the whole pytest set offscreen in parallel processes pinned to the performance cores, a 60 s timeout per test, the quarantine list, the design audit, hygiene | the real-window tests, the stack integration tests, the walkthroughs under `gui-validation` | `DESKTOP`, `SCREEN`, `STACK` |
| Dashboard | `eslint`, the format check, `tsc -b`, `vitest run`, the mocked Playwright project, the design audit, hygiene | the live Playwright project on the seeded stack | `STACK` |
| AndroidApp | `lintDebug` over the modules, the JVM unit tests, `:app:assembleDebug`, the design audit, hygiene | the instrumented tests, the stack tests, the walkthroughs under `android-validation` | `EMULATOR`, `STACK` |
| Workspace | hygiene, the package checks, the link check over its own files | the cross-client walkthroughs under `verify-stack` | all four |
| Superproject | hygiene, harness parity, package newlines, the static census | — | — |

- **How many parallel processes** is measured per runner at 1, 4 and 8, and the highest count with an empty red set
  is taken. The PyApp's pytest runs twice as slow on the efficiency cores of this processor (`PYGP1-B17`), so its
  processes are pinned.
- **The quarantine** is one file per suite, one line per test: the test, a group named by cause, the owner row. For
  pytest a listed test is expected to fail, strictly. For vitest and Gradle the gate leaves the listed tests out and
  runs them once on their own to see that they still fail. A list is empty in every suite but the PyApp today.
- **A red under parallel load** is run once more alone. Green alone passes the gate and is logged in the record;
  three such cases of one test in 14 days put it on the list with an owner row.
- **The resource locks are not the gate's.** The driver takes them before it starts a step whose queue line names
  them (section 6). A gate run asked for a real-tier step without its lock ends with 2.
- **What no gate runs:** a walkthrough that needs the operator's eyes or ears (the Narrator listen, a sign-off on a
  gate report). Those stay operator steps, each named in the queue.

## 6. The driver, for a superproject with six suites

Ported from PhotoViewer's `drive.py` (1,121 lines, standard library, with its tests that play a stand-in for the
`claude` executable), with that kit's findings 1, 2, 6 and 7 built in from the start.

| Question | Answer |
|---|---|
| Where it lives | The superproject: `scripts/orchestrator/`. Its scratch: the superproject's `.tmp/orchestrator/` |
| The queue | One tracked file per suite, `implementation/QUEUE.md`. One line per step: status, id, kind, model, effort, locks, requires, note. A plan act adds the lines of the batches it creates in the same commit |
| Lanes | One per suite, side by side. A lane takes the first open line whose `requires` are `done` (in any suite) and whose locks are free. Inside a suite, one step at a time: the one-writer rule |
| Where a session starts | In the suite's folder, headless, on the model and effort of the queue line, with the template of the step's kind |
| The locks | `STACK`, `EMULATOR`, `DESKTOP`, `SCREEN`: files under the driver's scratch, taken before the step starts and released after its checks. A `SCREEN` step prints its start and its end for the operator and asks for nothing |
| The checks after a step, without a model | The session ended as a success. No question file. The suite's tree is clean and its `HEAD` moved. The step's rows are `done`, or held by a decision file of this step. The driver's own gate run ends with 0 |
| Then | `git push` of the suite's `main`; one superproject commit that moves that gitlink; at a lane's idle moment, and at least once a day, `git push` of `master` after checking each gitlink is on its remote. Never forced |
| A question | The lane stops at that step with status `waiting`; the other lanes go on. The operator answers with the driver's `answer` verb |
| A failed check | The same session is resumed once with one sentence. A second failure: status `failed`, that lane stops |
| Verbs | `run`, `status`, `ack`, `answer`, `pause`, `close <id> --at <sha>`, `nightly`, `dry-run` |
| What it never does | Reset, stash, clean, force-push, delete a branch; start a second writer in a suite; touch a volume or an image |
| What it also runs without a session | The version-only re-pin (section 3); the nightly |
| Permission mode | `auto`, as in PhotoViewer; the deny list of `.claude/settings.json` stays in force |

The clean-tree check needs the line-ending noise under `design/` gone first: each client's `.gitattributes` pins LF
for part of `design/` only, so 64 to 164 files show as modified with no content change. One small row per client
extends that block to every path the Kit's sync writes.

## 7. Skill and instruction changes

One set of edits, made once in the superproject and mirrored byte for byte into the suites, in one commit per
repository. The edits are ported from the kits' texts; no file is copied.

| File | Change |
|---|---|
| `run-batch` | The six sections of PhotoViewer's `2.0.0-pv`: locate, authority, preflight, implement and validate, close, report. It reads a batch from `batches/<KEY>.md` or, for an old batch, from the three files. The closeout is the gate. It commits by explicit path on a green gate and never pushes. It writes a journal file, never a `STATE.md` entry. It takes an in-scope choice and notes it; it writes the question file for an operator's choice and stops |
| `plan-batch` | Writes batch files and queue lines. A validation block is commands only. Budgets: 60 lines a batch file's head and rows, 40 lines a row's "how". A batch is a feature slice of 3 to 5 rows unless one row is the whole slice. `Requires:` names facts. Decision id minting reads `decisions/` |
| `real-stack-testing` | Kept. Its rule is the product's, not the process's |
| `validate-real-stack`, agent `real-stack-validator` | One first line: history, not used |
| `batch-closeout-reviewer` | One pass, only for a diff in product source, before the gate |
| `verify-stack`, `android-validation`, `gui-validation`, `sync-contracts` | Unchanged in what they do. They are the real tier's tools |
| Superproject `CLAUDE.md` | "Workflow" and "Session rules" rewritten for the gate, the self-commit, the driver, the locks and the model rule; one paragraph "Older wording" that says how every older prompt, row and anchor is read (the closeout in generations and chunks, `validate-real-stack`, "propose the commit", the test slot, "one fresh session per step", a `STATE.md` continuation entry, the question register). Target: 120 lines |
| Each suite's `CLAUDE.md` | The process text it repeats is removed; product rules, commands and the suite's parameters stay. Targets: PyApp 200 lines, the others 120 |
| `SCOPE.md` of each active package | One page: hard scope, the standing invariants, the gate line, the real-tier steps this package uses |
| `AGENTS.md`, `.codex/**` | Not touched: the Codex freeze stands |
| `scripts/harness/check_harness_parity.py` and its list | Follows the changed skill and agent set |

## 8. The expected effect, and how it is checked

Estimates. Each names the measured figure it starts from and the assumption made.

| Sink | Measured share of all tokens | Assumption | Expected |
|---|---|---|---|
| The orchestrator session | 6 % | replaced by the driver | −6 % |
| Planning sessions | 20 % | half remain: a finding becomes a batch file in the act that found it, batches are slices | −10 % |
| Design re-pins and design steps | 11 % | a quarter remain: version-only re-pins by script, one design step per stage | −8 % |
| Subagents | 8 % | half remain: no validator, a reviewer only for product diffs | −4 % |
| Instruction text in every turn | about 40 % of a turn's context | the process text shrinks by about 10,000 tokens a turn | −5 % |
| The closeout's ceremony in turns | not measured | — | not counted |
| **Together** | | | **about a third: from 31 to about 20 million tokens per finished batch** |

Not in tokens: no session has to watch the others; a paused program resumes with one command; the operator reads a
page of open questions in place of a register; "does everything work together" is answered every morning.

**The check.** A canary of five batches in the PyApp under the driver, then five across the other suites. The
driver's cost log gives tokens, turns and minutes per step. Targets: a median batch at or below today's 10.7 million
tokens and 16 minutes; no plan session for a single finding; no supervising session; a gate that ends green or red
with no reading by a model. A miss is a finding with its cause, not a reason for a new rule.

## 9. The operator's decisions

Each changes a rule that stands today, so each is recorded before a step relies on it: one decision entry in the
superproject (the session rules live there), cited by the changed texts.

| # | Decision | Recommendation |
|---|---|---|
| 1 | Does the process work come before the next product batch? | Yes, after the three finished batches are integrated and the veto list is closed. The tree is drained now, which every one of these steps needs, and about 75 batches are still to run. Estimated at two working days |
| 2 | May a batch session commit in its suite on a green gate without a confirmation, and may the driver push the suite, move the gitlink and push the superproject? | Yes. It replaces session rule 5's "never pushes" for driver steps and `run-batch`'s proposed commit |
| 3 | Does a script replace the orchestrator session, and do unattended sessions run in permission mode `auto`? | Yes to both; `bypassPermissions` is not used. The paused orchestrator's launcher already started its children in `auto` |
| 4 | Are `validate-real-stack`, the `real-stack-validator` agent, the closeout in generations and chunks, and hand-written evidence for machine-checked rows removed? | Yes. Real-screen evidence packs stay |
| 5 | May known reds be listed in a strict quarantine file, and a red under parallel load be re-run once alone? | Yes. A listed test proves nothing; a row that rests on one is not done |
| 6 | May a suite's tests run in parallel processes, and do the four locks become files the driver holds? | Yes. It replaces session rule 2's prose |
| 7 | Which questions may a session take on its recommendation? | Everything inside the row's scope, noted in the batch's journal file "for review", with no register row. It may read a validation cell where the cell is unclear, and may widen one by a decision file. It stops for: product behaviour, the user's data, security, a narrowed or deleted validation cell or done-when, a missed bound, money or publishing, deleting volumes or images. A question that repeats gets a standing answer |
| 8 | May a batch run on the model its rows name? | Yes: Opus 5.5 at high for risk H and M and for anything in sync, schema, auth or security; Sonnet 5.5 at high for risk L, documents and steps a script checks completely. Checked on the canary before it is the rule |
| 9 | The layout of section 4, with the local decision ids kept as file names | Yes |
| 10 | One design step per stage boundary, and version-only re-pins by script | Yes |
| 11 | A nightly run of all gates and the real tier, started by a scheduled task, with Docker Desktop left running | Yes, once the gates exist |
| 12 | Left out: tiers by seconds, worktrees, the owed-proof script, a Conductor bind | Confirm, or name the one to look at again |

## 10. How this was measured, and what was not looked at

- **Session figures:** the usage counters of every session record under the Claude Code project folders of this
  checkout, each model request counted once. Of each session only the first prompt line was read, to tell `/run-batch`
  from `/plan-batch` from other. The purpose of a batch session is a keyword match on its batch title.
- **Suite test times:** the duration histories the PyApp's and the Server's harness keep. No test was run. The
  Dashboard's and the AndroidApp's whole-set times were not measured; their batch sessions' medians (13 and 27
  minutes) bound them from above.
- **Not looked at:** the bodies of `gui-validation`, `android-validation`, `sync-contracts` and the design skills;
  the Playwright and Gradle timeout settings; how much of a session's first-turn context is the harness's own and
  how much is this repository's text (the 10,000-token saving of section 8 assumes about a third is ours); what the
  PyApp's test set does under parallel processes. The Claude Code executable the driver would start is the one the
  paused orchestrator's launcher used, the VS Code extension's bundle (2.1.346 on this machine today; the kit's
  driver asks for 2.1.278 or later); the npm one on the path (2.1.201) cannot run the current models (`Q-C2-07`).
- **The kits' own figures** are quoted from their proposals and were not re-measured.
- **What wins.** Where this file and a kit differ, this file states PlantLibrary's case and says why. Where this file
  and the repository's rules differ, the rules win until the decisions of section 9 are recorded.
