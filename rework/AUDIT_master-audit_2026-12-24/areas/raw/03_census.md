# 03 — Document census

Dispositions: `G:\Programmierung\_orchestrator_cr\audit\PlantLibrary\areas\03_dispositions.csv` (2,412 rows, all 10,416 tracked files covered).
Script: `G:\Programmierung\PlantLibrary\.tmp\audit-2026-12-24\census\census.py` (ordered rules, first match wins). Read-only run. No tracked file was changed.

## Read

| Repository | Commit | Tracked files |
|---|---|---|
| superproject | 47eeb12 | 236 |
| PlantLibrary_Workspace | 7acd725 | 1,177 |
| PlantLibrary_SharedContracts | 7480e95 | 1,502 |
| PlantLibrary_Server | aa22445 | 321 |
| PlantLibrary_PyApp | fea9084 | 1,997 |
| PlantLibrary_Dashboard | 9e42a4f | 2,489 |
| PlantLibrary_AndroidApp | ece9c0e | 2,694 |

- **Read whole:** `_RULES.md`; `rework/INDEX.md`; `handovers/INDEX.md`; the open-questions register; the unplanned backlog; Workspace `README.md`, `REPOSITORY_MAP.md`, `docs/INDEX.md`, `docs/proposals/INDEX.md`; superproject `CONSUMED_HYGIENE.md`.
- **Sampled:** the deferred-validations register and other register heads; package `STATE.md` heads; three PyApp module notes; system description README; parts of the hygiene checker and of `check-parity.mjs`.
- **Not read:** most documents (their disposition comes from path rules); evidence folders; binaries; databases; `.env` values; generated clients; design canon; most journal and validation files.
- **How citers were counted:** text match on tracked files of all seven repositories. A dated file by its bare name, else by the shortest unique path suffix. Relative links inside moved files were **not** measured; many will break.

## Where the fixed rules do not fit

1. **Date-first names fail the hygiene check.** `scripts/hygiene/repo_hygiene_check.py:94-111` accepts `<TYPE>_<topic>_<YYYY-MM-DD>.md` only (`HANDOVER|FINDING` anywhere-date in handover roots). It names-checks every `.md` directly in a declared root. The checker comes from the read-only kit. Choices: change the kit; or do not declare the new `docs/*` folders as roots; or keep the old name form. The installed `CLAUDE.md` rule block states the old form too.
2. **18 dated files inside live packages keep the old form** (rule "all inside stays"), in hygiene roots that require it. So two name forms will exist.
3. **PyApp `GUI/` is partly live.** `CLAUDE.md:76-80,349` bind `GUI/GUI_CONTEXT_INDEX.md` and `GUI/COMMON_GUI_CHANGE_PROTOCOL.md`. The live guide files **move** to `docs/guide/gui/`. Screen structures and their index go to `docs/archive/GUI/`.
4. **PyApp `Documentation/` is no longer opened at run time.** Commit eef6219 (PYDM1-B20) removed `_open_user_guide`, which opened `Documentation/PlantLibraryGUI_GPT_V3.md`. The hygiene record that names `main_window.py:1517` is out of date. All of `Documentation/` is archived. Still in the way: `tests/test_repo_hygiene.py:71,100` requires the folder; `CLAUDE.md:195` cites a file in it.
5. **`backend/` takes `Dockerfile` and `docker-compose.yml` with it.** Both serve only `backend/`. This goes against "build files keep".
6. **Dashboard `references/` stays.** The live `Design_Migration_V1` cites it (`Screen_Structure_Index.md:40`, `Screen_Structure_add_plant.md:6`). It is not one of the target folders.
7. **Skill mirrors cannot just be removed.** `scripts/design/check-parity.mjs` (CI, `design-conformance.yml:119`) requires the four mirrors of `design-gate`, `design-audit`, `gallery-governance`, `impeccable`, unless the mirror is listed in `design/conformance/frozen_runtimes.txt` (today only `.codex`). Add `.agents` and `.github` in the same commit. `.github/hooks/impeccable.json` runs `.github/skills/impeccable/scripts/hook.mjs`; PyApp `.codex/hooks.json` runs the `.agents` copy of it.
8. **The GUI methodology is still cited** by `Design_Migration_V1` packages and by the Design Kit (`METHODOLOGY_SOURCE.md`, `wizard/emit-configuration.mjs:878`). It is archived as the rule says. The kit path will go stale.
9. **Names kept inside archived trees.** Archived packages and methodology trees keep inner names. Example: `HANDOVER_PROMPT12_2026-09-04.md` stays in the old form.
10. **Module notes.** 19 `app/**/*.md` (the hygiene record says 18). Sampled three: `usda_plants_provider.md` and `ai_extraction_service.md` are current; `main_window.md` is stale (it calls `Actions` an inner class, it is `app/gui/actions.py:11`; "no public API" is false). Unread: four notes are archived because their module got 15 or more commits after the note (`admin_review_view`, `plant_detail_view`, `plant_list_view`, `step2_choose_match`); 13 are kept (0–5 commits after). These 17 are a guess from git history, not a content check. The only citers are mostly `.docpipeline/` and live package files. `CLAUDE.md:252` states the rule "module docs live next to the source file".
11. **"One row per document" is not per file everywhere.** Harness folders (`.claude`, `.codex`, `.agents`, `.github`), `design/`, `generated/`, evidence folders, product source and tests are **group rows**. They hold 1,580 files with a document extension (harness 596, design 464, generated 280, evidence 217, other 23).

## Counts

"Documents" uses the definition in limit 11. Cells are `csv rows / files / MB on disk`.

| Repository | Files | Documents | CSV rows | keep | move | archive | remove-copy | check |
|---|---|---|---|---|---|---|---|---|
| superproject | 236 | 65 | 92 | 30/173/2.0 | 7/7/0.1 | 55/56/3.8 | 0 | 0 |
| Workspace | 1,177 | 464 | 492 | 62/460/14.4 | 159/179/2.4 | 268/534/28.6 | 3/4/0.0 | 0 |
| SharedContracts | 1,502 | 117 | 142 | 130/1489/22.6 | 0 | 10/10/0.1 | 2/3/0.0 | 0 |
| Server | 321 | 134 | 156 | 133/297/2.8 | 11/11/0.0 | 10/10/0.1 | 2/3/0.0 | 0 |
| PyApp | 1,997 | 604 | 664 | 479/1586/36.0 | 15/15/0.0 | 157/192/5.7 | 10/201/4.4 | 3/3/0.0 |
| Dashboard | 2,489 | 406 | 453 | 429/2274/112.5 | 4/4/0.0 | 10/10/0.1 | 10/201/4.4 | 0 |
| AndroidApp | 2,694 | 370 | 413 | 379/2203/125.6 | 12/12/0.1 | 12/278/20.5 | 10/201/4.4 | 0 |
| **Total** | **10,416** | **2,160** | **2,412** | **1642/8482/316.0** | **208/228/2.7** | **522/1090/58.9** | **37/613/13.2** | **3/3/0.0** |

