---
name: run-batch
description: Execute one implementation batch from a batch package (batches/<KEY>.md, or for an older batch BATCH_PLAN.md + TASK_CHECKLIST.md + TASK_CONTEXT.md). Selects the next actionable batch or the one named in the argument, implements only its rows with their tests, runs each row's named validation and the suite's quick gate, updates row statuses, commits on a green gate, and prints a compact report. Use for "run the next batch", "execute PY1-B02", "continue the V1 implementation" in any suite.
user-invocable: true
argument-hint: "[suite-or-package-path] [batch-key]"
---

<!-- run-batch skill version: 2.2.0-pl (2026-12-24, master runbook step SUP-5: a capture set in git is sheet,
     manifest and verdict, §4.8, and `gui-reviewer` looks at it, §6.1). 2.1.0-pl (2026-12-24, SUP-3: the session
     runs the quick gate, the driver the one complete gate; the report ends with `Findings:`). 2.0.0-pl (2026-12-22) replaced the
     unversioned text of master rework step B1-1.
     Basis: the operator's answers Q-C2-817, -819, -820, -822 to -825
     (docs/archive/2026-10_master-rework/2026-10-13_REGISTER_operator-questions.md) and section 7 of
     docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md; written at step P-2 of
     docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md, ported from PhotoViewer's 2.0.0-pv.
     Removed: the closeout in generations and chunks with its cap and envelope, the validate-real-stack
     handoff, hand-written evidence for what a machine checks, the proposed commit and its JSON line,
     row delegation to subagents, the Telegram notice.
     Changed: the closeout is one command, the gate; the session commits on a green gate; a durable note
     is a journal file and a decision is a decision file; a batch may be one file.
     Section numbers other skills cite: 5 (route, do not duplicate) and 6 (the batch close). -->

Execute exactly one batch per invocation, then stop. Spend turns on the rows, not on the
process: narrow reads, direct edits, compact output.

## 1. Locate and select

1. **The package.** The argument's path. A suite's short name (`PyApp`, `Server`,
   `AndroidApp`, `Dashboard`, `SharedContracts`, `Workspace`) means
   `PlantLibrary_<Suite>/implementation/`. Without a path, take the package that holds the
   key; without a key, the package the first open line of `implementation/QUEUE.md` names.
   Still several candidates: list them and stop.
2. **The batch.** It is one of two forms; read only the parts named here, never a whole
   package file.
   - *New form:* `batches/<KEY>.md`, one file: the head, then one `## Row <ID> [<status>]`
     section per row (the grammar is `plan-batch` §4).
   - *Old form:* the section `## Batch <KEY>` in `BATCH_PLAN.md`, its rows' lines in
     `TASK_CHECKLIST.md`, their anchors in `TASK_CONTEXT.md`.
3. **Without a key:** the first open line of this package in `implementation/QUEUE.md`; in a
   suite without that file, the first batch in plan order that has an actionable row and
   whose `Requires:` is met. A named key still has to meet its `Requires:`.
4. **Actionable:** `todo`; `needs-reverify`; `blocked` when its recorded reason is verifiably
   gone. Never run a `gated` or `deferred` row: name the operator's act it waits for. Nothing
   actionable: say why, one line per batch, and stop.

## 2. Authority

- **Binding:** the superproject's and the suite's `CLAUDE.md`, and the package's `SCOPE.md`
  (hard scope, standing invariants, the gate line). A row's status, in its checklist cell or
  its `## Row` heading, is the only progress truth; a `(done)` heading follows its rows.
- A decision is opened by its file, `decisions/<yyyy-mm>/<id>.md`; in a package without
  `decisions/`, search `STATE.md` for the id. A recorded decision that allows a named
  deviation is a met requirement: cite its id, do not ask again.
- A prompt says what to work on and may narrow it; this skill says how. On a conflict the
  skill wins: one line in the report.
- **Older wording.** A row, anchor, batch head or prompt written before this version may ask
  for a closeout in generations or chunks, a closeout cap, `validate-real-stack`, a proposed
  commit, an evidence file for something a machine checks, an entry in `STATE.md`, or the
  complete gate from this session. Read
  each as this skill's equivalent (§4 to §6), as the superproject's `CLAUDE.md` "Older
  wording" says. Nothing is run or written in its old form.

## 3. Preflight

1. Old form: row and anchor agree on `skill` and `design_context`; a mismatch is fixed first.
2. **Requirements are facts:** a row that is `done`, a file that exists, a version that is
   pinned. One that is not there yet: the row keeps its status and leaves the batch, and the
   report names the fact. A row becomes `blocked` only for a wait the operator has to end:
   the exact missing thing in the row, one line under `STATE.md` `## Open blockers`.
