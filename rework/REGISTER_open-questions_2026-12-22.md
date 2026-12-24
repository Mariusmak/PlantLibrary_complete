# Open questions for the operator

The one page that says what waits for the operator's answer, over all seven repositories. It holds only what is open: one
line per question, deleted when it is answered. Never a history, never longer than a page.

- **How a question gets here.** A session that meets a choice that is the operator's (superproject `CLAUDE.md`,
  "Questions") writes it to its suite's `.tmp/orchestrator/question.md`, repeats it in its report and stops. The driver
  (`scripts/orchestrator/`) adds the line here and removes it when the operator has answered with `drive.py answer`.
- **A line** holds the id, the question in one sentence, the options with the recommended one first, what waits on it, and
  the date it was asked. Ids go on from the closed register: the next one is `Q-C2-839`.
- **The answer** is recorded as a decision file, `decisions/<yyyy-mm>/<id>.md`, in the package it concerns; one that
  concerns several suites or the process goes into the Workspace's `System_V1_Implementation` package. Then the line here
  is deleted, in the same act.
- **A choice inside a row's scope is no question.** The session takes it and notes it "for review" in its batch's journal
  file.

| Id | Question | Options (recommended first) | What waits | Asked |
|---|---|---|---|---|
| `Q-C2-838` | How shall the gate prove GP-PERF-05, "a completed gesture is saved locally in ≤ 100 ms", when the disk alone sometimes takes 90 to 130 ms to confirm a save? | (a) recommended: the test times the app's own work and leaves out the wait for the disk; the 100 ms bound and the median of 20 saves stay, and the app does not change; (b) change the app so that a save no longer waits for the disk, and time the whole save: saves get faster for you too, but after a power cut or a Windows crash the last saves can be missing; (c) keep the test as it is, but take it o | PyApp, `PY1-P01` | 2026-12-24 |

The operator's own acts, which are no questions, are step `A-3` of the continuation runbook. Every question and answer up
to 2026-12-22 is in `REGISTER_operator-questions_2026-10-13.md`, closed as history.