- Total on disk: 390.8 MB. No in-place `rename` rows. The 65 dated files and sets that move get the date-first name as part of the move.
- Documents by action: keep 1,454, archive 499, move 207. So **706 documents get a new path**.

| Repository | keep | archive | move |
|---|---|---|---|
| superproject | 6 | 52 | 7 |
| Workspace | 45 | 261 | 158 |
| SharedContracts | 108 | 9 | 0 |
| Server | 114 | 9 | 11 |
| PyApp | 442 | 147 | 15 |
| Dashboard | 392 | 10 | 4 |
| AndroidApp | 347 | 11 | 12 |

**Files that cite a moved or archived document** (distinct files). "Record" = live-package validation, journal, decisions, and `HYGIENE_DECISIONS.md`. The brief counts these as live; they are records and should not be edited.

| Repository of the citing file | live | record | history |
|---|---|---|---|
| superproject | 27 | 1 | 62 |
| Workspace | 96 | 11 | 244 |
| SharedContracts | 83 | 14 | 11 |
| Server | 72 | 20 | 10 |
| PyApp | 168 | 67 | 87 |
| Dashboard | 108 | 63 | 11 |
| AndroidApp | 74 | 55 | 17 |
| **Total** | **628** | **231** | **442** |

### Folders that move, with citers

| Folder or name | files that move | live | record | history | by repository |
|---|---|---|---|---|---|
| `sp rework/` | 35 | 107 | 56 | 10 | an27 py31 sc20 sp17 sv15 wd45 ws18 |
| `sp onboarding/` | 4 | 2 | 3 | 25 | py1 sp28 sv1 |
| `sp repo-hygiene/` | 8 | 18 | 7 | 22 | an4 py4 sc4 sp21 sv3 wd3 ws8 |
| `sp handovers/ (root)` | 9 | 1 | 7 | 19 | an1 py1 sc1 sp20 sv1 wd1 ws2 |
| `sp reviews/` | 1 | 7 | 1 | 3 | sp11 |
| `ws MVP_Reconciliation/` | 8 | 22 | 8 | 24 | an6 py3 sc2 sp15 sv5 wd4 ws19 |
| `ws strategy/` | 18 | 24 | 1 | 78 | an9 py16 sc8 sp16 sv14 wd9 ws31 |
| `ws system_description/` | 141 | 35 | 8 | 51 | an5 py3 sc4 sp21 sv11 wd7 ws43 |
| `ws methodology/GUI_Improvement_Methodology` | 74 | 32 | 12 | 46 | an8 py19 sc2 sp16 wd7 ws38 |
| `ws methodology/Design_Template_Initiative` | 47 | 4 | 3 | 18 | py3 sp17 wd3 ws2 |
| `ws methodology/VALIDATION_METHODOLOGY.md` | 1 | 15 | 10 | 6 | an6 py1 sc4 sp4 sv3 wd3 ws10 |
| `ws prompts/` | 7 | 8 | 6 | 19 | an3 py3 sp10 wd3 ws14 |
| `ws docs/proposals/` | 62 | 73 | 10 | 19 | an10 py18 sc19 sp18 sv8 wd19 ws10 |
| `ws System_Integration_MVP` | 284 | 44 | 7 | 60 | an7 py16 sc2 sp23 sv7 wd7 ws49 |
| `ws System_Tooling` | 14 | 7 | 1 | 20 | sp18 ws10 |
| `ws System_Design_Architecture` | 18 | 57 | 13 | 47 | an14 py10 sc15 sp33 wd12 ws33 |
| `ws Server_VM_Setup` | 3 | 2 | 1 | 9 | sp8 ws4 |
| `ws docs/local_development.md` | 1 | 3 | 1 | 9 | sp7 ws6 |
| `ws REPOSITORY_MAP.md` | 1 | 4 | 1 | 11 | sp5 ws11 |
| `py Documentation/` | 48 | 12 | 4 | 40 | py29 sc1 sp15 sv1 ws10 |
| `py GUI/` | 50 | 68 | 25 | 16 | py102 sp5 wd1 ws1 |
| `py backend/` | 28 | 9 | 1 | 24 | py34 |
| `py .docpipeline/ + run_docs_pipeline.sh` | 5 | 2 | 1 | 14 | py10 sp5 ws2 |
| `py .vscode/DRIVER_*` | 3 | 1 | 0 | 0 | py1 |
| `py implementation/Archive_PreMVP` | 64 | 31 | 3 | 24 | py32 sp19 ws7 |
| `py implementation/MVP` | 1 | 3 | 1 | 1 | py5 |
| `sv implementation/MVP` | 10 | 12 | 3 | 4 | sp3 sv14 ws2 |
| `sc implementation/MVP` | 10 | 6 | 2 | 2 | sc9 sp1 |
| `wd implementation/MVP` | 9 | 11 | 3 | 5 | sp4 wd15 |
| `an implementation/MVP` | 278 | 22 | 13 | 10 | an26 sp7 sv4 ws8 |
| skill/agent `design-adoption` | - | 10 | 9 | 29 | an5 py5 sc1 sp22 wd5 ws10 |
| skill/agent `validate-real-stack` | - | 12 | 27 | 53 | an18 py13 sc5 sp28 sv5 wd11 ws12 |
| skill/agent `real-stack-validator` | - | 1 | 9 | 13 | py8 sp12 wd1 ws2 |

### Frozen harness (`AGENTS.md`, `.codex/**`): kept, "frozen (Q-G-09 (a))"

| Repository | Files | Bytes | Byte-equal to a `.claude/**` file |
|---|---|---|---|
| superproject | 60 | 711,311 | 41 (582,983 B) |
| Workspace | 13 | 78,012 | 3 |
| SharedContracts | 13 | 78,111 | 3 |
| Server | 13 | 78,744 | 3 |
| PyApp | 17 | 146,906 | 5 |
| Dashboard | 112 | 2,274,634 | 101 (2,184,132 B) |
| AndroidApp | 16 | 119,161 | 5 |
| **Total** | **244** | | |

## Today's top level and the target top level

`NOW.md` is not counted.

**superproject: 16 → 11**
- Before: `.agents/ .claude/ .codex/ .github/ .gitignore .gitmodules AGENTS.md CLAUDE.md archive/ handovers/ hygiene/ onboarding/ repo-hygiene/ reviews/ rework/ scripts/`
- After: `.agents/ .claude/ .codex/ .github/ .gitignore .gitmodules AGENTS.md CLAUDE.md docs/ hygiene/ scripts/`

**Workspace: 19 → 12**
- Before: `.claude/ .codex/ .github/ .gitignore AGENTS.md CLAUDE.md MVP_Reconciliation/ README.md REPOSITORY_MAP.md SW_Development.code-workspace archive/ docs/ hygiene/ implementation/ methodology/ prompts/ scripts/ strategy/ system_description/`
- After: `.claude/ .codex/ .github/ .gitignore AGENTS.md CLAUDE.md README.md SW_Development.code-workspace docs/ hygiene/ implementation/ scripts/`

