# Open questions for the operator

The one page that says what waits for the operator's answer, over all seven repositories. It holds only what is open: one
line per question, deleted when it is answered. Never a history, never longer than a page.

- **How a question gets here.** A session that meets a choice that is the operator's (superproject `CLAUDE.md`,
  "Questions") writes it to its suite's `.tmp/orchestrator/question.md`, repeats it in its report and stops. The driver
  (`scripts/orchestrator/`) adds the line here and removes it when the operator has answered with `drive.py answer`.
- **A line** holds the id, the question in one sentence, the options with the recommended one first, what waits on it, and
  the date it was asked. Ids go on from the closed register: the next one is `Q-C2-865`.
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
| `Q-C2-848` | Shall the server get a mail server? | (a) no: invitations and reset links are copied and sent by hand; (b) yes: name one, and a slice for it is planned | nothing: (a) is how the Administration is designed (`SY2-P61`); the weekly e-mail (`EA-20`, slice `E-SV15`) is not planned until (b) | 2026-12-25 |
| `Q-C2-849` | Shall a lost phone's copy be erased from afar (`R-A36`)? | (a) no: the phone is signed out and refused; (b) yes: a slice is planned; it also destroys changes that never reached the server | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-850` | Backups hold up to eleven full copies of the photos, by default on the same disk. Shall they keep fewer? | (a) leave it until `N6-S1` shows their size; (b) unchanged photos are kept once and linked, which `SV2-P34` then plans | nothing: (a) is how the Administration is designed (`SY2-P61`) | 2026-12-25 |
| `Q-C2-859` | Three points were taken inside your answers `EA-01` (c) and `EA-02` (b), by the design and not by you: the one-time code is asked at an administrator's ordinary sign-ins; ending the session at the sign-in service ends a session of the same person; acts on an administrator's account are refused until the right was ended (`D-2026-12-30-159` to `-161` of the Workspace's `System_V2_Implementation`). Do they stand? | (a) yes, as taken; (b) name the one that shall be otherwise | nothing: (a) is taken for review; `SV2-P70` and `SV2-P64` read them | 2026-12-30 |
| `Q-C2-860` | An update of a household's server builds the Server from a tag on the machine (`EA-55` (a)). Where does the web app's build come from? | (a) the plan act of `SV2-P82` settles it by a way that needs no publishing and no money, and asks only if there is none; (b) name a place: a release page or a registry, which is publishing | nothing today; the row of `SV2-P82` that the answer gates, and the last batches of `PY2-P83` and `SV2-P86` | 2026-12-30 |
| `Q-C2-864` | SUP-8: the PyApp's gate is red on one line of a list of known formatting hits, whose file ruff no longer reads since it moved into docs/archive/; may I take that line out and go on? | (a) recommended: take exactly the line docs/archive/packages/Archive_PreMVP/Improvements/Python_Client_Sync/scripts/run_next_batch.py out of PlantLibrary_PyApp/scripts/gate_known_format.txt, as the gate itself asks; commit, run the PyApp's gate once more, then go on with the superproject; a further line of a known list that is gone only because its file moved into docs/archive/ is taken out the sa | Super, `SUP-8` | 2026-12-31 |

The operator's own acts, which are no questions, are section 8 of the master runbook. Every question and answer up
to 2026-12-22 is in `REGISTER_operator-questions_2026-10-13.md`, closed as history.
