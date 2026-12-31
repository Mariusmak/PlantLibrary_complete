# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-SUP-11-01 | superproject | P2 | The reports of 31 plan acts hold 58 well-formed findings (5 of P1, 21 of P2) that the driver dropped before this repair; somebody has to read which still hold and put those on their pages. | .tmp/orchestrator/runs, listed by findings.block() over the *-P*_*.json files