**SharedContracts: 22 → 23**
- Before: `.claude/ .codex/ .gitattributes .github/ .gitignore AGENTS.md CLAUDE.md CONTRACT_VERSION.md README.md api-examples/ design-tokens/ design/ generated/ hygiene/ implementation/ openapi/ openapitools.json page-contracts/ schemas/ scripts/ sync-contracts/ tests/`
- After: the same plus `docs/` (for the archived MVP package).

**Server: 17 → 17**
- Before and after: `.claude/ .codex/ .github/ .gitignore AGENTS.md CLAUDE.md README.md alembic.ini app/ deploy/ docs/ hygiene/ implementation/ openapi/ pyproject.toml scripts/ tests/`

**PyApp: 32 → 26**
- Before: `.agents/ .claude/ .codex/ .docpipeline/ .env.example .gitattributes .github/ .gitignore .impeccable/ .vscode/ AGENTS.md CLAUDE.md DESIGN.md Dockerfile Documentation/ GUI/ PRODUCT.md alembic.ini app/ backend/ deploy/ design/ docker-compose.yml hygiene/ implementation/ main.py package.json pyproject.toml resources/ run_docs_pipeline.sh scripts/ tests/`
- After: `.agents/ .claude/ .codex/ .env.example .gitattributes .github/ .gitignore .impeccable/ .vscode/ AGENTS.md CLAUDE.md DESIGN.md PRODUCT.md alembic.ini app/ deploy/ design/ docs/ hygiene/ implementation/ main.py package.json pyproject.toml resources/ scripts/ tests/`

**Dashboard: 33 → 31**
- Before: `.agents/ .claude/ .codex/ .gitattributes .github/ .gitignore .impeccable/ .prettierignore .prettierrc.json AGENTS.md CLAUDE.md DESIGN.md PRODUCT.md README.md RUN_DASHBOARD design/ docs/ e2e/ eslint.config.js hygiene/ implementation/ index.html package-lock.json package.json playwright.config.ts public/ references/ scripts/ src/ tests/ tsconfig.generated.json tsconfig.json vite.config.ts`
- After: the same without `.agents/` and `RUN_DASHBOARD`.

**AndroidApp: 27 → 26**
- Before: `.agents/ .claude/ .codex/ .gitattributes .github/ .gitignore .idea/ .impeccable/ AGENTS.md CLAUDE.md DESIGN.md PRODUCT.md README.md app/ build.gradle.kts core/ design/ docs/ feature/ gradle.properties gradle/ gradlew gradlew.bat hygiene/ implementation/ scripts/ settings.gradle.kts`
- After: the same without `.agents/`.

**Where packages go.** `implementation/` keeps `QUEUE.md`, `README.md` and live packages. Closed MVP packages (all `STATE` say "MVP-archive (frozen 2026-07-10)"): PyApp 1 file, Server 10, SharedContracts 10, Dashboard 9, AndroidApp 278; PyApp `Archive_PreMVP` 64. All go to `docs/archive/packages/`. Workspace `System_Design_Architecture`, `System_Tooling`, `System_Integration_MVP` go there too. `Server_VM_Setup` has no state file; it is an MVP-era guide, superseded by Server `deploy/SETUP_GUIDE.md`.

**Registers.**
- `REGISTER_open-questions` → `docs/plans/`. The driver reads it (see below).
- `REGISTER_deferred-validations` → `docs/plans/`: its own State column has open lines (132 planned, 52 deferred, 14 proposed, 2 gated, 1 blocked, 3 done, 1 other). **It is stale.** A cross-check against package row status shows: of planned, 57 all done, 54 with open rows, 21 not resolvable; of deferred, 31 done, 20 with no row, 1 open; of proposed, 13 with no row, 1 done. The lead may choose to archive it after checking the unresolvable lines.
- `REGISTER_unplanned-backlog` → `docs/plans/`: UB-01 (cleartext HTTP) and UB-03 (Gradle 9) still have no row.
- Design-kit findings list → `docs/audits/`: 11 of 28 open, at Kit v1.19.0 (still the newest tag). The three hygiene-kit findings → archive (resolved in kit v0.3.0).

## Dated files and sets

65 files and set folders move. Citers are files: live plus record / history.

