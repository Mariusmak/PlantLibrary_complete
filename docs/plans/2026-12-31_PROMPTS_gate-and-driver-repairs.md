# Prompts — repairs of the gate and the driver (2026-12-31)

Written by the orchestrating session. The findings page of the superproject (`implementation/FINDINGS.md`) holds more
than enough lines for a task, and no plan act takes them up here. One task, a line of the superproject's queue.

## Ledger

| Step | What | Status |
|---|---|---|
| `SUP-11` | the findings on the gate and the driver | done 2026-12-31 (this commit) |
| `SUP-12` | the driver's slot for gates, the 58 findings of plan acts that it dropped, the live run and the lock | done 2026-12-31 (this commit) but for point 2: the live run and the lock wait for their figures, the gate's code there is unchanged; no other lane had a live run while the step ran (`F-SUP-12-36`) |
| `SUP-13` | the live run gives the lock back, and the findings page of the superproject | done 2026-12-31 (this commit) |
| `SUP-14` | the contracts' trial: no red of its own making, no green run twice; a driver test that hangs | done 2026-12-31 (this commit) |
| `SUP-15` | the gate starts fewer processes, every test as before | done 2027-01-01 (this commit) |

## SUP-11 — the findings on the gate and the driver

```
Step SUP-11 (docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md). You work in G:\Programmierung\PlantLibrary on master, in this repository only. CLAUDE.md binds you. Other lanes work beside you: touch no file of a suite.

Read first: implementation/FINDINGS.md; scripts/orchestrator/README.md; the heads of scripts/gate/gate.py, scripts/orchestrator/machine_lock.py and scripts/orchestrator/findings.py.

Scope: every line of implementation/FINDINGS.md is repaired, or closed with its reason. In this order:
1. F-ADM1-P04-01: a gate that a session runs takes the machine's lock `heavy` before it knows what it will run, so a plan that changed only documents waited 38 minutes for another suite's live tests. The lock is for a gate that runs something heavy: one whose steps are all light for the change takes none and waits for none. The gate that the driver runs itself for such a step the same way. What counts as light is decided where the gate already decides it, in one place.
2. The quick gate and --real: a real step that ran no test is not reported or recorded as green (F-SV1-B21-01, F-SV1-B24-01), and a second --real adds to the first (F-SV2-B16-01, the same fault as in F-SV1-B24-01).
3. F-PY1-B41-02: the findings of a plan act's report reach the page.
4. The other lines, F-ADM1-B47-04 among them. F-PY1-B45-01 is a fault of the Kit, which is never patched from here: say how a call from our gates is kept from it, and where the Kit's owner finds it. F-WD1-B28-01: the page file is the operator's; do the driver's part, a look at the free memory before a real step, if it is small, else close it with the reason.

Constraints: a check gets no weaker: what was red stays red. The form of a gate record that suites have committed stays readable. No change of what a queue line, a STATE page or a report looks like. Every line you close leaves the page in the commit that repairs it. A running driver uses the old code until it is restarted: say in your report that a restart is needed.

Done when: implementation/FINDINGS.md holds no line that stood on it at your start, each repair has a test that fails without it, the README of the driver says what changed for whoever leads the work, and the row of SUP-11 in this file's ledger says done with the date.

Commit line: "gate and driver: <what>" for each repair or group of repairs; no push.
```

## SUP-12 — the driver's slot, the findings of plan acts that it dropped, and a live run that holds the lock

