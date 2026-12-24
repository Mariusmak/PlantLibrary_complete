# EVIDENCE — `restructure.py` and its rehearsal on seven clones (2026-12-24)

*Step `SUP-7` of `PROMPTS_master-runbook_2026-12-24.md`; Opus 5.6 · high. Orders FO-01 to FO-03 and FO-11 of
`AUDIT_master-audit_2026-12-24/areas/03_folders.md`. No tracked file of the seven repositories moved: everything below
happened in clones under `.tmp/`, with the Repo Hygiene Kit `v0.4.0` installed there first.*

## 0. In short

- **`plan` is green for all seven repositories, and so are `apply`, the hygiene check, the link check and `verify` in all
  seven clones.** 1,254 files move; 137 more wait for `PY1-P11`.
- **988 references are rewritten** in 317 live files. **5,142 are left to the tables** (`docs/archive/RENAMED.md`).
  25 are for a person (section 5).
- **16 holds and 15 exempt trees need a release** (section 3). The script writes the releases into its decision entry.
- **Five static checks turn red after the moves,** each with one known cause (section 4). `SUP-8` has to make those edits
  in the same commits. The whole gates of the suites were not run.

Clones taken at: superproject `ef19c90` · Workspace `968e36d` · SharedContracts `d8a2622` · Server `e10ef80` · PyApp `4900b20` · Dashboard `386128f` · AndroidApp `afc33e4`. `plan` was also run on
the live repositories, where it only reads: green, the same mapping table.

## 1. What moves, and what happens to the references

| repository | tracked | move | archive | rename | waits | copies equal | references: live, rewritten | in files | left to the table | by hand | holds | trees |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| superproject | 296 | 62 | 56 | 0 | 0 | 0 | 86 | 25 | 3146 | 11 | 3 | 1 |
| Workspace | 1207 | 179 | 534 | 0 | 0 | 4 | 256 | 66 | 1046 | 2 | 12 | 8 |
| SharedContracts | 1506 | 0 | 10 | 1 | 0 | 3 | 63 | 22 | 107 | 2 | 0 | 1 |
| Server | 328 | 11 | 10 | 5 | 0 | 3 | 168 | 52 | 148 | 3 | 0 | 1 |
| PyApp | 2010 | 0 | 70 | 4 | 137 | 201 | 140 | 57 | 196 | 2 | 0 | 2 |
| Dashboard | 2497 | 4 | 10 | 7 | 0 | 201 | 129 | 49 | 233 | 3 | 0 | 1 |
| AndroidApp | 3090 | 12 | 278 | 1 | 0 | 201 | 146 | 46 | 266 | 2 | 1 | 1 |
| **all** | 10934 | 268 | 968 | 18 | 137 | 613 | 988 | 317 | 5142 | 25 | 16 | 15 |

- "rename" is a file that stays in its folder and takes the date-first name. "Holds" and "trees" are to be released.
- **Left to the table:** 3,061 in history, 1,894 in records (journals, validation, decisions, evidence), 149 in files the
  Kits install, 34 in the frozen Codex files, 4 in generated contract files.
- **Born after the census:** 63 files took their line from the rules in the script: 54 of the master audit, the runbook, 8
  in live packages. A file that neither the CSV nor a rule covers stops `plan` with a list.
- **Waiting:** `PY1-P11` has not run, so 137 PyApp files stay: `GUI/` 50, `Documentation/` 48, `backend/` 28,
  `.docpipeline/` 5, `.vscode/` 3, `Dockerfile`, `docker-compose.yml`, `run_docs_pipeline.sh`. Once its queue line is `done`
  the script takes them along; that case is covered by a test, not by this rehearsal.
- **Copies:** all 613 `remove-copy` files are still byte-equal to their origin (blob ids compared). None was removed in the
  rehearsal; that is `SUP-2`.
- **To decide by a person** (`check` in the CSV): the PyApp's two `gui-validation` pointer files under `.agents/` and
  `.github/`, and its tracked `.claude/settings.local.json`. They stay where they are.

## 2. The rehearsal

Order as in `SUP-8`: Workspace, SharedContracts, Server, Dashboard, AndroidApp, PyApp, superproject. Every `apply` ended
with exit 0 after 6 to 14 seconds.

| Clone | Files moved | Hygiene check | Broken links before → after | New and red |
|---|---|---|---|---|
| Workspace | 713 | pass with holds, 3 held | 15 → 47 | 0 |
| SharedContracts | 11 | pass | 0 → 0 | 0 |
| Server | 26 | pass | 0 → 0 | 0 |
| Dashboard | 21 | pass | 0 → 0 | 0 |
| AndroidApp | 291 | pass | 0 → 0 | 0 |
| PyApp | 74 | pass | 0 → 0 | 0 |
| superproject | 118 | pass | 22 → 22 | 0 |

The Workspace's 32 new broken links are in archived files and records, whose text stays as it is. They went into that link
checker's baseline file, which grows from 15 to 47 lines. `verify` afterwards: 0 old names in live text, 0 table rows that
lead nowhere, 25 references by hand.

## 3. Holds and trees to release