| Current path | New path | citers live+record / history | by repository |
|---|---|---|---|
| `PlantLibrary_Workspace/docs/PROPOSAL_fable5-business-gtm_2026-07-11/` (11 files) | `PlantLibrary_Workspace/docs/plans/2026-07-11_PROPOSAL_fable5-business-gtm/` | 2+1 / 4 | sp5 ws2 |
| `PlantLibrary_Workspace/docs/PROPOSAL_fable5-product-strategy-v1_2026-07-11/` (7 files) | `PlantLibrary_Workspace/docs/plans/2026-07-11_PROPOSAL_fable5-product-strategy-v1/` | 7+1 / 5 | sp5 ws8 |
| `PlantLibrary_Workspace/docs/PROPOSAL_fable5-product-strategy-v2_2026-07-11/` (5 files) | `PlantLibrary_Workspace/docs/plans/2026-07-11_PROPOSAL_fable5-product-strategy-v2/` | 2+1 / 7 | sp5 ws5 |
| `PlantLibrary_Workspace/docs/proposals/PROPOSAL_garden-planner_2026-10-14/` (46 files) | `PlantLibrary_Workspace/docs/plans/2026-10-14_PROPOSAL_garden-planner/` | 79+4 / 2 | an10 py19 sc20 sp3 sv7 wd20 ws6 |
| `PlantLibrary_Workspace/docs/proposals/PROPOSAL_repo-restructure-mvp-v1-split_2026-07-15/` (12 files) | `PlantLibrary_Workspace/docs/archive/proposals/2026-07-15_PROPOSAL_repo-restructure-mvp-v1-split/` | 6+6 / 9 | an2 py2 sc2 sp7 sv2 wd2 ws4 |
| `PlantLibrary_Workspace/docs/EVIDENCE_garden-apps-13-products_2026-07-11.md` | `PlantLibrary_Workspace/docs/evidence/2026-07-11_EVIDENCE_garden-apps-13-products.md` | 2+1 / 4 | sp3 ws4 |
| `PlantLibrary_Workspace/docs/EVIDENCE_garden-apps-4-products_2026-07-11.md` | `PlantLibrary_Workspace/docs/evidence/2026-07-11_EVIDENCE_garden-apps-4-products.md` | 1+1 / 3 | sp3 ws2 |
| `PlantLibrary_Workspace/docs/PROMPT_fable5-business-gtm-proposal_2026-07-11.md` | `PlantLibrary_Workspace/docs/archive/prompts/2026-07-11_PROMPT_fable5-business-gtm-proposal.md` | 1+1 / 3 | sp3 ws2 |
| `PlantLibrary_Workspace/docs/PROMPT_fable5-system-strategy-proposal_2026-07-11.md` | `PlantLibrary_Workspace/docs/archive/prompts/2026-07-11_PROMPT_fable5-system-strategy-proposal.md` | 1+1 / 3 | sp3 ws2 |
| `PlantLibrary_Workspace/docs/proposals/PROPOSAL_enrichment-v2_2026-07-10.md` | `PlantLibrary_Workspace/docs/plans/2026-07-10_PROPOSAL_enrichment-v2.md` | 2+1 / 3 | sp4 ws2 |
| `PlantLibrary_Workspace/docs/proposals/PROPOSAL_garden-designer_2026-07-10.md` | `PlantLibrary_Workspace/docs/archive/proposals/2026-07-10_PROPOSAL_garden-designer.md` | 8+1 / 5 | py1 sc1 sp5 sv1 wd1 ws5 |
| `PlantLibrary_Workspace/implementation/Server_VM_Setup/PROMPT_docker-desktop-audit-migration_2026-07-10.md` | `PlantLibrary_Workspace/docs/archive/packages/Server_VM_Setup/2026-07-10_PROMPT_docker-desktop-audit-migration.md` | 0+1 / 5 | sp3 ws3 |
| `PlantLibrary_Workspace/methodology/Design_Template_Initiative/HANDOVER_PROMPT12_2026-09-04.md` | `PlantLibrary_Workspace/docs/archive/methodology/Design_Template_Initiative/HANDOVER_PROMPT12_2026-09-04.md` | 0+0 / 2 | ws2 |
| `handovers/FINDING_design-kit-findings-list_2026-12-04.md` | `docs/audits/2026-12-04_FINDING_design-kit-findings-list.md` | 1+0 / 1 | sp2 |
| `handovers/FINDING_kit-exempt-tree-cannot-retire-on-rename_2026-09-17.md` | `docs/archive/2026-09_repo-hygiene/2026-09-17_FINDING_kit-exempt-tree-cannot-retire-on-rename.md` | 2+1 / 13 | sp14 ws2 |
| `handovers/FINDING_kit-proof-floor-blocks-suite-anchoring_2026-09-16.md` | `docs/archive/2026-09_repo-hygiene/2026-09-16_FINDING_kit-proof-floor-blocks-suite-anchoring.md` | 1+6 / 4 | an1 py1 sc1 sp5 sv1 wd1 ws1 |
| `handovers/FINDING_kit-release-after-move-fails-record_2026-09-16.md` | `docs/archive/2026-09_repo-hygiene/2026-09-16_FINDING_kit-release-after-move-fails-record.md` | 1+7 / 4 | an1 py1 sc1 sp6 sv1 wd1 ws1 |
| `handovers/HANDOVER_batch-package-schema-drift_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_HANDOVER_batch-package-schema-drift.md` | 1+1 / 13 | sp15 |
| `handovers/HANDOVER_master-rework-close_2026-12-03.md` | `docs/archive/2026-10_master-rework/2026-12-03_HANDOVER_master-rework-close.md` | 1+0 / 2 | sp3 |
| `handovers/HANDOVER_master-rework-hand-back_2026-10-14.md` | `docs/archive/2026-10_master-rework/2026-10-14_HANDOVER_master-rework-hand-back.md` | 1+0 / 2 | sp3 |
| `handovers/HANDOVER_repo-hygiene-pilot-closeout_2026-10-13.md` | `docs/archive/2026-09_repo-hygiene/2026-10-13_HANDOVER_repo-hygiene-pilot-closeout.md` | 1+0 / 4 | sp5 |
| `onboarding/AUDIT_skill-assumptions_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_AUDIT_skill-assumptions.md` | 3+2 / 14 | py3 sp15 sv1 |
| `onboarding/PROMPTS_conductor-onboarding-runbook_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_PROMPTS_conductor-onboarding-runbook.md` | 2+8 / 26 | an1 py1 sc1 sp28 sv2 wd1 ws2 |
| `onboarding/REGISTER_package-census_2026-09-15.md` | `docs/archive/2026-09_conductor-onboarding/2026-09-15_REGISTER_package-census.md` | 0+1 / 16 | sp17 |
| `repo-hygiene/AUDIT_migration-record_2026-10-13.md` | `docs/archive/2026-09_repo-hygiene/2026-10-13_AUDIT_migration-record.md` | 0+0 / 3 | sp3 |
| `repo-hygiene/MATRIX_rename-map_2026-09-16.md` | `docs/archive/2026-09_repo-hygiene/2026-09-16_MATRIX_rename-map.md` | 17+7 / 15 | an4 py4 sc4 sp13 sv3 wd3 ws8 |
| `repo-hygiene/PROMPTS_repo-hygiene-track-runbook_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_PROMPTS_repo-hygiene-track-runbook.md` | 0+7 / 16 | an1 py1 sc1 sp17 sv1 wd1 ws1 |
| `repo-hygiene/PROMPT_kit-bootstrap-session_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_PROMPT_kit-bootstrap-session.md` | 0+0 / 10 | sp10 |
| `repo-hygiene/REGISTER_hygiene-harness-inventory_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_REGISTER_hygiene-harness-inventory.md` | 0+0 / 4 | sp4 |
| `repo-hygiene/REGISTER_target-corpus-census_2026-09-15.md` | `docs/archive/2026-09_repo-hygiene/2026-09-15_REGISTER_target-corpus-census.md` | 0+0 / 9 | sp9 |
| `repo-hygiene/REGISTER_target-corpus-census_2026-10-13.md` | `docs/archive/2026-09_repo-hygiene/2026-10-13_REGISTER_target-corpus-census.md` | 0+0 / 4 | sp4 |
| `rework/AUDIT_batch-packages_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_batch-packages.md` | 6+9 / 9 | an4 py3 sc1 sp9 sv1 wd3 ws3 |
| `rework/AUDIT_corpus-census-androidapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-androidapp.md` | 0+0 / 3 | sp3 |
| `rework/AUDIT_corpus-census-dashboard_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-dashboard.md` | 0+0 / 3 | sp3 |
| `rework/AUDIT_corpus-census-pyapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-pyapp.md` | 0+0 / 3 | sp3 |
| `rework/AUDIT_corpus-census-server_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-server.md` | 1+0 / 3 | sp3 sv1 |
| `rework/AUDIT_corpus-census-sharedcontracts_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-sharedcontracts.md` | 0+0 / 4 | sp4 |
| `rework/AUDIT_corpus-census-superproject_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-superproject.md` | 1+1 / 5 | sp7 |
| `rework/AUDIT_corpus-census-workspace_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_corpus-census-workspace.md` | 0+2 / 4 | sp5 ws1 |
| `rework/AUDIT_design-kit-and-methodology_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_design-kit-and-methodology.md` | 2+3 / 7 | an2 py1 sp6 wd2 ws1 |
| `rework/AUDIT_git-structure_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_git-structure.md` | 0+0 / 5 | sp5 |
| `rework/AUDIT_gui-current-state-androidapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_gui-current-state-androidapp.md` | 4+2 / 6 | an6 sp6 |
| `rework/AUDIT_gui-current-state-dashboard_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_gui-current-state-dashboard.md` | 5+3 / 6 | sp6 wd8 |
| `rework/AUDIT_gui-current-state-pyapp_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_gui-current-state-pyapp.md` | 4+1 / 5 | py5 sp5 |
| `rework/AUDIT_harnesses-and-scripts_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_harnesses-and-scripts.md` | 0+0 / 5 | sp5 |
| `rework/AUDIT_instructions-reconciliation-blueprint_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_instructions-reconciliation-blueprint.md` | 0+6 / 5 | an1 py1 sc1 sp4 sv1 wd1 ws2 |
| `rework/AUDIT_runbook-conventions_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_runbook-conventions.md` | 0+0 / 4 | sp4 |
| `rework/AUDIT_skills-and-agents_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_AUDIT_skills-and-agents.md` | 0+4 / 4 | an1 py1 sp5 wd1 |
| `rework/EVIDENCE_bind-proof_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_bind-proof.md` | 0+0 / 3 | sp3 |
| `rework/EVIDENCE_design-gate-pack_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_design-gate-pack.md` | 4+0 / 3 | an1 py1 sc1 sp3 wd1 |
| `rework/EVIDENCE_design-readiness_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_design-readiness.md` | 2+0 / 3 | py1 sp3 wd1 |
| `rework/EVIDENCE_harness-guards_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_EVIDENCE_harness-guards.md` | 1+0 / 2 | sp3 |
| `rework/EVIDENCE_process-canary_2026-12-23.md` | `docs/evidence/2026-12-23_EVIDENCE_process-canary.md` | 0+0 / 2 | sp2 |
| `rework/PROMPTS_continuation-runbook_2026-12-14.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md` | 23+12 / 4 | an5 py6 sc4 sp10 sv4 wd6 ws4 |
| `rework/PROMPTS_gui-rework-runbook_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_gui-rework-runbook.md` | 7+3 / 4 | an3 py3 sp4 wd4 |
| `rework/PROMPTS_master-rework-runbook_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_master-rework-runbook.md` | 8+7 / 25 | an1 py2 sc1 sp27 sv2 wd1 ws6 |
| `rework/PROMPTS_phase-c-runbook_2026-12-03.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-03_PROMPTS_phase-c-runbook.md` | 5+1 / 5 | an1 py1 sc1 sp6 wd2 |
| `rework/PROMPT_master-rework-kickoff_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_PROMPT_master-rework-kickoff.md` | 3+1 / 12 | an1 sp14 wd1 |
| `rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md` | 18+0 / 5 | an2 py2 sc2 sp11 sv2 wd2 ws2 |
| `rework/REGISTER_conductor-reuse-candidates_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_REGISTER_conductor-reuse-candidates.md` | 3+2 / 6 | sc1 sp7 sv1 wd1 ws1 |
| `rework/REGISTER_deferred-validations_2026-10-13.md` | `docs/plans/2026-10-13_REGISTER_deferred-validations.md` | 30+10 / 14 | an7 py8 sc4 sp14 sv4 wd12 ws5 |
| `rework/REGISTER_open-questions_2026-12-22.md` | `docs/plans/2026-12-22_REGISTER_open-questions.md` | 13+1 / 1 | an2 py3 sc1 sp3 sv1 wd3 ws2 |
| `rework/REGISTER_operator-questions_2026-10-13.md` | `docs/archive/2026-10_master-rework/2026-10-13_REGISTER_operator-questions.md` | 55+35 / 13 | an13 py15 sc17 sp18 sv10 wd20 ws10 |
| `rework/REGISTER_unplanned-backlog_2026-10-13.md` | `docs/plans/2026-10-13_REGISTER_unplanned-backlog.md` | 2+1 / 4 | sc1 sp5 ws1 |
| `rework/SNAPSHOT_phase-c-status_2026-12-14.md` | `docs/archive/2026-12_phase-c-and-process/2026-12-14_SNAPSHOT_phase-c-status.md` | 0+0 / 4 | sp4 |

