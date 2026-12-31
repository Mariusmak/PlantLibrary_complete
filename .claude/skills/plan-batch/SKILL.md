---
name: plan-batch
description: Author or amend an implementation batch package (batches/<KEY>.md, STATE.md, decisions/, journal/; for older batches BATCH_PLAN.md, TASK_CHECKLIST.md, TASK_CONTEXT.md). Turns a proposal, audit finding, or feature request into sized, verifiable batch rows; enforces the batch-file form, the ID scheme, and dependency/evidence rules; drafts the plan, auto-resolves open choices by picking the recommended option, writes the batch files, and commits them without waiting for approval. Use for "plan a batch for X", "add rows for finding Y", "turn this proposal into batches", "create a new implementation package".
user-invocable: true
argument-hint: "[suite-or-package-path] [what to plan]"
---

<!-- plan-batch skill version: 2.2.0-pl (2026-12-24, master runbook step SUP-4: a share of the stack, no batch
     behind an operator's line, the findings page, §2 and §4). 2.1.0-pl (step SUP-3): no row on another row's leg,
     §3 and §7. 2.0.0-pl (2026-12-22) replaced 1.5.1-pl (2026-10-13, the Conductor's 1.5.1 with one item changed).
     Basis: the operator's answers Q-C2-817, -819, -822 to -825
     (docs/archive/2026-10_master-rework/2026-10-13_REGISTER_operator-questions.md) and sections 3, 4 and 7 of
     docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md; written at step P-2 of
     docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md, ported from PhotoViewer's 1.1.0-pv.
     Changed: a new batch is one file and one queue line; decisions and history are files, STATE.md is
     a page; a validation is commands only; line budgets; a batch is a feature slice; `Requires:` names
     facts; the model follows the rows' risk; the planning session commits its own act.
     Removed: the Codex half of a new row's model, the scope-cap item, the Telegram notice.
     Section numbers other files cite: 2 to 4 (authoring rules) and 7 (the self-review), by
     .claude/agents/batch-plan-auditor.md. -->

Produce batches that run-batch can execute unattended. Plan quality is measured by one thing:
can a fresh session complete each row from its batch file alone, and prove it with the named
validation?

## 1. Gather inputs (narrowly)

1. Locate the package as run-batch §1 does. If none exists, this is a new package: §6.
2. Read the `STATE.md` page (status, holds, blockers, questions). Open a decision by its file,
   `decisions/<yyyy-mm>/<id>.md`; search `journal/` only for history. In a package without
   those folders, search `STATE.md` for the id or the entry, never read it whole. Read only
   the sections of the proposal and authority documents the request touches: section map
   first, then bounded windows.
3. List the existing batch keys and row IDs in all three places (`batches/`, `BATCH_PLAN.md`,
   `TASK_CHECKLIST.md`), so that new ones extend the sequences without collision.

## 2. First-principles gate — before drafting anything

1. **Already covered?** Search the rows of the affected packages. If another package owns the
   concern, route it there; never duplicate a row.
2. **Actually needed?** Planning documents written by earlier AI sessions are draft input, not
   requirements: challenge inherited scope, "binding" labels and deferral reasons unless they
   record an operator decision. Recommend dropping low-value work, and say so in the draft.
3. **Right size?** A batch costs one session, one gate run and one commit whatever it holds, so
   it is a **feature slice of 3 to 5 rows**; one row alone only when it is the whole slice.
   Every batch completes in one run-batch invocation; split what does not fit. If the request
   needs more than about 3 batches, write the skeleton and detail only the first ones: plans
   written far ahead of reality rot.
4. **A finding is one short act:** one batch file of at most 60 lines (§4), or one more row in a
   batch that is still open, never a round of planning. **The page `implementation/FINDINGS.md`**
   collects what batches found and no row owns. An act that is asked for it gives every line there
   a row, or closes it with a reason in the journal file, and takes the line off the page in the
   same commit; the driver counts what is left.
5. **Not a batch:** a re-pin that changes nothing but synced files and the pin (a script does
   it; until the driver exists it is one row beside other work); a package's own bookkeeping
   (a journal file). **Design findings are collected:** one Design Configuration version per
   stage boundary, planned as one batch, not one version per finding.
6. **Out-of-band fixes swept?** List the commits since the last planning act that carry a
   decision id but no row, and write the row for each, `done`, with the decision as baseline.

## 3. Row authoring rules

- **ID**: `<SUITE>-<PROGRAM>-<AREA>-NN`, e.g. `PY-V1-UX-03`. Continue existing sequences;
  never reuse or renumber.
- **status**: `todo` | `needs-reverify` | `gated` | `blocked` | `deferred` | `done`. A new row
  is `todo`. `gated` and `blocked` are only for a wait the operator or a decision ends, with
  the reason in the row; a wait for other work is the batch's `Requires:`.
- **skill**: `none` unless the row genuinely executes a skill (`impeccable:audit`,
  `verify-stack:walkthrough`, `real-stack-testing`, …); a `+`-joined list runs in order.
  Skills are activated by rows, never ambiently.
- **design_context**: `required` when the row's *action* creates, changes or evaluates a
  rendered surface, else `not-required`. Decide from the action, not from file paths.
- **baseline**: what the row traces to — a gap ID, a decision ID, a deferral, a proposal
  section, or `GAP(<short>)`. A row that traces to nothing is scope creep: cut it or record
  the decision first. A premise that states a current-repo fact (a digest, a version, a file's
  existence or content) is verified against the tree now and cited, `cites: <path>`; a row
  whose premise cannot be verified is not written.
- **risk**: H/M/L. It decides the batch's model (§4).
- **task**: imperative, self-contained, one session of work together with its batch.
- **done when**: an observable end state a reviewer could verify, not a restatement of the
  task. **One leg, one row:** when it hangs on a leg that another row owns (its walkthrough, its
  run on the stack, a device or the screen), it is not planned as a row. It becomes a line of
  the owning row's done-when, which that row's leg then also has to show.
- **validation**: **commands only**, one per line, each runnable as written from the suite's
  folder: normally one test command over the row's own test files. No prose, no gate, no whole
  suite: the gate runs once per batch anyway. A row that changes no code names the artifact it
  writes instead, `artifact: <path>`. **"tests" or "review" is not a validation: the row is
  rejected.**
  - The validation must **execute the code the row changes**. A row whose validation can pass
    while its production code is broken is rejected, most often because the test replaces the
    layer under test with a stand-in. Substitution is allowed only at process boundaries
    (subprocesses, third-party HTTP, clock, randomness). For a rendered surface or a behaviour
    across modules, name `real-stack-testing` in `skill` and observe the real behaviour end to
    end.
  - Never rest a row on a test the suite's quarantine lists: it proves nothing.
  - A leg that needs the stack, the emulator, the desktop or the screen is a real-tier step or
    a walkthrough skill: the batch head names it, with its lock.

## 4. The batch file

One batch is one file, `implementation/<Package>/batches/<KEY>.md`. The form is fixed: a
script reads the head, the row headings and the validation blocks.

````markdown
# Batch <KEY> — <title>

**Goal:** <one or two sentences: the outcome a user or the system sees>
**Requires:** <facts: `<row ID>` or `<batch KEY>` done, `<path>` exists, `<thing>` at `<version>`; or none>
**Model:** <opus | sonnet>
**Locks:** <none, or of STACK EMULATOR DESKTOP SCREEN; STACK-R in place of STACK for a share, see below>
**Real tier:** <none, or the gate steps this batch adds>
**Notes:** <known failure modes; what belongs to another package; or none>

## Row <ID> [todo]

`skill: <…>` · `design_context: <…>` · `risk: <…>` · `baseline: <…>`

**Files:** <the paths this row may touch>
**Task:** <…>
**Done when:** <…>
**Validation:**

```text
<command>
```

**How:** <key files and symbols, steps, environment, output format>

## Outcome

<empty until the batch closes: the commit, and one line per row that did not end `done`>
````

- **Budgets:** head and rows without their **How** at most 60 lines; one **How** at most 40.
  A blank line counts in neither.
  Cite a planning file by path and section instead of repeating it; summarise only what the
  executor cannot or must not read (for example an MVP-era document).
- **Requires** names facts the driver can check, never "design stable" and never a word that a
  later plan act has to change.
- **Model** follows the rows: `opus` when any row is risk H or M or touches sync, schema, auth
  or security; `sonnet` when every row is risk L, documents, or work a script checks
  completely. Both run at high effort. The names resolve in the superproject's `CLAUDE.md`,
  session rule 1.
- **Locks:** `STACK-R` only when every spec of the batch makes a garden of its own and nothing in it
  restarts, migrates or seeds the stack: others use it at the same moment. In doubt `STACK`.
- **No batch waits for the operator.** An act only they can do is a line of its own (`-O`); what needs
  it is one row, which stays open with a decision file marked `[sign-off]`, and the driver queues
  the batch's next run behind that line.
- Standing invariants and the gate live once in the package's `SCOPE.md`, never per row.
- **The queue.** Each new batch gets one line in the suite's `implementation/QUEUE.md`, in the
  form that file's head gives (status, id, kind, model, effort, locks, requires, note), in run
  order, in the same commit. A suite without that file has no queue yet: the batch's place is
  its `Requires:`.

**The old form.** Batches planned before 2026-12-22 stay in `BATCH_PLAN.md`,
`TASK_CHECKLIST.md` and `TASK_CONTEXT.md` until they are done. Nothing new is added to these
three files. An amendment of an open row changes that row's cells or its anchor and nothing
else: 15 cells per line (`ID | status | skill | design_context | baseline_id | area | file(s) |
task | context | requirements | done-when | validation | risk | effort | model`), the anchor's
first line repeating `skill` and `design_context`, the `model` cell one of `opus/sol`,
`sonnet/terra`, `haiku/luna`. The Conductor's parser still reads them.

## 5. Write the plan — no approval gate

1. Present the draft compactly in the report: the batches, a table of rows (ID, task in one
   line, validation, risk), what is dropped or routed elsewhere, and any inherited constraint
   discarded. This is a record, not a prompt.
2. An open choice of the plan (size, order, split, scope trim) is yours: take the option you
   recommend and give its reason in one line. An operator's choice (product behaviour, the
   user's data, security, a validation or done-when narrowed or deleted, money or publishing)
   is never taken: the row it concerns is `gated`, and the question goes into the report with
   its options and one recommendation. If the whole act hangs on it, or the target itself is
   ambiguous, write it to `.tmp/orchestrator/question.md` in the suite and stop (§8, blocked).
3. Run the §7 self-review. If this session can spawn agents, a plan of more than one batch also
   goes to the read-only `batch-plan-auditor` with the package path, and every item it fails
   is a §7 failure. Fix the draft and review again before writing.
4. Write in one pass: the batch files, their queue lines, and one journal file per planning act
   `journal/<date>_plan-<slug>.md` (first line `# <date> — plan amendment (<short>, no code
   run)`, then what, why, authority, at most 40 lines); a decision file for what was decided.
   Never append to `STATE.md`; change its lines only where they became false. In a package
   without `journal/` (not yet moved to this layout), one dated entry in `STATE.md` stands in.
   A new file in a declared deliverable root (`planning/`, `proposal/`, `handovers/`) follows
   the repository-hygiene block of the suite's `CLAUDE.md`: name, date, `INDEX.md` line.
5. Never edit a `done` row's meaning: a new row supersedes it.
6. **Decision ids.** A `D-<date>-<nn>` is minted by the superproject's session rule on decision
   ids: list `decisions/<yyyy-mm>/D-<date>-*.md` of the packages and the
   `hygiene/HYGIENE_DECISIONS.md` files over every repository, branch and worktree, and take
   the next number. A package with its own sequence (`DMD-nn`, `DM-DEC-nn`, `GP-DEC-nn`)
   continues that one: list `decisions/*/` of the package, or search its `STATE.md` where it
   has no such folder.
7. **Commit the act yourself**, by explicit path, when the self-review passes and the
   suite's hygiene check has no violation; subject `<batch-key>: planned - <short>`, or
   `plan: <package> - <short>` for several. Never push.

## 6. Scaffolding a new package

File set under `<suite>/implementation/<Package_Name>/`:

```text
README.md          purpose, authority chain, how to run (points at run-batch)
SCOPE.md           one page: hard scope, standing invariants, the gate line, the real-tier steps
CONTEXT_INDEX.md   what a session may read, and what it must not
STATE.md           a page of six sections (Status, Running, Holds, Open blockers, Open questions,
                   Pointers), at most 200 lines, rewritten, never appended
batches/<KEY>.md   one file per batch (§4)
decisions/<yyyy-mm>/<id>.md   one file per decision, first line `# <id> — <title>`
journal/<date>_<slug>.md      one file per dated note
views/             generated lists, never an input
proposal/ planning/ handovers/   dated deliverables, each with its INDEX.md
validation/        the gate's records, and the evidence packs of real-screen walkthroughs
```

Its record prefix goes into `[records]` of the suite's `scripts/gate.toml`, and its deliverable
roots into the hygiene declaration (`hygiene/CONSUMED_HYGIENE.md`, with a decision entry). The
procedure lives in run-batch: no `DRIVER_SCRIPT.md` and no `_ACT_STATE.md`.

## 7. Self-review before writing

- [ ] Every row completable by a fresh session from its batch file alone
- [ ] Every validation is commands only, runnable as written, or one `artifact:` path
- [ ] Every validation executes the row's real production code: no row can pass while the code
      it changes is broken (`real-stack-testing`), and none rests on a quarantined test
- [ ] No row's done-when hangs on a leg that another row owns: it is a line of that row's done-when
- [ ] Every `Requires:` names facts; no cycle; `gated` and `blocked` only for the operator's waits
- [ ] Every row traces to a baseline; no untraceable scope
- [ ] The batch file has the §4 form: every head line, every row heading, one validation block a
      row; an amended old row keeps its 15 cells and agrees with its anchor
- [ ] Budgets held: 60 lines head and rows, 40 lines a **How**, blank lines not counted; a batch is a slice, not a fragment
- [ ] The model follows the rows' risk; a lock is named for every real-tier step
- [ ] IDs collision-free over `batches/`, `BATCH_PLAN.md` and `TASK_CHECKLIST.md`
- [ ] Findings for other packages routed, not duplicated
- [ ] Every stated premise verified against the current tree, with its `cites:` target; no
      `cites:` target under `implementation/*/validation/`, which no test may read
- [ ] `STATE.md` at most 200 lines where it is a page; every new decision id has its file
- [ ] The operator's choices are `gated`, never silently decided
- [ ] No queue line, prompt or runbook entry names a proof beyond the row's validation; widen
      the validation instead

## 8. Report at every handoff

```text
Plan batch: <package path, or unresolved target>
Status: <completed | blocked | stopped>
Summary: <what was drafted, written, concluded, or prevented>
Commit: <sha / none (reason)>
Needs you: <question or act, or none>
```
