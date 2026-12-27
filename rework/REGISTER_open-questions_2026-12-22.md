# Open questions for the operator

The one page that says what waits for the operator's answer, over all seven repositories. It holds only what is open: one
line per question, deleted when it is answered. Never a history, never longer than a page.

- **How a question gets here.** A session that meets a choice that is the operator's (superproject `CLAUDE.md`,
  "Questions") writes it to its suite's `.tmp/orchestrator/question.md`, repeats it in its report and stops. The driver
  (`scripts/orchestrator/`) adds the line here and removes it when the operator has answered with `drive.py answer`.
- **A line** holds the id, the question in one sentence, the options with the recommended one first, what waits on it, and
  the date it was asked. Ids go on from the closed register: the next one is `Q-C2-854`.
- **The answer** is recorded as a decision file, `decisions/<yyyy-mm>/<id>.md`, in the package it concerns; one that
  concerns several suites or the process goes into the Workspace's `System_V1_Implementation` package. Then the line here
  is deleted, in the same act.
- **A choice inside a row's scope is no question.** The session takes it and notes it "for review" in its batch's journal
  file.

| Id | Question | Options (recommended first) | What waits | Asked |
|---|---|---|---|---|
| `Q-C2-840` | "Re-enrich" can send plant text to an AI service when AI gap fill is on, and the button does not say so (`PYDM1-B55`): what should it do? | (a) the button names it and asks once per library, off by default as now; (b) leave it as it is | nothing: (a) is taken for review (master runbook, `R-20`) | 2026-12-24 |
| `Q-C2-841` | Does ticking "Water" on the phone record a watering (`AN1-B16`; `ADM1-B45` left the tick out)? | (a) yes, a watering event with undo; (b) no, the tick only closes the task | nothing: (a) is taken for review (master runbook, `R-21`) | 2026-12-24 |
| `Q-C2-845` | Files of deleted photos: the Server never removes one from its store today. Shall they go 30 days after the deletion (`R-A28`)? | (a) keep the switch off until the page Storage shows how much waits; (b) switch it on when `FA-S5` is built | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-846` | May a page or a command remove an existing account, or end the 30 days of a removal early (`R-A30`, `R-A32`)? | (a) no: existing accounts stay protected and every removal waits; you can take the protection off one account on the machine; (b) name the account, or order a command that ends the waiting time | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-847` | Shall anybody be able to register (mode `open`), or strangers reach the server (`R-A29`, `R-A46`)? | (a) no: by invitation, for people you know; (b) yes: what a public service needs is planned first (heading 13.2 of the Administration's design) | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-848` | Shall the server get a mail server? | (a) no: invitations and reset links are copied and sent by hand; (b) yes: name one, and a slice for it is planned | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-849` | Shall a lost phone's copy be erased from afar (`R-A36`)? | (a) no: the phone is signed out and refused; (b) yes: a slice is planned; it also destroys changes that never reached the server | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-850` | Backups hold up to eleven full copies of the photos, by default on the same disk. Shall they keep fewer? | (a) leave it until `N6-S1` shows their size; (b) unchanged photos are kept once and linked, which `SV2-P34` then plans | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-853` | AN1-B30 is built and its own tests are green, but the gate's full device run was red twice because the emulator stopped drawing after about 13 minutes: may that run take longer and repeat once after such a stop? | (a) recommended: yes, as D-2026-12-27-12 proposes: limit 1800 s for `instrumented` and `stack` in scripts/gate.toml, and scripts/run_headless_tests.ps1 repeats the red classes once on a fresh emulator also after a frame that did not come for more than 10 s; this session then makes both changes, runs the gate and commits; (b) accept the green runs in parts as the proof: this session closes the five | AndroidApp, `AN1-B30` | 2026-12-27 |

The operator's own acts, which are no questions, are section 8 of the master runbook. Every question and answer up
to 2026-12-22 is in `REGISTER_operator-questions_2026-10-13.md`, closed as history.
