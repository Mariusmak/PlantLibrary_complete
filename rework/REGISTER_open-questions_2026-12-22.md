# Open questions for the operator

The one page that says what waits for the operator's answer, over all seven repositories. It holds only what is open: one
line per question, deleted when it is answered. Never a history, never longer than a page.

- **How a question gets here.** A session that meets a choice that is the operator's (superproject `CLAUDE.md`,
  "Questions") writes it to its suite's `.tmp/orchestrator/question.md`, repeats it in its report and stops. The driver
  (`scripts/orchestrator/`) adds the line here and removes it when the operator has answered with `drive.py answer`.
- **A line** holds the id, the question in one sentence, the options with the recommended one first, what waits on it, and
  the date it was asked. Ids go on from the closed register: the next one is `Q-C2-838`.
- **The answer** is recorded as a decision file, `decisions/<yyyy-mm>/<id>.md`, in the package it concerns; one that
  concerns several suites or the process goes into the Workspace's `System_V1_Implementation` package. Then the line here
  is deleted, in the same act.
- **A choice inside a row's scope is no question.** The session takes it and notes it "for review" in its batch's journal
  file.

| Id | Question | Options (recommended first) | What waits | Asked |
|---|---|---|---|---|
| `Q-C2-836` | PYDM1-B51 is committed at cee0c91 with a green gate, but the driver's gate on that commit was red on another known flaky test: how shall the step end? | (a) close PYDM1-B51 at cee0c91, and move the repair of both flakes to the front of the PyApp lane, before PYDM1-B52 (recommended); (b) let the driver run its gate once more on cee0c91 and repair the flakes later. | PyApp, `PYDM1-B51` | 2026-12-24 |
| `Q-C2-837` | Do you accept the AndroidApp's design migration on the report `implementation/Design_Migration_V1/validation/Final_Acceptance_Checklist.md`? | (a) not yet: ADM1-B45 repairs the points below, then the failed gates are read again and you are asked again (recommended); (b) accept with the named points open: the four main faults count as deviations you approve, and ADM1-B45 still runs; (c) accept. | AndroidApp, `ADM1-B23` | 2026-12-24 |

The operator's own acts, which are no questions, are step `A-3` of the continuation runbook. Every question and answer up
to 2026-12-22 is in `REGISTER_operator-questions_2026-10-13.md`, closed as history.