**Dated names that stay** (inside live packages or frozen trees that do not move):

| Folder | files |
|---|---|
| `PlantLibrary_AndroidApp/implementation/System_V1_Implementation/proposal/` | 1 |
| `PlantLibrary_Dashboard/implementation/Design_Migration_V1/proposal/` | 2 |
| `PlantLibrary_Dashboard/implementation/System_V1_Implementation/planning/` | 3 |
| `PlantLibrary_Dashboard/implementation/System_V1_Implementation/proposal/` | 2 |
| `PlantLibrary_PyApp/implementation/Design_Migration_V1/proposal/` | 1 |
| `PlantLibrary_PyApp/implementation/System_V1_Implementation/planning/` | 1 |
| `PlantLibrary_PyApp/implementation/System_V1_Implementation/proposal/` | 2 |
| `PlantLibrary_Server/implementation/System_V1_Implementation/planning/` | 4 |
| `PlantLibrary_Server/implementation/System_V1_Implementation/proposal/` | 1 |
| `PlantLibrary_SharedContracts/implementation/System_V1_Implementation/proposal/` | 1 |

### Dated-looking names that do not match the pattern (documents)

- **Version suffix `_V<n>`: 24** (23 archive, 1 keep). Archive: 13 in PyApp `Documentation/`; `Archive_PreMVP/Prompts/Create_Cross_Platform_Implementation_Plan_V2.md`; Workspace `MVP_Reconciliation/04_MVP_TO_V1_PROPOSAL.md`, `06_V1_KICKOFF_PROMPT.md`; `Design_Template_Initiative/PROMPTS/01_APPLY_METHODOLOGY_V4_UPGRADE.md`; `GUI_Improvement_Methodology/MIGRATION_NOTES_FROM_V2_V3.md`, `..._V3_V4.md`; `prompts/reference/{BATCH_PLAN,DRIVER_SCRIPT,TASK_CHECKLIST,TASK_CONTEXT}_V3.md`. Keep: Workspace `proposal/00_V1_SYSTEM_PROPOSAL.md`.
- **Date at the end, other prefix: 11.** Archive 4: `AN-B09_Handoff_2026-07-09.md`, `04_APPROVED_DESIGN_REVISION_2026-07-10.md`, `MVP_VALIDATION_GAP_CLOSURE_HANDOVER_2026-07-15.md`, `PROCESS_IMPROVEMENTS_HANDOFF_2026-07-10.md`. Keep 7: `02_VALIDATION_METHODOLOGY_DECISIONS_2026-07-10.md`; five Server `SV-OPENAPI-0n_contract_review_2026-12-03.md`; PyApp `DESIGN_prose_recovered_2026-10-13.md`.
- **Other date inside the name: 16** (all keep).
- **Already date-first, no TYPE (journal notes): 115** (keep).
- **Month files `STATE_YYYY-MM`: 41** (keep).

## Moves that code or tools must follow

Lines are quoted from the commits above.