3. **`skill`** is the only thing that activates a skill. `none` loads nothing, even when the
   row touches GUI files. `<skill>:<command>` loads that skill now and runs that command; a
   `+`-joined list goes in order. A row that names a skill command is not done unless the
   command ran. `real-stack-testing` means its rules for the tests you write.
4. **`design_context: required`** → the suite's `DESIGN.md`, once per session, and the design
   block of its `CLAUDE.md` (`design-gate` before the first edit of a rendered surface,
   `design-audit` on the touched paths after the last). `not-required` → do not read it.
5. A file outside the package that no row cites: look at the package's `CONTEXT_INDEX.md`
   first. What it lists under "do not read" stays closed; the few lines you need from it go
   into the report.
6. Track the rows as todos. Work them in risk order H → M → L.

## 4. Implement and validate

1. **Code and its tests together, in this session.** Follow `real-stack-testing` for any test
   that spans more than one module: the cheapest level that can observe the done-when, one
   test per behaviour. A row that changes a constructor, a protocol or a shared seam follows
   its "Protocol migration" first.
2. **Read narrowly, edit small.** Locate with Grep, read windows, expand only as needed. Edit
   with the Edit tool, which keeps a file's line endings. Formatters run on touched files only.
3. **Cheapest check first:** the suite's lint and format check on the touched files, then the
   row's validation as written. After a red: the failing test, then its file, then the
   command. A row whose validation did not run green is not done, and neither is a row that
   rests on a test the quarantine lists.
4. **An unclear validation** (a command that names a moved file, a cell that is prose) may be
   read by its plain purpose, and widened by a decision file. It is never narrowed or dropped
   without the operator (§5).
5. **A real-tier leg** (the stack, the emulator, the desktop, the screen) runs only when a row
   or the batch head names it, with its resource lock held, as the gate step `SCOPE.md` names
   or under the skill the row names. A skipped leg is not a pass.
6. **Foreground, always.** No command is detached or polled, and a turn never ends while one
   runs: a headless session's processes die with it. Give a long command a tool timeout above
   its length (the maximum is 3,600,000 ms).
7. Long output goes to a file under the suite's `.tmp/`; search it, quote at most 20 lines.
8. **What still gets written evidence:** a walkthrough on a real screen, device or stack (the
   pack its skill describes, `validation/<BATCH-KEY>_<slug>.md` with its capture set), and a
   row whose done-when is a measurement or a document (where the row says). Nothing else.
   - **A capture set in git is three things:** the contact sheet, the manifest with size and
     SHA-256 of each file, and the verdict in words (in the pack). The full files, pictures, UI
     dumps and logs, go to the evidence store, `$PLANTLIBRARY_EVIDENCE/<suite>/<row>-<yyyymmdd>-<nn>/`.
     What git holds today stays; no new full picture is committed, whatever an older row says.
   - The suite's capture command writes such a set (`--row <ROW-ID>`). Without one, or for pictures
     of a real window, device or stack: take them into `.tmp/capture/<ROW-ID>/`, then `python
     ../scripts/orchestrator/evidence.py file --row <ROW-ID> --from .tmp/capture/<ROW-ID> --out
     implementation/<Package>/validation/evidence --data <generated|fixture|seeded>`; its head is
     the form of the manifest, its `check <folder>` holds any set to it.
   - **Never a picture of the operator's data:** generated, fixture or seeded data only, never the
     operator's library, account, photos or desktop. Such a picture is not filed; say so in the report.

## 5. Route, and decide

1. **Only the selected rows.** Something else that is wrong is a finding: search the packages'
   rows first and name the row that owns it, else propose one in the report. Route it to the
   suite it belongs to; never duplicate it, never fix it in passing.
2. **A choice inside the rows' scope** is yours: take the option you would recommend and note
   it in the batch's journal file under "for review". It gets no question row.
3. **Stop before the commit** when the choice is the operator's: product behaviour; the user's
   data; security; a validation or a done-when narrowed or deleted; a missed bound; money or
   publishing; deleting a volume or an image. Look in `decisions/` for a standing answer
   first. Else write the question, its options and one recommendation to
   `.tmp/orchestrator/question.md` in the suite, repeat it in the report, leave the tree as it
   is and stop.

## 6. Close and report