| Repository | Held name | After the move | References to it, by class of the file |
|---|---|---|---|
| superproject | `onboarding/AUDIT_skill-assumptions_2026-09-15.md` | archived: `docs/archive/2026-09_conductor-onboarding/2026-09-15_AUDIT_skill-assumptions.md` | 26 history, 3 live, 6 record |
| superproject | `onboarding/REGISTER_package-census_2026-09-15.md` | archived: `docs/archive/2026-09_conductor-onboarding/2026-09-15_REGISTER_package-census.md` | 27 history, 5 record |
| superproject | `handovers/HANDOVER_batch-package-schema-drift_2026-09-15.md` | archived: `docs/archive/2026-09_conductor-onboarding/2026-09-15_HANDOVER_batch-package-schema-drift.md` | 25 history, 16 record |
| Workspace | `MVP_Reconciliation/02_GAPS_AND_DEFERRED_REGISTER.md` | archived: `docs/archive/2026-07-10_SNAPSHOT_mvp-reconciliation/02_GAPS_AND_DEFERRED_REGISTER.md` | 16 history, 7 live, 6 record |
| Workspace | `MVP_Reconciliation/04_MVP_TO_V1_PROPOSAL.md` | archived: `docs/archive/2026-07-10_SNAPSHOT_mvp-reconciliation/04_MVP_TO_V1_PROPOSAL.md` | 10 history, 5 live, 3 record |
| Workspace | `MVP_Reconciliation/05_NEXT_STEPS_AND_USAGE.md` | archived: `docs/archive/2026-07-10_SNAPSHOT_mvp-reconciliation/05_NEXT_STEPS_AND_USAGE.md` | 12 history, 1 live, 2 record |
| Workspace | `prompts/PROCESS_IMPROVEMENTS_HANDOFF_2026-07-10.md` | archived: `docs/archive/prompts/PROCESS_IMPROVEMENTS_HANDOFF_2026-07-10.md` | 11 history, 6 live, 9 record |
| Workspace | `implementation/System_Design_Architecture/proposal/00_DESIGN_GOVERNANCE_PROPOSAL.md` | archived: `docs/archive/packages/System_Design_Architecture/proposal/00_DESIGN_GOVERNANCE_PROPOSAL.md` | 7 history, 2 record |
| Workspace | `implementation/System_Design_Architecture/proposal/01_DESIGN_ARTIFACT_TEMPLATES.md` | archived: `docs/archive/packages/System_Design_Architecture/proposal/01_DESIGN_ARTIFACT_TEMPLATES.md` | 6 history, 2 record |
| Workspace | `implementation/System_Design_Architecture/proposal/02_CONFORMANCE_AND_ENFORCEMENT.md` | archived: `docs/archive/packages/System_Design_Architecture/proposal/02_CONFORMANCE_AND_ENFORCEMENT.md` | 9 history, 2 record |
| Workspace | `implementation/System_Design_Architecture/proposal/03_CLAUDE_MD_AND_DOC_LAYERING.md` | archived: `docs/archive/packages/System_Design_Architecture/proposal/03_CLAUDE_MD_AND_DOC_LAYERING.md` | 6 history, 2 record |
| Workspace | `implementation/System_Design_Architecture/proposal/04_APPROVED_DESIGN_REVISION_2026-07-10.md` | archived: `docs/archive/packages/System_Design_Architecture/proposal/04_APPROVED_DESIGN_REVISION_2026-07-10.md` | 1 contract, 1 frozen, 27 history, 24 kit, 11 live, 9 record |
| Workspace | `implementation/System_Design_Architecture/MODEL_RECOMMENDATION.md` | archived: `docs/archive/packages/System_Design_Architecture/MODEL_RECOMMENDATION.md` | 12 history, 4 record |
| Workspace | `docs/proposals/PlantLibrary_Full_Implementation_Update.md` | archived: `docs/archive/proposals/PlantLibrary_Full_Implementation_Update.md` | 13 history, 7 record |
| Workspace | `prompts/reference/SETUP_ANDROID_TEST_ENVIRONMENT_PROMPT.md` | archived: `docs/archive/prompts/reference/SETUP_ANDROID_TEST_ENVIRONMENT_PROMPT.md` | 3 history, 5 record |
| AndroidApp | `docs/security_token_storage_acceptance.md` | moves, held again: `docs/guide/security_token_storage_acceptance.md` | 29 history, 7 live, 9 record |

"live" references in this table are rewritten by the script. The AndroidApp's file is released and held again at its new
place. **Exempt trees:** superproject `archive`; Workspace `implementation/System_Integration_MVP`, `implementation/System_Tooling`, `strategy/Cross_Platform_Strategy`, `system_description`, `methodology/GUI_Improvement_Methodology`, `methodology/Design_Template_Initiative`, `archive`, `docs/proposals/PROPOSAL_repo-restructure-mvp-v1-split_2026-07-15/manifests/REVIEW_LIST.md`; SharedContracts `implementation/MVP`; Server `implementation/MVP`; PyApp `implementation/MVP`, `implementation/Archive_PreMVP`; Dashboard `implementation/MVP`; AndroidApp `implementation/MVP`. In their place each repository gets one line, `exempt-tree: docs/archive`.

