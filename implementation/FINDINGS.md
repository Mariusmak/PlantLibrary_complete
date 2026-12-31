# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).

- F-SUP-11-01 | superproject | P2 | The reports of 31 plan acts hold 58 well-formed findings (5 of P1, 21 of P2) that the driver dropped before this repair; somebody has to read which still hold and put those on their pages. | .tmp/orchestrator/runs, listed by findings.block() over the *-P*_*.json files
- F-SUP-12-27 | superproject | P3 | The hygiene checker reads two digits in the id of a decision entry, so after 99 ids of one day an entry in a HYGIENE_DECISIONS.md has no next number; decision files have used three since. A fault of the Kit (first F-SC1-P05-03). | scripts/hygiene/repo_hygiene_check.py:164
- F-SUP-12-28 | superproject | P3 | The verify-stack skill copies only the seed script into the api container; from SV2-B04 on scripts/seed_media has to be copied beside it, or the seed stops (first F-SV1-P05-01). | .claude/skills/verify-stack/SKILL.md:102
- F-SUP-12-29 | superproject | P3 | From SV2-B09 on the dev stack has a service scheduler that does not reload; the nightly restarts api and worker only, and the verify-stack skill does not list it (first F-SV2-P61-01). | scripts/orchestrator/nightly.py:225, .claude/skills/verify-stack/SKILL.md:43
- F-SUP-12-30 | superproject | P3 | Three planner lines (nav, paint, place) still stand in the nightly's baseline, though WGP1-B13 (e6da7ac) repaired them; nav and place were green again in the live gate of 2026-12-31 (first F-WGP1-P04-03). | scripts/orchestrator/nightly_baseline.txt:10
- F-SUP-12-31 | superproject | P3 | Neither the newline check nor the check of batch packages sees one of the ten V2 packages: they find a package by its BATCH_PLAN.md or TASK_CHECKLIST.md, which a package with batches/ has not (first F-SC1-P05-04). | scripts/harness/check_package_newlines.py:165, scripts/harness/check_batch_packages.py:65
- F-SUP-12-35 | superproject | P2 | No live check notices when a source of plant data moves or changes its answers (PY-08); it would be a step of the nightly (first a line of PY1-P06 without an id). | scripts/orchestrator/nightly_watch.py:296
- F-SC2-P72-03 | superproject | P3 | plan-batch section 4 does not say whether blank lines count toward the 60 lines, the auditor counts them, and by that count SC2-B58, SC2-B60 and SC2-B61 are over | .claude/skills/plan-batch/SKILL.md
- F-SC2-P72-04 | superproject | P3 | The quick gate refuses a plan act's key ("[records] has no folder for SC2-P72") and runs only without a key, while the driver's text tells every session to run it | scripts/gate/gate.py
