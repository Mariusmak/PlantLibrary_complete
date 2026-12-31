# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).
- F-SC2-B63-01 | superproject | P2 | The trial of new contracts puts a settings file without the list `real` in place of the Dashboard's scripts/gate.toml, so live-steps.test.ts is red in every trial; `settings` keeps tables only and drops lists of tables. | scripts/orchestrator/consumers.py:62
- F-PY1-B61-01 | superproject | P3 | The gate starts one process per test file, and starting and ending them is a fifth of the test time; grouping the 214 files that do not import the window would save some 480 of 3,986 process-seconds. | scripts/gate/gate.py:661
