# Prompts — repairs of the gate and the driver (2026-12-31)

Written by the orchestrating session. The findings page of the superproject (`implementation/FINDINGS.md`) holds more
than enough lines for a task, and no plan act takes them up here. One task, a line of the superproject's queue.

## Ledger

| Step | What | Status |
|---|---|---|
| `SUP-11` | the findings on the gate and the driver | done 2026-12-31 (this commit) |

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
