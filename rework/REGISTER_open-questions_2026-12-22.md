# Open questions for the operator

The one page that says what waits for the operator's answer, over all seven repositories. It holds only what is open: one
line per question, deleted when it is answered. Never a history, never longer than a page.

- **How a question gets here.** A session that meets a choice that is the operator's (superproject `CLAUDE.md`,
  "Questions") writes it to its suite's `.tmp/orchestrator/question.md`, repeats it in its report and stops. The driver
  (`scripts/orchestrator/`) adds the line here and removes it when the operator has answered with `drive.py answer`.
- **A line** holds the id, the question in one sentence, the options with the recommended one first, what waits on it, and
  the date it was asked. Ids go on from the closed register: the next one is `Q-C2-831`.
- **The answer** is recorded as a decision file, `decisions/<yyyy-mm>/<id>.md`, in the package it concerns; one that
  concerns several suites or the process goes into the Workspace's `System_V1_Implementation` package. Then the line here
  is deleted, in the same act.
- **A choice inside a row's scope is no question.** The session takes it and notes it "for review" in its batch's journal
  file.

| Id | Question | Options (recommended first) | What waits | Asked |
|---|---|---|---|---|
| `Q-C2-830` | May the test of the 100 ms save bound (GP-PERF-05) judge the median of 20 saves instead of the five just approved (Q-C2-829), because five turned out to be too few? | (a) recommended: yes, the median of 20 saves; the bound stays 100 ms and the disk flush stays in the measurement; (b) keep five: the gate then still goes red by chance, in about a third of the runs measured; (c) go back to one save and run the gate again whenever this test is its only red. | PyApp, `PYGP1-B21` | 2026-12-23 |

The operator's own acts, which are no questions, are step `A-3` of the continuation runbook. Every question and answer up
to 2026-12-22 is in `REGISTER_operator-questions_2026-10-13.md`, closed as history.