**Superproject scripts**
- `scripts/orchestrator/drive.py:21` — `Specified by section 6 of rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md.`
- `scripts/orchestrator/drive.py:57` — `QUESTIONS_PAGE = "rework/REGISTER_open-questions_2026-12-22.md"`
- `scripts/orchestrator/nightly.py:62` — `USER_DOC = "docs/local_android_test_environment.md"`
- `scripts/harness/check_batch_packages.py:63` — `"PlantLibrary_Workspace/implementation/System_Design_Architecture",`
- `scripts/harness/check_batch_packages.py:66` — `"PlantLibrary_Workspace/implementation/System_Integration_MVP",`
- `scripts/harness/check_batch_packages.py:67` — `"PlantLibrary_Workspace/implementation/System_Tooling",`
- `scripts/harness/check_batch_packages.py:68` — `"PlantLibrary_Workspace/strategy/Cross_Platform_Strategy",`
- `scripts/harness/check_batch_packages.py:69` — `"PlantLibrary_Workspace/system_description/PlantLibrary_System_Description",`
- `scripts/harness/check_batch_packages.py:74` — `("PlantLibrary_Workspace", "strategy"),`
- `scripts/harness/check_batch_packages.py:75` — `("PlantLibrary_Workspace", "system_description"),`
- `scripts/harness/check_package_newlines.py:62` — `("PlantLibrary_Workspace", "implementation/System_Design_Architecture"),`
- `scripts/harness/check_package_newlines.py:68` — `("PlantLibrary_Workspace", "implementation/System_Tooling"): "frozen Workspace package",`
- `scripts/harness/check_package_newlines.py:69` — `("PlantLibrary_Workspace", "strategy/"): "frozen Workspace strategy tree",`
- `scripts/harness/check_package_newlines.py:70` — `("PlantLibrary_Workspace", "system_description/"): "frozen Workspace system_description tree",`
- `scripts/harness/check_harness_parity.py:89` — `ALLOWED_SKILL_DIFFERENCES = frozenset({"validate-real-stack/SKILL.md"})`
- `scripts/harness/check_harness_parity.py:95` — `"validate-real-stack",`
- `scripts/harness/check_harness_parity.py:105` — `"PlantLibrary_Workspace": ("design-adoption", "gui-validation", "sync-contracts", "ui-ux-pro-max", "verify-stack", "webapp-test...`
- `scripts/harness/check_harness_parity.py:174` — `"skills/design-adoption/SKILL.md": "8859a6f3331b8ce483faf4647bd80c54b6379ed8980137b48c2140b89bb1212a",`
- `scripts/harness/check_harness_parity.py:218` — `"skills/validate-real-stack/SKILL.md": "a57993ba64f2c7d3fff3c86cb223798a30a2fe56b7b84a346ba9845a39bef7d9",`

**Skills and the bridge table**
- `.agents/README.md:45` — `| 'validate-real-stack' | '../.claude/skills/validate-real-stack' | '../.codex/skills/validate-real-stack' | runtime-adapted; s...`
- `.agents/README.md:49` — `| 'design-adoption' | '../.claude/skills/design-adoption' | '../.codex/skills/design-adoption' | frozen (2026-10-13, D-2026-10-...`
- `.agents/README.md:86` — `| 'design-adoption' | 'PlantLibrary_Workspace/.claude/skills/design-adoption' | '../.claude/skills/design-adoption' | refreshed...`
- `.claude/skills/security-audit/SKILL.md:23` — `'<root>/INDEX.md' in the same commit, where '<root>' is 'reviews/' unless`
- `.claude/skills/code-quality-review/SKILL.md:21` — `commit, where '<root>' is 'reviews/' unless the operator names another of`
- `.claude/skills/pathfinder/SKILL.md:39` — `commit, where '<root>' is 'reviews/' unless the operator names another of`
- `.claude/skills/android-validation/SKILL.md:34` — `'PlantLibrary_Server/docs/local_android_test_environment.md'.`
- `.claude/skills/android-validation/SKILL.md:47` — `'PlantLibrary_Server/docs/local_android_test_environment.md' — if anything`
- `.claude/skills/verify-stack/SKILL.md:21` — `'PlantLibrary_Server/docs/local_android_test_environment.md'.`
- `.claude/skills/verify-stack/SKILL.md:30` — `drifted, the authority is 'docs/local_android_test_environment.md' — fix the`

