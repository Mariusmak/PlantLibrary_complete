# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-SUP-12-35 | superproject | P2 | No live check notices when a source of plant data moves or changes its answers (PY-08); it would be a step of the nightly (first a line of PY1-P06 without an id). | scripts/orchestrator/nightly_watch.py:296
