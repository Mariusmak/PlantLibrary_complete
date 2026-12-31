# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-ADM1-B47-04 | superproject | P3 | The skill android-validation still speaks of the suite's capture command as something to come ("once it has one"); it exists now as scripts/capture/capture.py. | .claude/skills/android-validation/SKILL.md
- F-PY1-B45-01 | superproject | P3 | The Kit's design audit takes --paths as a list with commas; with blanks between the files it measures the first one only and still reports green (Kit 1.13.1 and 1.19.0; an argument it does not know should end it; from F-PY1-B44-05). | Design_Template_Kit anchoring-kit/checks/run-all.mjs:264
- F-SC2-B11-04 | superproject | P3 | The sync-contracts skill names the manifest's direct per-target commands as a fallback; for Python and Kotlin the bare command would now bring administrative operations into the client. | .claude/skills/sync-contracts/SKILL.md:25
- F-AN2-B10-01 | superproject | P2 | The trial of new contracts runs only the unit tests of the AndroidApp and not its capture tests, so a new required field that breaks capture-tests is not seen before the push. | the consumers' trial of SC2-B40, scripts/capture/test_capture.py
- F-SUP-8-02 | superproject | P3 | six deferred points of the Design Kit (DV-K3-01 to DV-K3-06) have no row, because they belong to the Kit | docs/archive/2026-10_master-rework/2026-10-13_REGISTER_deferred-validations.md
