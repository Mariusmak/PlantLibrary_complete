# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-SV1-B21-01 | superproject | P3 | With --quick, a real-tier step that selects no test is reported as PASS and recorded as green, so a record can name a tier that never ran. | python ../scripts/gate/gate.py --quick SV1-B21 --real stack compose --locks STACK --record SV1-B21
- F-SV1-B24-01 | superproject | P2 | The quick gate passes a real step that the batch names without running a test ("no test touches the change"), and a second --real silently replaces the first, so a record can show a live check that never ran. | scripts/gate/gate.py:674