## 4. Static checks before and after the moves

| Check | Before | After | Cause, and what `SUP-8` does |
|---|---|---|---|
| `check_harness_parity.py` | pass | **red**, 7 lines | It still expects the retired skills `validate-real-stack` and `design-adoption`, which move to the archive. Goes with `SUP-2`, else the guard's list is edited |
| `check_batch_packages.py` | pass | **red**, 1 package missing | Its list calls `System_Design_Architecture` live; the audit archives it. Take it off the live list; the lists of frozen packages become empty |
| Workspace `gate_packages.py` | pass | **red** | the same cause |
| Server `ruff check` | pass | **red**, 1 line | `scripts/seed_garden_plan_bound.py:22`: the longer path makes the line 111 characters, the limit is 110. Wrap it |
| PyApp `tests/test_repo_hygiene.py` | 5 pass | **red**, 1 of 5 | `docs` is not on the test's list of allowed root entries. Add it, with the decision entry the test asks for |
| `check_package_newlines.py` | pass | pass | two of its folder names no longer exist, and it does not notice (section 5) |
| `drive.py dry-run` | exit 0 | exit 0 | |
| Workspace link checker with its baseline | pass | pass | |
| SharedContracts `validate_contracts.py` | 14 checked, 0 failed | the same | |
| Server kit and harness tests | 9 pass | 9 pass | |
| Design conformance, Dashboard and AndroidApp | exit 0 | exit 0 | |
| Design conformance, PyApp | red in the clone | red in the clone | not the moves: a fresh clone gets CRLF where the real checkout has LF, and the check compares bytes. With the real checkout's `design/` bytes the moved clone is green, and the real suite is green today |
| PyApp `ruff check` (the gate's ruff, 0.15.20) | pass | pass | |
| `ruff format`: PyApp, Server | 162, 15 known files | 162, 15 | after the moves the files found are exactly those on each suite's `gate_known_format.txt`, whose moved path the script rewrites |

**Not run:** Dashboard eslint and tsc, Gradle, every whole test suite, every suite's complete gate, everything that needs a
stack, an emulator or a screen. Their first proof is the gate of each suite in `SUP-8`.

## 5. What a person has to edit in the flip

1. **`PlantLibrary_Server/tests/stack/helpers.py:21`** builds `docs/local_android_test_environment.md` from pieces. No check
   of section 4 sees it; the stack tests would fail. New place: `docs/guide/`.
2. **The guards:** `scripts/harness/check_batch_packages.py` lines 69, 74, 75 and the package lists beside them;
   `scripts/harness/check_package_newlines.py` lines 69, 70 (the script rewrites 62 and 68); the skill list of the parity guard.
3. **`CLAUDE.md` lines 46 and 47** and the layout table of every suite's guide: they name `rework/`, `handovers/`,
   `archive/` as places for files that now part.
4. **The old name form as rule text**, 13 places: superproject `CLAUDE.md:135`; superproject `rework/PROMPTS_master-runbook_2026-12-24.md:158`; Workspace `CLAUDE.md:56`; SharedContracts `CLAUDE.md:102`; Server `CLAUDE.md:156`; PyApp `CLAUDE.md:383`; PyApp `implementation/Design_Migration_V1/README.md:48`; PyApp `implementation/Design_Migration_V1/README.md:58`; Dashboard `CLAUDE.md:132`; Dashboard `implementation/Design_Migration_V1/CONTEXT_INDEX.md:106`; Dashboard `implementation/Design_Migration_V1/README.md:55`; AndroidApp `CLAUDE.md:113`; AndroidApp `implementation/Design_Migration_V1/README.md:65`.
5. **PyApp and Server:** the root list and the long line of section 4.
6. **Dashboard:** `implementation/System_V1_Implementation/CONTEXT_INDEX.md:33` names `../../../rework/` as a folder;
   `e2e/validation-smoke.spec.ts:19` writes its evidence into the MVP package, so after the move into an archived one.
7. **Sentences that are out of date in any case**, such as "The first active package is …" in the Workspace's
   `implementation/README.md`.

No edit needed: `handovers/` in `plan-batch` (14 of the 25, two in each of seven copies) means a folder inside a package.
The runbook's own mention of this file's name pattern is the remaining one.

## 6. How to run it in `SUP-8`

- Install the Kit 0.4.0 first, in two calls: `install.py --target <repo>`, then the same with `--force`. **The runbook's "set
  name-form to date-first" has no pin key in 0.4.0:** the form is a column of the pin's roots table, and `apply` writes it.
- Commit the installation, or `apply` refuses: it wants a clean tree. Then per repository
  `restructure.py apply --repo <name> --entry-id <D-id>`, the hand edits, the gate, the commit. The session mints the id.
- `apply` never commits. On a red it leaves the tree staged and exits 1; if a `git mv` fails it takes the earlier moves back
  and exits 2.
- In between, a link into a repository that has not moved yet is reported as waiting, not as red. `verify` over all seven
  means something only after the last one.

## 7. Choices taken, for review

1. `docs/` itself is no hygiene root. The roots are `docs/plans`, `docs/audits`, `docs/journal` and `docs/evidence`, kind
   `general`, form `date-first`.
2. One `exempt-tree: docs/archive` replaces the 15 single ones.
3. Kit-installed files, the `design/` copies and generated contract files are not rewritten, because the next installation or
   generation would undo it or a drift check would turn red. Their 153 old names resolve through the tables.
4. The Workspace's link baseline grows instead of archived text being changed.
5. The `INDEX.md` files are generated; the descriptions of the old index lines are carried over.
6. A reference that a program builds from pieces is reported, never rewritten.
7. A folder whose files part is rewritten in Markdown only where one place is meant (`system_description` → `docs/system`,
   the Workspace's `docs/proposals` → `docs/plans`); elsewhere it is reported.

## 8. Tests of the script

`python -m unittest discover -s scripts/layout`: 12 tests for `restructure.py` over a small project of seven real git
repositories with the real Kit beside it, all green, and the folder's 6 older tests, all green. They cover the stop on an
uncovered file, the wait for `PY1-P11` and its end, a changed copy that is never removed, a new broken link that is red, a
failed move that is taken back, and a `verify` that finds a planted old name.

## 9. The full mapping table

181 rows. A path that ends in `/` is a whole folder; every file in it keeps its place below. The PyApp rows that wait
for `PY1-P11` and the copies of `SUP-2` are not in it.

### superproject (64 rows)

| Old path | New path |
|---|---|
| `.claude/agents/real-stack-validator.md` | `docs/archive/skills/agents/real-stack-validator.md` |
| `.claude/skills/design-adoption/` | `docs/archive/skills/design-adoption/` |
| `.claude/skills/validate-real-stack/` | `docs/archive/skills/validate-real-stack/` |
| `archive/README.md` | `docs/archive/2026-10_retired-root/README.md` |
| `archive/root/` | `docs/archive/2026-10_retired-root/` |
| `handovers/FINDING_design-kit-findings-list_2026-12-04.md` | `docs/audits/2026-12-04_FINDING_design-kit-findings-list.md` |
| `handovers/FINDING_kit-exempt-tree-cannot-retire-on-rename_2026-09-17.md` | `docs/archive/2026-09_repo-hygiene/2026-09-17_FINDING_kit-exempt-tree-cannot-retire-on-rename.md` |
| `handovers/FINDING_kit-proof-floor-blocks-suite-anchoring_2026-09-16.md` | `docs/archive/2026-09_repo-hygiene/2026-09-16_FINDING_kit-proof-floor-blocks-suite-anchoring.md` |
| `handovers/FINDING_kit-release-after-move-fails-record_2026-09-16.md` | `docs/archive/2026-09_repo-hygiene/2026-09-16_FINDING_kit-release-after-move-fails-record.md` |
| `handovers/HANDOVER_batch-package-schema-drift_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_HANDOVER_batch-package-schema-drift.md` |
| `handovers/HANDOVER_master-rework-close_2026-12-03.md` | `docs/archive/2026-10_master-rework/2026-12-03_HANDOVER_master-rework-close.md` |
| `handovers/HANDOVER_master-rework-hand-back_2026-10-14.md` | `docs/archive/2026-10_master-rework/2026-10-14_HANDOVER_master-rework-hand-back.md` |
| `handovers/HANDOVER_repo-hygiene-pilot-closeout_2026-10-13.md` | `docs/archive/2026-09_repo-hygiene/2026-10-13_HANDOVER_repo-hygiene-pilot-closeout.md` |
| `handovers/INDEX.md` | `docs/journal/INDEX.md` |
| `onboarding/AUDIT_skill-assumptions_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_AUDIT_skill-assumptions.md` |
| `onboarding/INDEX.md` | `docs/archive/2026-09_conductor-onboarding/INDEX.md` |
| `onboarding/PROMPTS_conductor-onboarding-runbook_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_PROMPTS_conductor-onboarding-runbook.md` |
| `onboarding/REGISTER_package-census_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_REGISTER_package-census.md` |
| `repo-hygiene/AUDIT_migration-record_2026-10-13.md` | `docs/archive/2026-09_repo-hygiene/2026-10-13_AUDIT_migration-record.md` |
| `repo-hygiene/INDEX.md` | `docs/archive/2026-09_repo-hygiene/INDEX.md` |
| `repo-hygiene/MATRIX_rename-map_2026-09-16.md` | `docs/archive/2026-09_repo-hygiene/2026-09-16_MATRIX_rename-map.md` |
| `repo-hygiene/PROMPTS_repo-hygiene-track-runbook_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_PROMPTS_repo-hygiene-track-runbook.md` |
| `repo-hygiene/PROMPT_kit-bootstrap-session_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_PROMPT_kit-bootstrap-session.md` |
| `repo-hygiene/REGISTER_hygiene-harness-inventory_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_REGISTER_hygiene-harness-inventory.md` |
| `repo-hygiene/REGISTER_target-corpus-census_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_REGISTER_target-corpus-census.md` |
| `repo-hygiene/REGISTER_target-corpus-census_2026-10-13.md` | `docs/archive/2026-09_repo-hygiene/2026-10-13_REGISTER_target-corpus-census.md` |
| `reviews/` | `docs/audits/` |
| `rework/AUDIT_batch-packages_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_batch-packages.md` |
| `rework/AUDIT_corpus-census-androidapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-androidapp.md` |
| `rework/AUDIT_corpus-census-dashboard_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-dashboard.md` |
| `rework/AUDIT_corpus-census-pyapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-pyapp.md` |
| `rework/AUDIT_corpus-census-server_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-server.md` |
| `rework/AUDIT_corpus-census-sharedcontracts_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-sharedcontracts.md` |
| `rework/AUDIT_corpus-census-superproject_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-superproject.md` |
| `rework/AUDIT_corpus-census-workspace_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-workspace.md` |
| `rework/AUDIT_design-kit-and-methodology_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_design-kit-and-methodology.md` |
| `rework/AUDIT_git-structure_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_git-structure.md` |
| `rework/AUDIT_gui-current-state-androidapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_gui-current-state-androidapp.md` |
| `rework/AUDIT_gui-current-state-dashboard_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_gui-current-state-dashboard.md` |
| `rework/AUDIT_gui-current-state-pyapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_gui-current-state-pyapp.md` |
| `rework/AUDIT_harnesses-and-scripts_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_harnesses-and-scripts.md` |
| `rework/AUDIT_instructions-reconciliation-blueprint_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_instructions-reconciliation-blueprint.md` |
| `rework/AUDIT_master-audit_2026-12-24/` | `docs/audits/2026-12-24_AUDIT_master-audit/` |
| `rework/AUDIT_runbook-conventions_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_runbook-conventions.md` |
| `rework/AUDIT_skills-and-agents_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_skills-and-agents.md` |
| `rework/EVIDENCE_bind-proof_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_bind-proof.md` |
| `rework/EVIDENCE_design-gate-pack_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_design-gate-pack.md` |
| `rework/EVIDENCE_design-readiness_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_design-readiness.md` |
| `rework/EVIDENCE_harness-guards_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_harness-guards.md` |
| `rework/EVIDENCE_process-canary_2026-12-23.md` | `docs/evidence/2026-12-23_EVIDENCE_process-canary.md` |
| `rework/INDEX.md` | `docs/archive/2026-10_master-rework/INDEX.md` |
| `rework/PROMPTS_continuation-runbook_2026-12-14.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md` |
| `rework/PROMPTS_gui-rework-runbook_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_gui-rework-runbook.md` |
| `rework/PROMPTS_master-rework-runbook_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_master-rework-runbook.md` |
| `rework/PROMPTS_master-runbook_2026-12-24.md` | `docs/plans/2026-12-24_PROMPTS_master-runbook.md` |
| `rework/PROMPTS_phase-c-runbook_2026-12-03.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-03_PROMPTS_phase-c-runbook.md` |
| `rework/PROMPT_master-rework-kickoff_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_PROMPT_master-rework-kickoff.md` |
| `rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md` |
| `rework/REGISTER_conductor-reuse-candidates_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_REGISTER_conductor-reuse-candidates.md` |
| `rework/REGISTER_deferred-validations_2026-10-13.md` | `docs/plans/2026-10-13_REGISTER_deferred-validations.md` |
| `rework/REGISTER_open-questions_2026-12-22.md` | `docs/plans/2026-12-22_REGISTER_open-questions.md` |
| `rework/REGISTER_operator-questions_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_REGISTER_operator-questions.md` |
| `rework/REGISTER_unplanned-backlog_2026-10-13.md` | `docs/plans/2026-10-13_REGISTER_unplanned-backlog.md` |
| `rework/SNAPSHOT_phase-c-status_2026-12-14.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-14_SNAPSHOT_phase-c-status.md` |

### Workspace (60 rows)

| Old path | New path |
|---|---|
| `MVP_Reconciliation/` | `docs/archive/2026-07-10_SNAPSHOT_mvp-reconciliation/` |
| `REPOSITORY_MAP.md` | `docs/archive/workspace-mvp/REPOSITORY_MAP.md` |
| `archive/` | `docs/archive/2026-10_retired-root/` |
| `docs/EVIDENCE_garden-apps-13-products_2026-07-11.md` | `docs/evidence/2026-07-11_EVIDENCE_garden-apps-13-products.md` |
| `docs/EVIDENCE_garden-apps-4-products_2026-07-11.md` | `docs/evidence/2026-07-11_EVIDENCE_garden-apps-4-products.md` |
| `docs/Fable5_Prompt_Improvements` | `docs/archive/prompts/Fable5_Prompt_Improvements` |
| `docs/PROMPT_fable5-business-gtm-proposal_2026-07-11.md` | `docs/archive/prompts/2026-07-11_PROMPT_fable5-business-gtm-proposal.md` |
| `docs/PROMPT_fable5-system-strategy-proposal_2026-07-11.md` | `docs/archive/prompts/2026-07-11_PROMPT_fable5-system-strategy-proposal.md` |
| `docs/PROPOSAL_fable5-business-gtm_2026-07-11/` | `docs/plans/2026-07-11_PROPOSAL_fable5-business-gtm/` |
| `docs/PROPOSAL_fable5-product-strategy-v1_2026-07-11/` | `docs/plans/2026-07-11_PROPOSAL_fable5-product-strategy-v1/` |
| `docs/PROPOSAL_fable5-product-strategy-v2_2026-07-11/` | `docs/plans/2026-07-11_PROPOSAL_fable5-product-strategy-v2/` |
| `docs/PlantLibrary_System_Artefact/` | `docs/archive/design-system-html-export/` |
| `docs/local_development.md` | `docs/guide/local_development.md` |
| `docs/proposals/INDEX.md` | `docs/plans/INDEX.md` |
| `docs/proposals/PROPOSAL_enrichment-v2_2026-07-10.md` | `docs/plans/2026-07-10_PROPOSAL_enrichment-v2.md` |
| `docs/proposals/PROPOSAL_garden-designer_2026-07-10.md` | `docs/archive/proposals/2026-07-10_PROPOSAL_garden-designer.md` |
| `docs/proposals/PROPOSAL_garden-planner_2026-10-14/` | `docs/plans/2026-10-14_PROPOSAL_garden-planner/` |
| `docs/proposals/PROPOSAL_repo-restructure-mvp-v1-split_2026-07-15/` | `docs/archive/proposals/2026-07-15_PROPOSAL_repo-restructure-mvp-v1-split/` |
| `docs/proposals/PlantLibrary_Full_Implementation_Update.md` | `docs/archive/proposals/PlantLibrary_Full_Implementation_Update.md` |
| `implementation/Server_VM_Setup/INDEX.md` | `docs/archive/packages/Server_VM_Setup/INDEX.md` |
| `implementation/Server_VM_Setup/PROMPT_docker-desktop-audit-migration_2026-07-10.md` | `docs/archive/packages/Server_VM_Setup/2026-07-10_PROMPT_docker-desktop-audit-migration.md` |
| `implementation/Server_VM_Setup/ServerSetUp_MVP.md` | `docs/archive/packages/Server_VM_Setup/ServerSetUp_MVP.md` |
| `implementation/System_Design_Architecture/` | `docs/archive/packages/System_Design_Architecture/` |
| `implementation/System_Integration_MVP/` | `docs/archive/packages/System_Integration_MVP/` |
| `implementation/System_Tooling/` | `docs/archive/packages/System_Tooling/` |
| `methodology/Design_Template_Initiative/` | `docs/archive/methodology/Design_Template_Initiative/` |
| `methodology/GUI_Improvement_Methodology/` | `docs/archive/methodology/GUI_Improvement_Methodology/` |
| `methodology/VALIDATION_METHODOLOGY.md` | `docs/guide/VALIDATION_METHODOLOGY.md` |
| `prompts/` | `docs/archive/prompts/` |
| `strategy/` | `docs/archive/strategy/` |
| `system_description/PlantLibrary_System_Description/00_overview/` | `docs/system/00_overview/` |
| `system_description/PlantLibrary_System_Description/01_architecture/` | `docs/system/01_architecture/` |
| `system_description/PlantLibrary_System_Description/02_domain_model/` | `docs/system/02_domain_model/` |
| `system_description/PlantLibrary_System_Description/03_platforms/` | `docs/system/03_platforms/` |
| `system_description/PlantLibrary_System_Description/04_sync_and_data_consistency/` | `docs/system/04_sync_and_data_consistency/` |
| `system_description/PlantLibrary_System_Description/05_api_and_contracts/` | `docs/system/05_api_and_contracts/` |
| `system_description/PlantLibrary_System_Description/06_ui_ux/` | `docs/system/06_ui_ux/` |
| `system_description/PlantLibrary_System_Description/07_security_identity_privacy/` | `docs/system/07_security_identity_privacy/` |
| `system_description/PlantLibrary_System_Description/08_enrichment_media_ai/` | `docs/system/08_enrichment_media_ai/` |
| `system_description/PlantLibrary_System_Description/09_operations/` | `docs/system/09_operations/` |
| `system_description/PlantLibrary_System_Description/10_quality_acceptance/` | `docs/system/10_quality_acceptance/` |
| `system_description/PlantLibrary_System_Description/11_derivation_inputs/` | `docs/system/11_derivation_inputs/` |
| `system_description/PlantLibrary_System_Description/12_future_derivation/` | `docs/system/12_future_derivation/` |
| `system_description/PlantLibrary_System_Description/BATCH_PLAN.md` | `docs/archive/packages/PlantLibrary_System_Description/BATCH_PLAN.md` |
| `system_description/PlantLibrary_System_Description/CHANGELOG.md` | `docs/system/CHANGELOG.md` |
| `system_description/PlantLibrary_System_Description/CONTEXT_INDEX.md` | `docs/archive/packages/PlantLibrary_System_Description/CONTEXT_INDEX.md` |
| `system_description/PlantLibrary_System_Description/DRIVER_SCRIPT.md` | `docs/archive/packages/PlantLibrary_System_Description/DRIVER_SCRIPT.md` |
| `system_description/PlantLibrary_System_Description/GLOSSARY.md` | `docs/system/GLOSSARY.md` |
| `system_description/PlantLibrary_System_Description/OPEN_DECISIONS.md` | `docs/system/OPEN_DECISIONS.md` |
| `system_description/PlantLibrary_System_Description/README.md` | `docs/system/README.md` |
| `system_description/PlantLibrary_System_Description/STATE.md` | `docs/archive/packages/PlantLibrary_System_Description/STATE.md` |
| `system_description/PlantLibrary_System_Description/SYSTEM_DESCRIPTION.md` | `docs/system/SYSTEM_DESCRIPTION.md` |
| `system_description/PlantLibrary_System_Description/SYSTEM_DESCRIPTION_DERIVATION_PLAN.md` | `docs/archive/packages/PlantLibrary_System_Description/SYSTEM_DESCRIPTION_DERIVATION_PLAN.md` |
| `system_description/PlantLibrary_System_Description/SYSTEM_DESCRIPTION_TRACEABILITY.md` | `docs/system/SYSTEM_DESCRIPTION_TRACEABILITY.md` |
| `system_description/PlantLibrary_System_Description/TASK_CHECKLIST.md` | `docs/archive/packages/PlantLibrary_System_Description/TASK_CHECKLIST.md` |
| `system_description/PlantLibrary_System_Description/TASK_CONTEXT.md` | `docs/archive/packages/PlantLibrary_System_Description/TASK_CONTEXT.md` |
| `system_description/PlantLibrary_System_Description/completion/` | `docs/archive/packages/PlantLibrary_System_Description/completion/` |
| `system_description/PlantLibrary_System_Description/scripts/` | `docs/archive/packages/PlantLibrary_System_Description/scripts/` |
| `system_description/PlantLibrary_System_Description/validation/` | `docs/archive/packages/PlantLibrary_System_Description/validation/` |
| `system_description/README.md` | `docs/archive/packages/PlantLibrary_System_Description/system_description_README.md` |

### SharedContracts (2 rows)

| Old path | New path |
|---|---|
| `implementation/MVP/` | `docs/archive/packages/MVP/` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_sharedcontracts-v1_2026-07-10.md` | `implementation/System_V1_Implementation/proposal/2026-07-10_PROPOSAL_sharedcontracts-v1.md` |

### Server (17 rows)

| Old path | New path |
|---|---|
| `docs/README.md` | `docs/guide/README.md` |
| `docs/SV-AUTH-01_auth_design.md` | `docs/guide/SV-AUTH-01_auth_design.md` |
| `docs/SV-BOOT-02_local_services_plan.md` | `docs/guide/SV-BOOT-02_local_services_plan.md` |
| `docs/SV-CONFLICT-01_conflict_protocol_notes.md` | `docs/guide/SV-CONFLICT-01_conflict_protocol_notes.md` |
| `docs/SV-CRUD-01_core_api_notes.md` | `docs/guide/SV-CRUD-01_core_api_notes.md` |
| `docs/SV-DOMAIN-01_domain_port_notes.md` | `docs/guide/SV-DOMAIN-01_domain_port_notes.md` |
| `docs/SV-GARDEN-01_garden_model_plan.md` | `docs/guide/SV-GARDEN-01_garden_model_plan.md` |
| `docs/SV-MEDIA-01_media_flow_notes.md` | `docs/guide/SV-MEDIA-01_media_flow_notes.md` |
| `docs/SV-PROFILE-01_profile_plan.md` | `docs/guide/SV-PROFILE-01_profile_plan.md` |
| `docs/SV-SYNC-01_sync_protocol_notes.md` | `docs/guide/SV-SYNC-01_sync_protocol_notes.md` |
| `docs/local_android_test_environment.md` | `docs/guide/local_android_test_environment.md` |
| `implementation/MVP/` | `docs/archive/packages/MVP/` |
| `implementation/System_V1_Implementation/planning/AUDIT_sv-b07-dashboard-endpoint-coverage_2026-07-05.md` | `implementation/System_V1_Implementation/planning/2026-07-05_AUDIT_sv-b07-dashboard-endpoint-coverage.md` |
| `implementation/System_V1_Implementation/planning/AUDIT_sv-contract-01-contract-validation_2026-07-04.md` | `implementation/System_V1_Implementation/planning/2026-07-04_AUDIT_sv-contract-01-contract-validation.md` |
| `implementation/System_V1_Implementation/planning/EVIDENCE_sv-b07-runtime-verification_2026-07-05.md` | `implementation/System_V1_Implementation/planning/2026-07-05_EVIDENCE_sv-b07-runtime-verification.md` |
| `implementation/System_V1_Implementation/planning/EVIDENCE_sv-b08-deployment-hardening_2026-07-05.md` | `implementation/System_V1_Implementation/planning/2026-07-05_EVIDENCE_sv-b08-deployment-hardening.md` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_server-v1_2026-07-10.md` | `implementation/System_V1_Implementation/proposal/2026-07-10_PROPOSAL_server-v1.md` |

### PyApp (11 rows)

| Old path | New path |
|---|---|
| `app/gui/main_window.md` | `docs/archive/module-notes/app/gui/main_window.md` |
| `app/gui/views/admin_review_view.md` | `docs/archive/module-notes/app/gui/views/admin_review_view.md` |
| `app/gui/views/plant_detail_view.md` | `docs/archive/module-notes/app/gui/views/plant_detail_view.md` |
| `app/gui/views/plant_list_view.md` | `docs/archive/module-notes/app/gui/views/plant_list_view.md` |
| `app/gui/wizard/steps/step2_choose_match.md` | `docs/archive/module-notes/app/gui/wizard/steps/step2_choose_match.md` |
| `implementation/Archive_PreMVP/` | `docs/archive/packages/Archive_PreMVP/` |
| `implementation/Design_Migration_V1/proposal/PROPOSAL_desktop-v1-scope-amendment_2026-10-14.md` | `implementation/Design_Migration_V1/proposal/2026-10-14_PROPOSAL_desktop-v1-scope-amendment.md` |
| `implementation/MVP/` | `docs/archive/packages/MVP/` |
| `implementation/System_V1_Implementation/planning/EVIDENCE_source-gui-integration-run_2026-07-04.md` | `implementation/System_V1_Implementation/planning/2026-07-04_EVIDENCE_source-gui-integration-run.md` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_future-gui-development-workflow_2026-07-03.md` | `implementation/System_V1_Implementation/proposal/2026-07-03_PROPOSAL_future-gui-development-workflow.md` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_pyapp-v1_2026-07-10.md` | `implementation/System_V1_Implementation/proposal/2026-07-10_PROPOSAL_pyapp-v1.md` |

### Dashboard (13 rows)

| Old path | New path |
|---|---|
| `RUN_DASHBOARD` | `docs/archive/RUN_DASHBOARD` |
| `docs/README.md` | `docs/guide/README.md` |
| `docs/WD-AUTH-01_session_strategy.md` | `docs/guide/WD-AUTH-01_session_strategy.md` |
| `docs/WD-BOOT-02_tooling_plan.md` | `docs/guide/WD-BOOT-02_tooling_plan.md` |
| `docs/WD-DESIGN-01_token_integration.md` | `docs/guide/WD-DESIGN-01_token_integration.md` |
| `implementation/Design_Migration_V1/proposal/PROPOSAL_gallery-additions-and-template-gaps_2026-10-14.md` | `implementation/Design_Migration_V1/proposal/2026-10-14_PROPOSAL_gallery-additions-and-template-gaps.md` |
| `implementation/Design_Migration_V1/proposal/PROPOSAL_web-v1-scope-amendment_2026-10-14.md` | `implementation/Design_Migration_V1/proposal/2026-10-14_PROPOSAL_web-v1-scope-amendment.md` |
| `implementation/MVP/` | `docs/archive/packages/MVP/` |
| `implementation/System_V1_Implementation/planning/AUDIT_wd-parity-01-page-contract-parity_2026-07-05.md` | `implementation/System_V1_Implementation/planning/2026-07-05_AUDIT_wd-parity-01-page-contract-parity.md` |
| `implementation/System_V1_Implementation/planning/AUDIT_wd-ux-10-mockup-parity_2026-07-07.md` | `implementation/System_V1_Implementation/planning/2026-07-07_AUDIT_wd-ux-10-mockup-parity.md` |
| `implementation/System_V1_Implementation/planning/EVIDENCE_wd-a11y-01-accessibility-validation_2026-07-05.md` | `implementation/System_V1_Implementation/planning/2026-07-05_EVIDENCE_wd-a11y-01-accessibility-validation.md` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_dashboard-v1_2026-07-10.md` | `implementation/System_V1_Implementation/proposal/2026-07-10_PROPOSAL_dashboard-v1.md` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_wd-mockup-driven-dashboard-upgrade_2026-07-07.md` | `implementation/System_V1_Implementation/proposal/2026-07-07_PROPOSAL_wd-mockup-driven-dashboard-upgrade.md` |

### AndroidApp (14 rows)

| Old path | New path |
|---|---|
| `docs/README.md` | `docs/guide/README.md` |
| `docs/addplant_feature_plan.md` | `docs/guide/addplant_feature_plan.md` |
| `docs/android_studio_emulator_configs.md` | `docs/guide/android_studio_emulator_configs.md` |
| `docs/auth_plan.md` | `docs/guide/auth_plan.md` |
| `docs/compose_theme_plan.md` | `docs/guide/compose_theme_plan.md` |
| `docs/module_architecture.md` | `docs/guide/module_architecture.md` |
| `docs/navigation_plan.md` | `docs/guide/navigation_plan.md` |
| `docs/network_client_wrapper_plan.md` | `docs/guide/network_client_wrapper_plan.md` |
| `docs/repository_plan.md` | `docs/guide/repository_plan.md` |
| `docs/room_schema_plan.md` | `docs/guide/room_schema_plan.md` |
| `docs/security_token_storage_acceptance.md` | `docs/guide/security_token_storage_acceptance.md` |
| `docs/sync_worker_plan.md` | `docs/guide/sync_worker_plan.md` |
| `implementation/MVP/` | `docs/archive/packages/MVP/` |
| `implementation/System_V1_Implementation/proposal/PROPOSAL_androidapp-v1_2026-07-10.md` | `implementation/System_V1_Implementation/proposal/2026-07-10_PROPOSAL_androidapp-v1.md` |