```
Step SUP-12 (docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md). You work in G:\Programmierung\PlantLibrary on master, in this repository only. CLAUDE.md binds you. Other lanes work beside you: read the suites, change no file there.

Read first: the report of SUP-11 (.tmp/orchestrator/runs/SUP-11_*.json); scripts/orchestrator/findings.py; scripts/orchestrator/README.md, the parts on findings and on the lock heavy; the head of scripts/gate/gate.py.

Scope:
1. F-SUP-11-01. The reports of 31 plan acts hold 58 well-formed findings (5 of P1, 21 of P2) that the driver dropped before SUP-11. List them with findings.block() over .tmp/orchestrator/runs/*-P*_*.json. Read each against the code, the rows and the pages as they stand today, the ones of P1 first: does it still hold, and does a row, a batch or a line of a findings page own it already? A finding that holds and that nobody owns goes into the Findings block of your report, under the suite that has to act, with its first id, its priority as it is right today and its place as it is today: the driver puts it on that suite's page. For every other one, one line in docs/evidence/2026-12-31_EVIDENCE_dropped-plan-findings.md with its reason: repaired by which commit, owned by which row, or no longer true and why. The page lists all 58, so that none is lost twice. Where a finding of P1 holds, say so first in the report.
2. The live step and the lock. The Dashboard's gate with --real live held the machine's lock heavy on 2026-12-31 from 06:53 for more than 25 minutes, with one browser worker and little load, while the contracts' trial and two gates waited. Measure what such a run needs (CPU and memory of its processes, over a few minutes of a run that another lane does anyway; start none for it). If it is light, the gate takes heavy for its machine tier and lets go of it before a real step that a suite's gate.toml names as light; the step keeps its own locks (STACK and the like). Nothing about what the step runs or what counts as red changes. The declaration in a suite's gate.toml is the suite's: name the line it needs in the Findings block. If the measuring says it is not light, leave the code and write down the figures.

3. The driver's own slot, do this first. drive.py has one slot for the gates of all suites but the PyApp (self.gates, HEAVY_SUITE). On 2026-12-31 at 07:22 the Dashboard's gate held it while it waited for the machine's lock heavy behind PhotoViewer; the gate of SharedContracts (SC2-B57, the critical path), which needs no heavy, and that of SUP-11 waited behind it for the whole time. Wanted: a gate that waits for the machine's lock keeps no other gate waiting that needs none, and at most as many gates run at once as today. The contracts' trial asks for heavy as soon as its suite's gate is green. With a test that fails without it.
4. The guard against stand-ins. PY1-B36 (PlantLibrary_PyApp a995b2f) took the last 16 stand-in classes out of the PyApp's tests; their lines still stand in scripts/harness/fake_classes_baseline.txt. Take out exactly the lines that the guard's full output calls gone, and no other.

Constraints: a check gets no weaker. No finding is closed because it is old or small; it is closed because it is repaired, owned or untrue. No queue line and no row is written by you. A running driver uses the old code until it is restarted: say in your report whether a restart is needed.

Done when: the evidence page lists the 58 with one outcome each and stands in docs/evidence/INDEX.md; those that hold are in your report's Findings block; the lock's part is repaired with a test that fails without it, or closed with its figures; the slot is repaired with its test and committed before you begin with the 58; the row of SUP-12 in this file's ledger says done with the date.

Commit line: "gate and driver: <what>" or "evidence: the dropped findings of plan acts"; no push.
```

## SUP-13 — the live run gives the lock back, and the findings page

```
Step SUP-13 (docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md). You work in G:\Programmierung\PlantLibrary on master, in this repository only. CLAUDE.md binds you. Other lanes work beside you: read the suites, change no file there.

Read first: implementation/FINDINGS.md; the report of SUP-12 (.tmp/orchestrator/runs/SUP-12_*.json); the head of scripts/gate/gate.py; scripts/orchestrator/README.md, the parts on the lock heavy and on the nightly.

Scope, in this order:
1. F-SUP-12-36, the live run and the lock. The figures are there: .tmp/sup12/live.csv and live2.csv, 186 samples of ten seconds on 2026-12-31, taken from single live runs of WGP1-B17: usually 1.2 cores (nine of ten samples under 2.5) and 1.6 GB (highest 3.5). The first sample after a start counts the start itself and is no load. That is light, so the gate gives heavy back before a real step that a suite names with heavy = false; .tmp/sup12/light_step.py makes that change with its test: read it, then use it or write it better. One thing it does not answer: garden-plan-perf.spec.ts measures times against budgets, and beside a heavy run of another project they may come out red with nothing wrong. Settle it so that no budget is widened and no spec runs less often: for instance the spec keeps the lock and the others do not, if the gate can say that simply; if not, say what the suite has to do. What the Dashboard's scripts/gate.toml needs goes into your Findings block.
2. The other lines of the page: F-SUP-12-28, -29, -30, -31, -35, and F-SUP-11-01, whose 58 findings docs/evidence/2026-12-31_EVIDENCE_dropped-plan-findings.md already lists. Each is repaired with a test that fails without the repair, or closed with its reason. F-SUP-12-27 is a fault of the Kit, which is never patched from here: say how this repository lives with it, and close it.

Constraints: a check gets no weaker, and what was red stays red. Memory is short while the operator uses the PC: no run with more than 4 processes while a Steam game runs. No queue line and no row is written by you. Say in your report whether the driver has to be restarted.

Done when: implementation/FINDINGS.md holds no line that stood on it at your start; each repair has its test; the README of the driver says what changed for whoever leads the work; the row of SUP-13 in this file's ledger says done with the date.

Commit line: "gate and driver: <what>" for each repair or group of repairs; no push.
```

