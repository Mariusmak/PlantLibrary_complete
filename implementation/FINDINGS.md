# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-SV1-B21-01 | superproject | P3 | With --quick, a real-tier step that selects no test is reported as PASS and recorded as green, so a record can name a tier that never ran. | python ../scripts/gate/gate.py --quick SV1-B21 --real stack compose --locks STACK --record SV1-B21
- F-SV1-B24-01 | superproject | P2 | The quick gate passes a real step that the batch names without running a test ("no test touches the change"), and a second --real silently replaces the first, so a record can show a live check that never ran. | scripts/gate/gate.py:674
- F-WD1-B28-01 | superproject | P2 | This machine runs out of virtual memory while several lanes work: Windows enlarges the page file and refuses memory meanwhile, which turns live runs red; a larger fixed page file is the operator's act, a look at the free memory before a real step the driver's. | System log, Application Popup 26, 2026-12-24 19:25:39
- F-ADM1-B47-04 | superproject | P3 | The skill android-validation still speaks of the suite's capture command as something to come ("once it has one"); it exists now as scripts/capture/capture.py. | .claude/skills/android-validation/SKILL.md
- F-PY1-B41-02 | superproject | P2 | The findings of a plan act's report are dropped without a word: the pattern for a finding's id takes a batch or a task, not PY1-P53. | scripts/orchestrator/findings.py:36
- F-PY1-B45-01 | superproject | P3 | The Kit's design audit takes --paths as a list with commas; with blanks between the files it measures the first one only and still reports green (Kit 1.13.1 and 1.19.0; an argument it does not know should end it; from F-PY1-B44-05). | Design_Template_Kit anchoring-kit/checks/run-all.mjs:264
- F-SV2-B16-01 | superproject | P3 | The gate keeps only the last `--real` when the flag is given twice, so `--real stack --real household` leaves out the stack step without a warning and can still end green. | scripts/gate/gate.py:931
- F-ADM1-P04-01 | superproject | P2 | A quick gate that a session runs takes the machine's lock `heavy` before it knows its steps, so a plan act that changed only documents waited 38 minutes for another suite's live tests. | scripts/gate/gate.py, machine_turn; ADM1-P04, 2026-12-31 00:19 to 00:57
- F-SC2-B11-04 | superproject | P3 | The sync-contracts skill names the manifest's direct per-target commands as a fallback; for Python and Kotlin the bare command would now bring administrative operations into the client. | .claude/skills/sync-contracts/SKILL.md:25
- F-SV2-B30-01 | superproject | P3 | The gate takes only the last `--real` when it is given twice, so `--real stack --real household`, as this batch's head writes it, runs household alone and still ends green. | scripts/gate/gate.py, argument --real
- F-SV2-B30-02 | superproject | P2 | The step household can take the machine from 6.7 GB free to 1.8 GB while other lanes work, and nothing checks free memory before it starts. | scripts/gate/gate.py, step household
- F-AN2-B10-01 | superproject | P2 | The trial of new contracts runs only the unit tests of the AndroidApp and not its capture tests, so a new required field that breaks capture-tests is not seen before the push. | the consumers' trial of SC2-B40, scripts/capture/test_capture.py
