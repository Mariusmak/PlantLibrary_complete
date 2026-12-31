# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-ORCH-1231-02 | superproject | P3 | A test of the driver that waits too long under load clears its folder while its driver thread and its stand-in session go on: the stand-in waits for its file for ever, pytest never ends, and the gate lost 30 minutes to its own time limit before the rerun (gate of SUP-13, 2026-12-31 14:40, the test of a task that runs alone); the rig has to end its stand-ins and its thread before it clears up. | scripts/orchestrator/test_drive.py:284
