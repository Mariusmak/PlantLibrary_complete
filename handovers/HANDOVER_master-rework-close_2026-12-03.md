# HANDOVER — master rework close (2026-12-03)

*File name `HANDOVER_<topic>_<YYYY-MM-DD>.md` in the `handovers` root, listed in that root's `INDEX.md` in the same
commit. Written in the Repo Hygiene Template Kit's continuation shape (kit `0.3.0`) by step `R-5` of
`rework/PROMPTS_master-rework-runbook_2026-10-13.md`, run as step `S1-4` of
`rework/PROMPTS_phase-c-runbook_2026-12-03.md`. It closes the master rework program and hands it to the Phase C
runbook. The continuation section, like a prompt, names no proof surface and no invocation: proof belongs to each
package row's `validation` cell under `run-batch`. The Phase C runbook's §L is the only status from here; this file is
the one-time map to it. The program's own hand-back, lane by lane, is `HANDOVER_master-rework-hand-back_2026-10-14.md`.*

## 1. What was done

| | |
|---|---|
| Session | `S1-4` = master rework `R-5`, Opus 5.5 · high, 2026-12-03; a headless child of the Phase C orchestrator (session 7aea785c) |
| Repositories touched | the superproject only: `phase-c: S1-4 - R-5, master rework closed` (the commit that adds this file) |
| Delivered | master runbook: §0 row "Closed", §1 final (measured at `ccab9e6`), §L `R-5` done and the three pointed GUI rows noted, §Q `Q-B6a-44` mirror done; register: `Q-B6a-44` Reading gains the `R-5` confirmation; Phase C runbook: §1 first row re-measured, §L `O-2` and `S1-4` done; `rework/INDEX.md`: the master and GUI runbook lines marked **history**; `CLAUDE.md`: the Workflow bullet "Programs" names the Phase C runbook, session rule 2 points to `Q-C2-04`; this file and its `handovers/INDEX.md` line (the hand-back HANDOVER's line reads closed) |
| Verified | superproject hygiene checker: `repo-hygiene: pass with holds — 0 violations, 3 held`; harness parity: `harness parity: pass — 7 repositories` (the checks `scripts/harness/README.md` names for a markdown and `CLAUDE.md` edit); both read before the commit |

The program in one view (each phase's commits of record are in the master runbook §L and the hand-back HANDOVER §1):

| Phase | Result | Commits of record |
|---|---|---|
| A, `R-0`…`R-3` | track opened, seventeen audits, registers merged, the runbook written | super `8702e0a`, `b5daba2`, `554a591`, `4678e35` |
| B, lanes B1–B5, B7–B9, K-1…K-4, C1 | skills, instructions, hygiene, packages, the Design Configuration, harness, onboarding alignment, garden planner, hand-back | boundaries `R-4.1`…`R-4.4` (last super at `R-4.4`, 2026-10-14) |
| B, lane B6 (GUI) | Phase B implemented in all three clients with mechanical checks only; rows `needs-reverify` | the GUI runbook's §L |
| Owed before `R-5` | `S1-1` PYDM1 plan touch 7 (PyApp `3c86371`; super `7034327`); `S1-2` Configuration 1.9.0 (SharedContracts `ab75033`; super `628ce39`); `S1-3` the owed small texts (Dashboard `8eec743`, PyApp `9f00ff4`, AndroidApp `29fc67e`, Server `4db88cd`, SharedContracts `4be9659`; super `ccab9e6`); `O-2` the operator's GitHub act | as listed |
| `R-5` | closed | this commit |

## 2. State at handover

- **Heads** (measured at `ccab9e6`, before this commit): superproject `master` clean, three commits ahead of
  `origin/master`, this commit the fourth. Suites all on `main`, clean, HEAD = gitlink: Workspace `07f0075` (level),
  Server `4db88cd` (+1), SharedContracts `4be9659` (+2), PyApp `9f00ff4` (+2), AndroidApp `29fc67e` (+1), Dashboard
  `8eec743` (+2). **Nothing is pushed by this step**: the pushes are the Phase C orchestrator's (Phase C runbook §2
  rule 4: each moved suite's `main` first, the superproject last after the gitlinks are on the remotes).
- **Checks** (master runbook §1, final): hygiene 0 violations in all seven (holds: superproject 3, Workspace 10);
  parity pass over seven; package newlines 0 mixed; package census 0 errors in 14 counted packages (189 batches,
  572 rows) under the Conductor parser at `ef40a50`.
- **Design.** Configuration 1.9.0 BINDING; the clients pin Kit 1.13.0 (Kit ref `v1.13.0`); `O-2` done on the
  operator's word in the orchestrator chat (session 7aea785c), 2026-12-03 ~14:25 UTC: "O-2 finished." — the
  `design-conformance` workflow is on in the three anchored clients with `DESIGN_KIT_REF` `v1.13.0` (`Q-B6a-44`).
  No session can see the GitHub settings from this machine (no `gh`); the record is the operator's word.
- **Tests.** From `R-5` the packages' `validation` cells govern. For this program `Q-C2-04` replaces the one test
  slot with the resource locks `STACK`, `EMULATOR`, `DESKTOP`, `SCREEN` (one holder each); `CLAUDE.md` session rule 2
  now points there.
- **GUI lane.** Dashboard WDM1 45 `needs-reverify` (`WDM1-B18`/`-B20` skeletons blocked on Server rows); PyApp PYDM1
  123 `needs-reverify`, `PYDM1-B45`…`B48` todo (after `R-5`, `Q-C2-02` (a)); AndroidApp ADM1 51 `needs-reverify`.
  Their re-verification is the Phase C runbook `S2-1`/`S2-2` (`Q-C2-01` (a)).
- **Questions.** No register row open; `Q-B6c-174`…`176` and `Q-C2-05`…`07` stand at (a), listed for veto (Phase C
  runbook §Q.1b).
- **Found and left.** The six suite guides still title their rule-2 parameter line "Rule 2 (one test slot)"; the
  superproject rule 2 now points to `Q-C2-04`. Left for each suite's next guide touch (not in this step's scope).

## 3. Open items

| Item | Owner | Blocked on |
|---|---|---|
| Push the five moved suites' `main`, then the superproject (four commits) | Phase C orchestrator | nothing |
| `S2-1a`/`b`/`c` — the re-verification plans (Dashboard, AndroidApp, PyApp) | Phase C orchestrator, one child per client | nothing (`Q-C2-01` (a)) |
| `S2-2` — the batch runs, `SV1-B00` first | Phase C orchestrator | the locks of `Q-C2-04` |
| The `design-conformance` checks the operator reports as red | Phase C orchestrator (analysis under way) | its result, a `Q-C2` row |
| Veto or confirm `Q-B6c-174`…`176`, `Q-C2-05`…`07` | operator (§O) | nothing |
| `O-3` (attended batches), `O-4` (security sign-offs), `O-5` (backlog), `O-6` (the bind, `Q-C2-03`) | operator | their batches or stage `S4` |
| Owed items 11, 15, 19 (master runbook §3b) | the next Conductor bind | `Q-C2-03` review at `S4` |
| The suite guides' "Rule 2 (one test slot)" lines | each suite's next guide touch | nothing |

## 4. Continuation — paste this into the next session

```text
Scope: continue the open program from rework/PROMPTS_phase-c-runbook_2026-12-03.md, §3.3 (stage S2): first the three re-verification plans S2-1a (Dashboard), S2-1b (AndroidApp), S2-1c (PyApp) from that section's block, in parallel; then the S2-2 batch runs in its order (SV1-B00 first), with stage S3 beside it as §3.4 says. Not here: the master rework runbook and the GUI runbook (history since R-5, never edited again); batch-package content (each package's TASK_CHECKLIST.md is its status).

Read first: this handover; the Phase C runbook §1, §2, §3.3, §3.4, §Q, §L; register rows Q-C2-01 (how the re-verification is planned) and Q-C2-04 (the operator's directives and the resource locks) in rework/REGISTER_operator-questions_2026-10-13.md; the superproject CLAUDE.md session rules.

Constraints: one writer per repository; a prompt never overrides a skill (plan-batch, run-batch, real-stack-testing say how and what counts as proof); a validation cell is never widened, narrowed or deleted; each step's suite commit first, then one superproject commit with the gitlink and the Phase C §L flip (non-batch steps only) after the hygiene checker reads zero violations; the bytes rule; questions never block (take (a), list it for veto); the Kits and the Conductor checkouts read-only; pushes by the orchestrator at every stage boundary and at least daily, never forced.

Done when: S2-1a/b/c read done in the Phase C runbook §L, each client package carries its re-pin and re-verification batches in plan order, and the S2-2 runs proceed with each batch's rows at the status its validation cells prove, as run-batch records it.

Commit line: phase-c: <step or batch key> - <what> (<Suite> <sha>)
```
