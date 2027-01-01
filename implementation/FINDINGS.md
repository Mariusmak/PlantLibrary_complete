# Findings — the superproject

What batches found and no row owns yet. The driver writes a line here from the `Findings:` block of a report; the line
leaves when a plan act gives it a row, or closes it with a reason. 5 lines, or one of P0 or P1, and the driver queues
that plan act by itself (`scripts/orchestrator/README.md` of the superproject).
- F-SY1-B14-01 | superproject | P3 | restructure.py still removes its own parent folders from the link checker's excluded list; this is no longer needed, and in a checkout below .tmp it now makes that checkout's own .tmp targets count | scripts/layout/restructure.py:757
- F-PY1-B08-02 | superproject | P3 | The verify-stack skill still says that the PyApp has no headless recipe, though scripts/offline_smoke.py and pytest -m app_e2e now exist. | .claude/skills/verify-stack/SKILL.md:75
- F-SC2-P75-01 | superproject | P3 | The sync-contracts skill says that the bare command brings administrative operations for Python and Kotlin; once SC2-B79 is done that is true of Kotlin alone. | .claude/skills/sync-contracts/SKILL.md:52