## SUP-14 — the contracts' trial makes no red of its own and runs no green twice

```
Step SUP-14 (docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md). You work in G:\Programmierung\PlantLibrary on master, in this repository only. CLAUDE.md binds you. Other lanes work beside you: read the suites, change no file there.

Read first: scripts/orchestrator/consumers.py with its tests and scripts/orchestrator/consumers/; the output .tmp/orchestrator/runs/SC2-B63_1231-212903.consumers.txt with its .Dashboard.before.txt; implementation/FINDINGS.md; scripts/orchestrator/README.md, the part on the contracts' trial.

Scope, in this order:
1. The trial writes its own settings in the place of the clone's scripts/gate.toml and drops the suite's step lists there, `real` among them. Since WD1-B30 the Dashboard's tests/scripts/live-steps.test.ts reads that list, so it is red in every trial, before and after the step: each trial then pays a second run, and a real red of that file would not be seen. Wanted: a suite's own tests find in the clone what the suite committed, and the trial still runs its own checks and none of the suite's real steps.
2. A trial after a red runs every suite again, 1,523 seconds for SC2-B63 on 2026-12-31, though two of the three were green. A suite whose check was green for the same commit of the contracts, the same commit of its own and the same checks is proven: it is not run again, and the output says from which run its green is. If one of the three differs, it runs. A red is never carried over, and a suite that was red runs again whatever the commits are.
3. F-ORCH-1231-02 on the findings page: a test's rig ends its stand-ins and its thread before it clears its folder.

Constraints: a check gets no weaker, and what was red stays red. The suites are tried one after the other, as today (memory). No queue line and no row is written by you. At most 4 test processes while a Steam game runs. A running driver uses the old code until it is restarted: say in your report whether a restart is needed.

Done when: each of the three has a test that fails without its repair; the findings page holds no line that stood on it at your start; the README of the driver says what changed for whoever leads the work; the row of SUP-14 in this file's ledger says done with the date.

Commit line: "gate and driver: <what>" for each repair; no push.
```

## SUP-15 — the gate starts fewer processes, every test as before

```
Step SUP-15 (docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md). You work in G:\Programmierung\PlantLibrary on master, in this repository only. CLAUDE.md binds you. Other lanes work beside you: read the suites, change no file there.

Read first: implementation/FINDINGS.md; the report of PY1-B61 (.tmp/orchestrator/runs/PY1-B61_*.json) and PlantLibrary_PyApp/implementation/System_V1_Implementation/validation/PY1-B61_gate-time.md; scripts/gate/gate.py where it starts pytest, with its tests.

Scope, in this order:
1. F-SC2-B63-01 is what SUP-14 repaired (5d93e27): check it in the code and take the line off the page with that reason.
2. F-PY1-B61-01: the gate starts one process for each test file of the PyApp, and starting and ending them is a fifth of the test time. Files that do not import the window may share a process, in groups that the gate forms by itself; files that need a process of their own keep it (F-PY1-B61-06: 31 GUI files crash together). A file's result, its red tests, the rerun of a red alone and the quarantine read as before. If a red appears in a group, the file runs alone before it counts, as a red in the crowd does today, and the record says so. Where a suite has to name something for it, name the line in your Findings block.
3. Measure before and after with the same load as far as that is possible, and say what else ran.

Constraints: every test runs, once, and none is moved to the quarantine; a check gets no weaker, and what was red stays red. The form of a gate record that suites have committed stays readable. If grouping makes tests red that are green alone, those files stay alone, by a list with its reason; if fewer than half of the files can share, stop and close the finding with the figures. No queue line and no row is written by you. At most 4 test processes while a Steam game runs; keep 6 GB of memory free. Say in your report whether the driver has to be restarted.

Done when: the findings page holds no line that stood on it at your start; the change has tests that fail without it; the README of the gate or the driver says what changed; the row of SUP-15 in this file's ledger says done with the date.

Commit line: "gate and driver: <what>"; no push.
```
