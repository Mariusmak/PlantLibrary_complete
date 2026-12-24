# Open questions for the operator

The one page that says what waits for the operator's answer, over all seven repositories. It holds only what is open: one
line per question, deleted when it is answered. Never a history, never longer than a page.

- **How a question gets here.** A session that meets a choice that is the operator's (superproject `CLAUDE.md`,
  "Questions") writes it to its suite's `.tmp/orchestrator/question.md`, repeats it in its report and stops. The driver
  (`scripts/orchestrator/`) adds the line here and removes it when the operator has answered with `drive.py answer`.
- **A line** holds the id, the question in one sentence, the options with the recommended one first, what waits on it, and
  the date it was asked. Ids go on from the closed register: the next one is `Q-C2-845`.
- **The answer** is recorded as a decision file, `decisions/<yyyy-mm>/<id>.md`, in the package it concerns; one that
  concerns several suites or the process goes into the Workspace's `System_V1_Implementation` package. Then the line here
  is deleted, in the same act.
- **A choice inside a row's scope is no question.** The session takes it and notes it "for review" in its batch's journal
  file.

| Id | Question | Options (recommended first) | What waits | Asked |
|---|---|---|---|---|
| `Q-C2-840` | "Re-enrich" can send plant text to an AI service when AI gap fill is on, and the button does not say so (`PYDM1-B55`): what should it do? | (a) the button names it and asks once per library, off by default as now; (b) leave it as it is | nothing: (a) is taken for review (master runbook, `R-20`) | 2026-12-24 |
| `Q-C2-841` | Does ticking "Water" on the phone record a watering (`AN1-B16`; `ADM1-B45` left the tick out)? | (a) yes, a watering event with undo; (b) no, the tick only closes the task | nothing: (a) is taken for review (master runbook, `R-21`) | 2026-12-24 |
| `Q-C2-844` | May WD1-B24 also add the new required field `has_more` to the Dashboard's three sync fixtures, so that its gate can be green and it can commit? | (a) recommended: yes, this session adds `has_more: false` in the three places, runs the quick gate with `live` and `live-build` once more and commits on green; (b) no, a plan act gives the adoption of contract 1.10.0 a row of its own first, and WD1-B24 is queued again behind it. | Dashboard, `WD1-B24` | 2026-12-24 |

The operator's own acts, which are no questions, are section 8 of the master runbook. Every question and answer up
to 2026-12-22 is in `REGISTER_operator-questions_2026-10-13.md`, closed as history.