**PyApp**
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:46` — `".docpipeline",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:53` — `"backend",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:62` — `"Dockerfile",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:63` — `"docker-compose.yml",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:64` — `"run_docs_pipeline.sh",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:71` — `"Documentation",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:72` — `"GUI",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:99` — `"GUI",`
- `PlantLibrary_PyApp/tests/test_repo_hygiene.py:100` — `"Documentation",`
- `PlantLibrary_PyApp/tests/test_p0_config.py:10` — `return importlib.import_module("backend.config")`
- `PlantLibrary_PyApp/scripts/harness/regression_scope.py:287` — `IMPORTABLE_SOURCE_TREES = (("app/", ""), ("backend/", ""))`
- `PlantLibrary_PyApp/scripts/harness/regression_scope.py:351` — `RENAME_SCAN_PREFIXES = ("app/", "backend/", "tests/", "scripts/")`
- `PlantLibrary_PyApp/scripts/gate_known_format.txt:88` — `backend/config.py`
- `PlantLibrary_PyApp/pyproject.toml:37` — `backend = [`
- `PlantLibrary_PyApp/pyproject.toml:57` — `include = ["app*", "backend*"]`
- `PlantLibrary_PyApp/.github/workflows/ci.yml:25` — `- run: pytest tests/ -v --ignore=backend/tests -q`
- `PlantLibrary_PyApp/design/conformance/audit_exclude.txt:19` — `backend`
- `PlantLibrary_PyApp/design/conformance/audit_exclude.txt:28` — `Documentation`
- `PlantLibrary_PyApp/design/conformance/audit_exclude.txt:34` — `.docpipeline`
- `PlantLibrary_PyApp/.vscode/tasks.json:13` — `"${workspaceFolder}\\.vscode\\DRIVER_CLAUDE_ACT_RUN_REPEATEDLY.ps1",`
- `PlantLibrary_PyApp/.vscode/tasks.json:43` — `"${workspaceFolder}\\.vscode\\DRIVER_CODEX_ACT_RUN_REPEATEDLY.ps1",`
- `PlantLibrary_PyApp/app/gui/workers/login_worker.py:20` — `thread (see ''GUI/source_derived/Dialog_And_Interaction_Requirements_From_Source.md'':`
- `PlantLibrary_PyApp/CLAUDE.md:28` — `line. CI's '--ignore=backend/tests' names a path that does not exist here; do not copy it into a validation.`
- `PlantLibrary_PyApp/CLAUDE.md:76` — `Use 'GUI/GUI_CONTEXT_INDEX.md' as the entry point for GUI context. Do not read the full GUI folder unless the task explicitly r...`
- `PlantLibrary_PyApp/CLAUDE.md:78` — `Before implementing GUI changes, follow 'GUI/COMMON_GUI_CHANGE_PROTOCOL.md': update or confirm the relevant common GUI requirem...`
- `PlantLibrary_PyApp/CLAUDE.md:80` — `Keep root guidance compact. Place detailed reusable GUI rules in 'GUI/'.`
- `PlantLibrary_PyApp/CLAUDE.md:195` — `See 'Documentation/Cross_Platform_Proposal_V2.md' for the full specification. Summary of conventions that affect this codebase:`
- `PlantLibrary_PyApp/CLAUDE.md:199` — `The PC client ('app/') remains the primary deliverable. A 'backend/' directory (FastAPI + PostgreSQL) will live alongside 'app/...`
- `PlantLibrary_PyApp/CLAUDE.md:349` — `- 'GUI/COMMON_GUI_CHANGE_PROTOCOL.md' is binding for every 'app/gui/' edit.`
- `PlantLibrary_PyApp/CLAUDE.md:351` — `packages under 'implementation/Archive_PreMVP/' ('Improvements/Python_Client_Sync/', 'Archive/GUI_Improvements_V3/') —`
- `PlantLibrary_PyApp/PRODUCT.md:250` — `## 10. GUI/product workflow routing`

**Workspace and AndroidApp**
- `PlantLibrary_Workspace/scripts/bootstrap_all.ps1:2` — `# Verifies that every sibling suite folder listed in REPOSITORY_MAP.md exists.`
- `PlantLibrary_Workspace/scripts/bootstrap_all.sh:2` — `# Verifies that every sibling suite folder listed in REPOSITORY_MAP.md exists.`
- `PlantLibrary_Workspace/scripts/gate.toml:10` — `SDA = "implementation/System_Design_Architecture/validation"`
- `PlantLibrary_AndroidApp/CLAUDE.md:6` — `per-feature plans live in 'docs/' ('docs/README.md' is the index).`
- `PlantLibrary_AndroidApp/CLAUDE.md:8` — `Module map ('docs/module_architecture.md' is the full table): 'app/' — the shell ('MainActivity', the auth gate, the`
- `PlantLibrary_AndroidApp/CLAUDE.md:63` — `'../PlantLibrary_Server/docs/local_android_test_environment.md'). The sign-in form's defaults '10.0.2.2:8000' /`

**Also, without a single line:**
- **Gate `links` step** runs `check_markdown_links.py --root .` strictly. Moved relative links will make it red. Workspace `scripts/check_markdown_links_baseline.txt` has 15 lines, all under `methodology/` paths.
- **PyApp `ruff check .` and `ruff format --check .`** would lint `docs/archive/backend/*.py`. Add `extend-exclude`.
- **Every `hygiene/CONSUMED_HYGIENE.md` roots table.** Superproject: `repo-hygiene`, `onboarding`, `handovers`, `rework`, `reviews`. Workspace: `docs`, `docs/proposals`, `prompts`, `Server_VM_Setup`, SDA planning/proposal/handovers. A declared root that disappears is `root-missing`.
- **Root allowlist:** a new `docs/` needs a decision entry. **Exempt trees** must exist, so each moved one needs a `release` in the same commit.
- **Prompt-file floor:** a repository's planning and general roots must still hold as many `PROMPT_` files as the pin's floor. Moving prompts out of roots can break it.
- **App docstrings and tests** (12) cite `implementation/Archive_PreMVP/…`: `app/db/sync_hooks.py:3`, migration `0010:3`, sync-conflict dialogs, `first_sync`, `auth_service:6`, `server_api_client:7`, `server_config_service:6`, `sync_service:7`.
- **Comments in product code** cite `docs/*.md`: Server `auth.py:2`, `sync.py:2`, `config.py:38`, `security.py:3`, seed scripts, `tests/stack`; AndroidApp Kotlin (`PlantLibraryApplication.kt:42`, `AuthTokenStore.kt:38`, more). `regression_scope` prefixes `docs/` stay valid for `docs/guide`.
- **Design Kit** (read-only) pins the GUI methodology path.

## Held names

A name cited by a frozen file must resolve through a "Renamed" table.

**Files cited by `AGENTS.md` or `.codex/**`:**
- `PlantLibrary_Workspace/implementation/System_Design_Architecture/proposal/04_APPROVED_DESIGN_REVISION_2026-07-10.md` — by `.codex/skills/design-adoption/SKILL.md`
- `PlantLibrary_Workspace/implementation/System_Integration_MVP/validation/MVP_VALIDATION_GAP_LOG.md` — by `.codex/skills/verify-stack/SKILL.md`
- `PlantLibrary_Workspace/methodology/GUI_Improvement_Methodology/MECHANICAL_CONFORMANCE_REPORT_TEMPLATE.md` — by `PlantLibrary_AndroidApp/.codex/skills/design-audit/SKILL.md` and 2 more
- `PlantLibrary_Server/docs/local_android_test_environment.md` — by `.codex/skills/android-validation/SKILL.md` and 1 more
- `PlantLibrary_PyApp/Documentation/Cross_Platform_Proposal_V2.md` — by `PlantLibrary_PyApp/AGENTS.md`
- `PlantLibrary_PyApp/GUI/COMMON_GUI_CHANGE_PROTOCOL.md` — by `.codex/skills/run-batch/SKILL.md` and 7 more
- `PlantLibrary_PyApp/GUI/GUI_CONTEXT_INDEX.md` — by `PlantLibrary_PyApp/AGENTS.md`

**Folders cited by frozen files:** `System_Integration_MVP`, `System_Tooling`, `System_Design_Architecture` (Workspace `AGENTS.md`); PyApp `Documentation/`, `GUI/`, `backend/`, `Archive_PreMVP` (PyApp `AGENTS.md`); `implementation/MVP` (each suite's `AGENTS.md`).

**Already held in a hygiene record** (moving needs a release): superproject `onboarding/AUDIT_skill-assumptions`, `onboarding/REGISTER_package-census`, `handovers/HANDOVER_batch-package-schema-drift`; Workspace V1 `proposal/00,01,02`, `MVP_Reconciliation/02,04,05`, `prompts/PROCESS_IMPROVEMENTS_HANDOFF`, SDA `proposal/00-04` and `MODEL_RECOMMENDATION.md`, `docs/proposals/PlantLibrary_Full_Implementation_Update.md`, `prompts/reference/SETUP_ANDROID_TEST_ENVIRONMENT_PROMPT.md`; PyApp `Documentation/Design_Implementation_Claude.md`, `GUI/screen_structures/improvements.md`, `Documentation/plant_information_system_implementation_plan_v1.md`; AndroidApp `docs/security_token_storage_acceptance.md` (released when AN-V1-SEC-01 resolves).

**Exempt trees that break on a move:** superproject `archive`; Workspace `System_Integration_MVP`, `System_Tooling`, `strategy/Cross_Platform_Strategy`, `system_description`, `methodology/GUI_Improvement_Methodology`, `methodology/Design_Template_Initiative`, `archive`, the restructure set's `REVIEW_LIST.md`; PyApp `implementation/MVP`, `Archive_PreMVP`, `Documentation`, `.docpipeline`; Server, SharedContracts, Dashboard, AndroidApp `implementation/MVP`. (PyApp `app`, Dashboard `references`, SharedContracts `generated` stay.)

Workspace `implementation/README.md` says the `BATCH_PLAN.md` of Integration_MVP and Tooling must not be renamed, because `archive/root/IMPLEMENTATION_PLAN.md` and frozen Android MVP evidence link them.

## Copies

Equal git blob = equal bytes. Every `remove-copy` row was checked this way by the script.

### `remove-copy` groups (613 files, 13.2 MB)

| Where | Content | Files / bytes per mirror | Origin that stays |
|---|---|---|---|
| PyApp, Dashboard, AndroidApp: `.agents/skills/` and `.github/skills/` | `impeccable` | 96 / 2,155,450 | same repo `.claude/skills/impeccable` |
| same | `design-audit` | 1 / 14,410 | same repo `.claude/skills/design-audit` |
| same | `design-gate` | 1 / 13,525 | same repo `.claude/skills/design-gate` |
| same | `gallery-governance` | 1 / 12,329 | same repo `.claude/skills/gallery-governance` |
| all six suites: `.claude/` | `validate-real-stack` skill | 2 / 2,864 | superproject, archived to `docs/archive/skills/` |
| all six suites: `.claude/agents/` | `real-stack-validator.md` | 1 / 1,292 | superproject, archived to `docs/archive/skills/agents/` |
| Workspace `.claude/` | `design-adoption` skill | 1 / 1,418 | superproject, archived |

Not equal, so `check`: PyApp `.agents` and `.github` `gui-validation` (pointer stubs).

### All equal-content groups

864 groups, 3,156 files, 2,292 extra copies, 65.0 MB in extra copies (empty files left out).

| Kind | Groups | Files | Extra MB | Note |
|---|---|---|---|---|
| `.agents` / `.github` skill mirrors | 99 | 993 | 19.8 | the removals above |
| design canon and tokens | 359 | 1,061 | 26.9 | synced by design from SharedContracts; keep |
| evidence files | 289 | 646 | 15.7 | the same screenshot or log in several run folders; records, keep |
| groups with a frozen `.codex` file | 51 | 230 | 1.7 | keep |
| `.claude` mirrors | 13 | 80 | 0.4 | superproject is the origin; keep |
| generated clients | 5 | 25 | 0.05 | keep |
| other, across repositories | 46 | 117 | 0.5 | e.g. hygiene checker ×7; `run_chunks.py`, `run_validation.py`, `reclaim_scratch.py` in Server and PyApp; `DESIGN.md` and `.impeccable/design.json` in PyApp and AndroidApp |
| other, one repository | 2 | 4 | 0.0 | `script.py.mako`, launcher icon XML |

Suite `.claude` files equal to the superproject file at the same path: Workspace 51/51, SharedContracts 14/14, Server 14/15 (`scratch-gate` is its own), PyApp 16/118, Dashboard 20/119, AndroidApp 15/114.

**SharedContracts `generated/**/docs/**`:** 274 files, keep. Nothing reads them except the client-drift compare after regeneration (the manifest names one).

## Surprises

**Data that looks like run state, not evidence** (not opened; may hold account or plant data from a test run — check before any publication). All under Workspace `System_Integration_MVP/validation/evidence/MVP-VALIDATION-20260708-01/`:
- `plant_library.db` 581,632 and 626,688 B; `-wal` 53,592 and 861,112 B; `-shm` 2 × 32,768 B
- `usda_plants.sqlite` cache 16,384 B
- backup `plant_library_2026-07-13_14-09-03.zip` 27,680 B

**Other binaries and logs:** 3 `.sqlite` of 180,224 B each in AndroidApp MVP evidence; `sample_library.db` 380,928 B (PyApp test fixture, expected); 24 `.log` 186,648 B; 9 `.jsonl` 201,984 B; 2 `gradle-wrapper.jar` 43,504 B each (expected).

**Local and IDE state tracked:** PyApp `.claude/settings.local.json` 829 B (keys `permissions`, `hooks`, `description`); AndroidApp `.idea/` 18 files, with `deploymentTargetSelector.xml` 1,726 B; PyApp `.vscode/` 5 files (3 `DRIVER_*.ps1`, `launch.json`, `tasks.json`).

**Files over 1 MB (11):**

| Bytes | File |
|---|---|
| 2,497,777 | AndroidApp `…/validation/evidence/AN-V1-DV-11-20261223-01/font_2.0_all_pages.png` |
| 1,686,004 | AndroidApp `…/AN-V1-DV-11-20261223-01/font_1.3_all_pages.png` |
| 1,358,168 | AndroidApp `…/AN-V1-DV-09-20261223-01/logout_03_back_pressed.png` |
| 1,352,176 | AndroidApp `…/AN-V1-CARE-04-20261204-01/09_airplane_mode_app_killed.png` |
| 1,326,605 | PyApp `Documentation/Verdant_Modern_GUI_Design_System.docx` |
| 1,186,151 | `rework/REGISTER_operator-questions_2026-10-13.md` |
| 1,129,524 | SharedContracts `design/gallery/index.html` |
| 1,129,524 | Dashboard `design/gallery/index.html` |
| 1,129,522 | PyApp `design/gallery/index.html` |
| 1,129,522 | AndroidApp `design/gallery/index.html` |
| 1,028,749 | PyApp `Documentation/Verdant_Modern_GUI_Design_System.pdf` |

**Empty files: 50.** 9 `__init__.py` in Server and 17 `__init__.py` or `.gitkeep` in PyApp (expected); 1 Workspace `.gitkeep`; 12 zero-byte output files in Workspace MVP evidence; 8 zero-byte PNGs in AndroidApp MVP `validation_screenshots_2026-07-07/` (broken screenshots); 3 `crash_buffer.txt` (expected: no crash).

**Odd names:** three files in Workspace `docs/PlantLibrary_System_Artefact/` with spaces and a non-ASCII dash (`PlantLibrary Design System — V1 Proposal.html`, and in its `_files/` folder `frame-shell-DebW2MCr.js.Download`, `saved_resource.html`): a saved web page. No extension: `docs/Fable5_Prompt_Improvements`, Dashboard `RUN_DASHBOARD`.

**Same name, different content:** 100 `.md` base names exist in two or more places with different text. Most are by design (`STATE.md`, journal files). Worth a look: `Screen_Structure_*.md` in PyApp `GUI/screen_structures`, `Archive_PreMVP`, `Design_Migration_V1/screen_requirements` and Dashboard `references/`.

**Stale content:**
- PyApp `.vscode/tasks.json` points to a deleted `Improvements\GUI_Improvements_V2\Audit_Prompts\DRIVER_ACT.md`.
- Workspace `README.md` and `REPOSITORY_MAP.md` name old `D:` paths.
- PyApp `CLAUDE.md:199` still says `backend/` "will live alongside".

## Checks left

| Row in the CSV | Question |
|---|---|
| `PlantLibrary_PyApp/.agents/skills/gui-validation/**` | A pointer stub, not a copy. Delete it, or keep it for the other runtime? |
| `PlantLibrary_PyApp/.github/skills/gui-validation/**` | Same question. |
| `PlantLibrary_PyApp/.claude/settings.local.json` | A tracked local settings file. Untrack it? |

Open for the lead, not a CSV row: the date-first name form against the hygiene checker (misfit 1).
