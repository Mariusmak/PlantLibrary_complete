# Queue — the superproject

What this repository does next, in the order of the file: the driver's seventh lane (`scripts/orchestrator/README.md`).
It works like the queue of a suite; what differs stands here.

- **status**: `todo`; `done <sha>`, set by the driver; `skip`, set by the operator. What runs, waits or failed is shown by
  `NOW.md` at the top of this repository and by `python scripts/orchestrator/drive.py status`, never here.
- **id and kind**: `task`, `SUP-<n>`: one session in this folder, on `master`. `operator`, `SUP-O<nn>`: an act of the
  operator (`drive.py ack <ID>` when done). There are no batches here: this repository has no package.
- **note of a task**: `<PROMPTS file> "<heading>"`, then `; ` and a remark if there is one. The first fenced block under that
  heading is the prompt, whole; the heading may be cut before its dash. The step's row in the ledger of that file is the
  session's to write, in its last commit.
- **model**: Opus, high; a task changes the tools that every other session runs on.
- **locks**: those of the suites, and `ALONE`: the task starts when no other lane has a step, no lane starts one while it
  runs, and it may commit in the six suites. Without `ALONE` a task writes in this repository only.
- **requires**: ids of any suite; `<plan id>*` when that plan act and every line it wrote are done; `SUP-<n>` without a line
  here when its row in the ledger of the PROMPTS file begins with `done`.
- **Who writes**: a session of this repository or the operator adds a line, in a commit of its own while no step runs in this
  lane. No `|` in a note. Only the driver sets `done`.

The gate of a task is `scripts/gate.toml`: hygiene, the static guards, the tests of the gate, the driver and the layout
tools. The driver runs it at the task's last commit, then pushes.

| Status | Id | Kind | Model | Effort | Locks | Requires | Note |
|---|---|---|---|---|---|---|---|
| done 56202a7 | SUP-6 | task | opus | high | - | SUP-5 | rework/PROMPTS_master-runbook_2026-12-24.md "SUP-6"; restart the driver after it |
| done 0472252 | SUP-11 | task | opus | high | - | - | docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md "SUP-11"; restart the driver after it |
| done 7bcb03c | SUP-12 | task | opus | high | - | SUP-11 | docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md "SUP-12"; five of the dropped findings were P1, so it goes early; restart the driver after it |
| done 36545b5 | SUP-8 | task | opus | high | ALONE | SUP-5, SUP-6, PY1-P11* | docs/plans/2026-12-30_PROMPTS_master-runbook.md "SUP-8"; the flip, about three hours; the driver stays up and holds every lane |
| done 77e8a3a | SUP-10 | task | opus | high | ALONE | SV2-P70 | rework/PROMPTS_master-runbook_2026-12-30.md "SUP-10"; every line of the ecosystem V2 program into its queue, about twenty minutes; the driver stays up and holds every lane |
| done 0550f65 | SUP-13 | task | opus | high | - | SUP-12 | docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md "SUP-13"; the live run gives the lock back; restart the driver after it |
| done 867ffc4 | SUP-14 | task | opus | high | - | SUP-13 | docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md "SUP-14"; the contracts' trial makes no red of its own and runs no green twice; restart the driver after it |
| done c77d037 | SUP-15 | task | opus | high | - | SUP-14 | docs/plans/2026-12-31_PROMPTS_gate-and-driver-repairs.md "SUP-15"; the gate starts fewer processes, every test as before; restart the driver after it |
