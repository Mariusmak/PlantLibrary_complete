# handovers — index

Newest first. Line shape: `- YYYY-MM-DD · <file> · <TYPE> · <status> · <summary>`; a dated set folder
(`<TYPE>_<topic>_<YYYY-MM-DD>/`) takes one line naming the folder with its trailing `/`, and its members take
none. A file born in or moved into this root gets its line in the commit that adds it. A rename adds a row
to a closing section `## Renamed <YYYY-MM-DD>` holding `| old name | new name |`; a held name stays listed
under its current name, its row reading `**held** — cited by <citer>. Target on release: <new name>`; an
exempt-by-decision row cites its `D-YYYY-MM-DD-nn` entry. Seeded by the Repo Hygiene Template Kit's installer;
the lines are the anchoring session's.

- 2026-12-30 · HANDOVER_two-project-orchestration_2026-12-30.md · HANDOVER · open · the orchestration of both projects handed on before a restart of the PC: the orders, what was cut off and how it goes on, the first steps, the order of what comes next, the rules learned on memory and the drivers, the limits, the points open with the operator
- 2026-12-27 · HANDOVER_two-project-orchestration_2026-12-27.md · HANDOVER · closed (followed by the one of 2026-12-30) · the orchestration of both projects handed on: normal product work after the Fable phase, what can run in parallel in which window, the state, the order of what comes next, the rules learned, the limits, the points open with the operator
- 2026-12-25 · HANDOVER_two-project-orchestration-fable-first_2026-12-25.md · HANDOVER · closed (followed by the one of 2026-12-27) · the orchestration of both projects handed on for 2026-12-26: Fable steps first and then a pause until the operator decides, the Fable steps that are left with what they need, the state, the rules learned on memory, the limits, the points open with the operator
- 2026-12-25 · HANDOVER_two-project-orchestration_2026-12-25.md · HANDOVER · closed (followed by the one with fable-first in its name) · the orchestration of both projects handed on again: the orders with orders A and B word for word, the state, the first steps, what comes next, the rules learned (memory above all), the limits, the points open with the operator
- 2026-12-24 · HANDOVER_two-project-orchestration_2026-12-24.md · HANDOVER · closed (followed by the one of 2026-12-25) · the orchestration of PlantLibrary and PhotoViewer handed to a new session: the order, the state, the first steps, what comes next, rules and limits, the points open with the operator
- 2026-12-04 · FINDING_design-kit-findings-list_2026-12-04.md · FINDING · open (runbook O-8) · the Design Kit findings recorded across the program, 30 rows with each state against the Kit's tags (13 open, 17 fixed), kept for the operator's next Kit release (Q-C2-455)
- 2026-12-03 · HANDOVER_master-rework-close_2026-12-03.md · HANDOVER · open · master rework close (R-5, Phase C runbook S1-4): the owed acts S1-1…S1-3 and O-2 with commit lines, the final state of the seven repositories, open items by owner, the continuation fence naming the Phase C runbook §3.3 (S2-1 re-verification plans, then the S2-2 batch runs)
- 2026-10-14 · HANDOVER_master-rework-hand-back_2026-10-14.md · HANDOVER · closed 2026-12-03 at R-5 (continued by HANDOVER_master-rework-close_2026-12-03.md) · master rework hand-back (step C1-4): what every lane did with commit lines, the seven heads at kit 0.3.0 / Design Kit 1.11.0, held names, open items by owner (gates G-a-1/G-b-1/G-c-1, Q-G-10, owed item 18, Phase C decisions, the veto list, owed acts), the continuation fence and Phase C's first act (Server SV1-B08 via §H.8)
- 2026-10-13 · HANDOVER_repo-hygiene-pilot-closeout_2026-10-13.md · HANDOVER · open · M-8 closing pass of the repo-hygiene track (master-rework B3-1): seven repositories verified pass with holds, post-migration census diffed, migration record written; 30 held names and one held set folder by group and releaser; the M-9 set of seven names for B3-4; the kit-changelog lessons owed (master runbook item 17)
- 2026-09-17 · FINDING_kit-exempt-tree-cannot-retire-on-rename_2026-09-17.md · FINDING · resolved by K-7 (kit 0.3.0, 2026-10-13; master rework step K-2) · kit 0.2.1 checks exempt-tree/exempt-subfolder existence when the line folds and has no release for them, so an exempt path moved by git mv fails record for ever, and held-name cannot name a folder; M-7 held the Workspace restructure set under its current name instead of stopping; kit patch K-7 proposed, M-9 releases the set
- 2026-09-16 · FINDING_kit-release-after-move-fails-record_2026-09-16.md · FINDING · resolved by K-6 (kit 0.2.1) · kit 0.1.0/0.2.0 checks held-name existence before a later release folds, so a hold ended by a git mv always fails record; M-1 stopped uncommitted, kit patch K-6 (0.2.1) proposed before M-1 resumes
- 2026-09-16 · FINDING_kit-proof-floor-blocks-suite-anchoring_2026-09-16.md · FINDING · resolved by K-5 (kit 0.2.0) · kit 0.1.0's prompt file floor (≥ 1) makes A-2…A-7 unreachable (empty planning roots); kit patch proposed before A-2 resumes
- 2026-09-15 · HANDOVER_batch-package-schema-drift_2026-09-15.md · HANDOVER · open, held against rename (D-2026-09-16-03) · batch-package schema drift across the PlantLibrary suites, Requires lint, instance-2 state — the onboarding track's starting point; moved here from the repository root at M-1 (2026-09-16)

## Renamed 2026-09-16

| old name | new name |
|---|---|
| `../HANDOVER_batch-package-schema-drift_2026-09-15.md` (repository root) | `HANDOVER_batch-package-schema-drift_2026-09-15.md` — moved by `git mv` at `M-1`, basename unchanged (`G0` Q4); **held** — cited by `onboarding/PROMPTS_conductor-onboarding-runbook_2026-09-15.md:5` (group onboarding-runbook; the citation is by basename and still resolves). Target on release: `HANDOVER_batch-package-schema-drift_2026-09-15.md` (unchanged). `D-2026-09-16-03` |