1. **Review, once, and only when it can pay.** The diff touches product source (`SCOPE.md`
   names it) and this session can spawn agents: give `batch-closeout-reviewer` the batch key,
   each row's done-when, the touched paths and the scope file, and fix every confirmed
   finding. No second pass: the gate checks the fixes. If you cannot spawn one, read `git
   diff` against the same criteria yourself. A diff of documents, tests or package files only
   gets no reviewer.
   - **A batch that filed a capture set** has it looked at, once: give `gui-reviewer` the set's
     folder, the page contracts (`design/contracts/pages/<platform>/`), the suite and the batch key.
     A finding inside the batch's rows is fixed and its picture taken again; every other one
     becomes a line of the report's `Findings:`, numbered on. Its verdict goes into the pack in a
     few lines. If you cannot spawn one, look at the pictures yourself by the rules of
     `.claude/agents/gui-reviewer.md` in the superproject. An operator's sign-off it does not replace.
2. **Write the records first,** so that the gate reads the tree you commit, each file with its
   own line endings:
   - the rows' statuses, only this batch's lines. Partial work is `needs-reverify` with a
     short reason, never `done`. All rows resolved: ` (done)` on the old form's batch heading,
     or the `## Outcome` lines of the batch file; the batch's `QUEUE.md` line, if it has one,
     is the driver's;
   - when there is something durable to say (a reading for review, a deviation, a finding,
     deferred work), one journal file `journal/<date>_<batch-key in lower case>.md`, first
     line `# <date> — <title>`, at most 40 lines;
   - a decision made in this batch: a new `decisions/<yyyy-mm>/<id>.md`;
   - on the `STATE.md` page only the lines of `Running`, `Holds` and `Open blockers` this batch
     changes, never a dated entry. In a package without `journal/` and `decisions/` (not yet
     moved to this layout), one dated entry in `STATE.md` stands in for both.
3. **The gate is the whole closeout, in two parts.** After the rows' validations and the last
   edit, from the suite's folder: `python ../scripts/gate/gate.py --quick <BATCH-KEY>` (lint,
   format, hygiene, the design audit, the tests of what the batch changed and of the files its rows
   name). It must exit 0; an edit afterwards means running it again.
   - **The complete gate is the driver's.** It runs it once, at your commit, after this session has
     ended, writes the record `validation/<BATCH-KEY>_gate.json`, and brings a red one back into
     this session with its output. Do not run it as well.
   - **A real-tier step the batch names** is yours, since you hold its lock: add `--real <step>…
     --locks <LOCK>… --record <BATCH-KEY>` to the quick gate and commit that record.
   - **Without the driver** (no "Unattended" part in your prompt) nobody runs it after you: run
     `python ../scripts/gate/gate.py --record <BATCH-KEY>` in place of the quick gate.
   - A red this batch caused: fix it, run the quick gate again. The same for a red that the driver
     brings back: repair, quick gate, a new commit, the whole report again.
   - A red it did not cause: a finding. Do not repair it, weaken it or list it; the rows become
     `needs-reverify`, and the batch stops without a commit. A session of the driver also writes
     `.tmp/orchestrator/question.md`: the red, why it is not this batch's, the row that owns it,
     the act you recommend. Without that file the driver sees only a step without a commit.
   - The gate itself runs a red once more alone, passes a test that is green then and reports it as
     "red in the crowd, green alone". When it
     says that a test belongs on the quarantine list, add that one line with its owner row.
     Never list a test of your own batch to get to green.
   - Exit 2 is not a pass: say what was missing.
4. **Commit — yourself, on a green gate.** Stage by explicit path, never `git add -A`: the
   touched paths, this batch's records and the gate's record where you wrote one. Subject
   `<batch-key>: <batch title>`, body one line per row. Never amend, never push: pushing is the
   driver's or the operator's. No green gate, no commit.
5. **Report and stop.** Never roll into the next batch.

```text
Batch: <key + title>
Rows: <ID status, ...>
Changed: <paths, max 12; else "N files, see git show --stat">
Validation: <command: pass/fail, one line each>
Gate: <quick or complete: pass/fail, seconds, red in the crowd, quarantined tests, real-tier steps>
Review: <ran: n findings fixed / not needed>
Commit: <sha / none (reason)>
For review: <readings taken, each with its journal file; or none>
Needs you: <question or act, or none>
Notes: <max 5 bullets>
Findings:
F-<batch-key>-<nn> | <suite> | <P0-P3> | <one sentence> | <place>
```

A suite guide may add report lines of its own. On failure add `Failure: <one sentence>` and
`Next: <one concrete action>`; both stand above `Findings:`.

**`Findings:` is the last block.** A script reads it: one line per finding outside the batch's rows
that no row owns yet (§5.1), numbered from `01`; the suite that has to act (a short name of §1, or
`superproject`); P0 data loss or security, P1 a user is stopped or misled, P2 a defect with a way
round it, P3 the rest; no `|` inside a field; the place is `path:line`, a screen or a command. For
example `F-PY1-B31-01 | Server | P2 | The export drops a plant without a site. | app/export.py:88`.
Nothing found: `none` under it, or no block.
