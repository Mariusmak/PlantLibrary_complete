# PlantLibrary master rework — GUI rework lane runbook (`B6a` Dashboard, `B6c` PyApp, `B6b` AndroidApp)

*Pointed lane file of `PROMPTS_master-rework-runbook_2026-10-13.md` (§3.2 rows `B6a-*`, `B6b-*`, `B6c-*`), written at
`R-3` (2026-10-13, Fable 5.1 · xhigh). Its §L is the ledger of record for these steps; the master runbook's §L rows
read "pointed". The rules are the master runbook's §2 and the kickoff prompt's §2. Stage names follow methodology
4.1.0 (`PlantLibrary_Workspace/methodology/GUI_Improvement_Methodology`, restructure order 00 → 01 → 01a → 02 → 03 →
04 → 05 → 06 → 06a → 06b → 06c → 06d → 07/08 → implementation). Nothing here runs a test, a build, a browser, an
emulator or the app; capture (03), visual gates (09/10) and the mockup render tools are deferred-validation rows.*

## 0. What this is, and what it is not

| | |
|---|---|
| Scope | one design-migration workspace per client at `PlantLibrary_<Client>/implementation/Design_Migration_V1/` (the pilot's layout and naming deviation, recorded in each workspace README), from bootstrap to the direct implementation of the classified changes with mechanical design checks only |
| Not here | the Configuration and the anchoring (lane `B5`); row cells of the V1 packages beyond the recorded supersessions (lane `B4`'s rule); captures, gates and visual proof (Phase C) |
| Order | `B6a` Dashboard in full; `B6c` PyApp after `B5-5`, its SharedContracts-writing steps after `B6a`'s; `B6b` AndroidApp planning after `B5-6`, its implementation after the Kit session (Q-A4-05) — Q-G-08 (a) |
| Inputs | `AUDIT_gui-current-state-{dashboard,androidapp,pyapp}_2026-10-13.md` (the census inputs, §7.6; the stack facts, §7.7), `AUDIT_design-kit-and-methodology_2026-10-13.md` §7.5 (the stage list, the pilot's rounds, what transfers), `AUDIT_batch-packages_2026-10-13.md` §7.3 (the GUI rows and their relation), the deferred register's `DV-A9*` rows |
| Models | census and comparison steps Opus 5.5 · high; forward surface, IA, mockups and change classification Opus 5.5 · xhigh; implementation Opus 5.5 · high; gates: operator, Opus 5.5 · high records |

## 1. Common shape of the three sub-lanes

| Step | Stage | Route | Writes | Gate |
|---|---|---|---|---|
| `-1` | 00 bootstrap | session (headless) | the workspace from the methodology templates; `STATE.md` with the re-skin/restructure decision; hygiene D-entry declaring the workspace's `planning/`, `proposal/`, `handovers/` roots | — |
| `-2` | 01 mechanical census + 01a function/UI census | session (headless) | `01_*` census files from the A9 input, re-measured at the client's current commit; the Kit's static checks quoted | — |
| `-3` | 02 screen contracts + 04 target normalisation (03 capture recorded unavailable) | session (headless) | contracts per screen in the workspace; `DV` rows for capture | — |
| `-4` | 05 comparison (static) + 06 gap map | session (headless) | the gap map | — |
| `-5` | 06a forward surface + information model | session (headless) · xhigh | the forward-surface table (open V1 rows: reserve / absorbed / no-UI), the settings classification, the information model | `G-<client>-1` (operator) |
| `-6` | 06b IA, then page/pattern contracts and fixture-driven page mockups into SharedContracts `design/contracts/` and `design/gallery/pages/` + 06c mockup audit (mechanical + rubric; the operator opens the HTML) | session (headless) · xhigh; SharedContracts serialized | the IA; the contracts and mockups (SharedContracts, version step); the audit | `G-<client>-2` (operator, after the IA) and `G-<client>-3` (after the audit) |
| `-7` | 06d change classification + amendment + waves; then 07 `/plan-batch` into the V1 package and 08 `SCOPE.md` | plan | the classification; new rows and batches in the V1 package; the superseded/absorbed rows' STATE lines | `G-<client>-4` (operator) |
| `-8` | implementation of the classified changes, batch by batch, mechanical design checks only | session (headless), one per batch | the client's source; `STATE.md`; `DV` rows for every visual leg | — |

Every step's block below follows the master runbook's paste-block shape; each gate is an ordinary step whose block records the operator's words.

## 2. Hygiene and dispatch facts for every workspace

- `implementation/` is not a declared root in the three clients; the workspace's `planning/`, `proposal/` and `handovers/` become roots by a D-entry in the client's `hygiene/HYGIENE_DECISIONS.md` and a roots-table edit of `hygiene/CONSUMED_HYGIENE.md` in the `-1` step, with their `INDEX.md` seeded; methodology file names inside the workspace (`00_…`, `STATE.md`) are package files, not deliverables (the pilot's accepted deviation, restated in the workspace README).
- Dispatch: the workspace is a second package in the suite, bootstrapped unbound (Q-A4-06's reading: the instance-2 bindings are obsolete; no instance project is created); every `-7`/`-8` act names the package by path.
- The SharedContracts writes of `-6` (contracts, gallery pages, fixtures, a `DESIGN_VERSION.md` step) serialize across the three clients and with `B5`/`B4`/`B3` steps on that repository.
- Closeout coupling (PyApp): the harness refuses `resources/styles/*.qss` as an unmapped touched path (Q-A9P-04); `B6c-8` records a deferred row per QSS-touching batch until that is settled.

## 3. Lane `B6a` — Dashboard

#### `B6a-1` — workspace bootstrap (00)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** `C:\Programmierung\SW_Development\PlantLibrary_Dashboard` on `main` (in place) · **Precondition:** `B5-4`, `R-4.2` · **Writes:** `implementation/Design_Migration_V1/**`, `hygiene/HYGIENE_DECISIONS.md`, `hygiene/CONSUMED_HYGIENE.md` · **Waits:** Q-A4-06, Q-A9D-01

```text
B6a-1 — the Dashboard design-migration workspace
Bootstrap the Dashboard's design-migration workspace from the methodology 4.1.0 templates, pinned to the BINDING Configuration through this client's design/conformance/CONSUMED_DESIGN.md, with the restructure-or-re-skin decision recorded.
Context: step B6a-1 of C:\Programmierung\SW_Development\rework\PROMPTS_gui-rework-runbook_2026-10-13.md (§3), pointed from the master runbook §3.2; rules: kickoff §2; the answers: Q-A4-06, Q-A9D-01 (master §Q); the layout: AUDIT_design-kit-and-methodology_2026-10-13.md §7.5 ("Where each workspace lives", "Hygiene"); the pilot: C:\Programmierung\Orchestrator_System\implementation\Design_Migration_V1\README.md (read-only) for the folder set and the naming deviation; the methodology: PlantLibrary_Workspace/methodology/GUI_Improvement_Methodology/PROMPTS/00_* and its templates folder.
Where: the Dashboard submodule on main, in place; one commit.
Scope: the workspace folder with the methodology's required files and hierarchy v4 (README recording the naming deviation, STATE.md with the Q-A9D-01 decision, SCOPE.md §1 pinning the Configuration version and the Kit version by pointer to design/conformance/CONSUMED_DESIGN.md, planning/ proposal/ handovers/ with seeded INDEX.md); the D-entry (next free id by grep) declaring the three roots and the roots-table edit. Not here: any census content; any src/ file.
Read first: the methodology's 00 prompt and templates; the pilot README; the hygiene files' tails.
Write: the workspace; the two hygiene files.
Constraints: sources read-only; no DRIVER_SCRIPT.md and no _ACT_STATE.md are generated in the new workspace (the methodology's driver template is not instantiated; the run-batch skill is the procedure); no test, no build, no browser; the Dashboard hygiene verdict shows zero violations after the roots are declared (seeded indexes, floor 0); CRLF for package files; no push.
Questions: proposed Q-B6a-<nn> rows; continue.
If the context runs short: commit what folds green, stop; restart as B6a-1-r2.
Done when: the workspace exists with the required files; the verdict is green; one commit; the final message names it and the D-id.
Commit line: rework: B6a-1 - Design_Migration_V1 workspace bootstrapped; roots declared; D-<date>-<nn>
```

**Watch:** a root declared whose folder lacks `INDEX.md`; a pin copied as values instead of a pointer.

#### `B6a-2` — census (01, 01a)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** Dashboard, in place · **Precondition:** `B6a-1` · **Writes:** workspace `01_*` files · **Waits:** —

```text
B6a-2 — the Dashboard census
Re-issue the mechanical design census (01) and the function/UI census (01a) at the current commit, starting from lane A9's static draft, with the Kit's static checks as the detector.
Context: step B6a-2 of the GUI rework runbook (§3); rules: kickoff §2; the input: AUDIT_gui-current-state-dashboard_2026-10-13.md §7.1-§7.6 (the census draft, the 13 routes, the 42 operations, the unconsumed role layer, the drift facts); the methodology prompts 01 and 01a and the FUNCTION_UI_CENSUS_TEMPLATE; the Kit's static checks installed at B5-4, their output quoted into the census file (never a cited report outside it).
Where: the Dashboard submodule on main, in place; one commit.
Scope: the two census files in the methodology's shape; every CM-* candidate of A9's §2 confirmed or dropped by hand; the role-layer gap, the dark-theme gap and the generated-CSS-versus-canon state after B5-3 measured and stated; the literal counts from the Kit's check. Not here: any fix; any screenshot (DV rows proposed instead).
Read first: the A9 audit sections; the two prompts and the template; src/app/router.tsx and routes.ts; the Server route modules by listing.
Write: the census files and their INDEX lines.
Constraints: sources read-only; the Kit's node checks only; no build, no browser, no test; CRLF; no push.
Questions: proposed Q-B6a-<nn> rows; continue.
If the context runs short: commit the census as far as filled with "not measured" rows, stop; restart as B6a-2-r2.
Done when: both files complete; one commit; the final message names it and the DV rows it proposes.
Commit line: rework: B6a-2 - Dashboard census 01/01a - <routes> routes, <ops> operations, <gaps> CM candidates
```

**Watch:** a census that cites a screenshot nobody took.

#### `B6a-3` — screen contracts and target normalisation (02, 04)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** Dashboard, in place · **Precondition:** `B6a-2` · **Writes:** workspace `02_*`, `04_*`; `03_*` as "unavailable in Phase B" · **Waits:** —

```text
B6a-3 — screen contracts and the normalised target
Write one screen contract per route (roles and Gallery ids per region) from the existing SharedContracts page contracts and the Configuration, normalise the target, and record 03 capture as deferred.
Context: step B6a-3 of the GUI rework runbook (§3); rules: kickoff §2; inputs: the census (B6a-2, by pointer), AUDIT_gui-current-state-dashboard_2026-10-13.md §7.4 (routes against the 11 desktop-web page contracts; /login without one; the settings and plant-detail drift), PlantLibrary_SharedContracts/page-contracts/desktop-web/*, the Configuration's roles; the methodology prompts 02, 03, 04.
Where: the Dashboard submodule on main, in place; one commit.
Scope: 13 contracts (one per route, /login included as new); 04's normalised target table; 03 recorded as "capture deferred: rule 1" with the DV rows DVC-A9D-01/02 named by id. Not here: a page contract edit in SharedContracts (B6a-6's IA decides the route drift, Q-A9D-06); any src/ change.
Read first: the prompts; the page contracts; the census.
Write: the workspace files and INDEX lines.
Constraints: as B6a-2.
Questions: proposed Q-B6a-<nn> rows; continue.
If the context runs short: commit the contracts written, list the rest, stop; restart as B6a-3-r2.
Done when: 13 contracts and the target; one commit; the final message names it.
Commit line: rework: B6a-3 - Dashboard screen contracts 02; target 04; capture 03 deferred
```

#### `B6a-4` — comparison and gap map (05, 06)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** Dashboard, in place · **Precondition:** `B6a-3` · **Writes:** workspace `05_*`, `06_*` · **Waits:** —

```text
B6a-4 — the static comparison and the gap map
Compare source and contracts against the normalised target (no visual leg) and write the gap map with its severity and class columns.
Context: step B6a-4 of the GUI rework runbook (§3); rules: kickoff §2; inputs: B6a-2 and B6a-3 by pointer; the methodology prompts 05 and 06 and the gap-map template; AUDIT_gui-current-state-dashboard_2026-10-13.md §2 findings F-A9D-01…20 as candidate gaps.
Where: the Dashboard submodule on main, in place; one commit.
Scope: 05's comparison table (source and contracts only; the visual column reads "deferred: DVC-A9D-01"); 06's gap map; each A9 finding placed or dismissed with a reason. Not here: any fix.
Read first: the prompts and template; the three earlier workspace files.
Write: the two files and INDEX lines.
Constraints: as B6a-2.
Questions: proposed Q-B6a-<nn> rows; continue.
If the context runs short: commit, stop; restart as B6a-4-r2.
Done when: the gap map is complete; one commit; the final message names it.
Commit line: rework: B6a-4 - Dashboard comparison 05 and gap map 06 - <n> gaps
```

#### `B6a-5` — forward surface and information model (06a); gate `G-a-1`

**Model · reasoning:** Opus 5.5 · xhigh · **Route:** session (headless), then gate · **Where:** Dashboard, in place · **Precondition:** `B6a-4` · **Writes:** workspace `06a_*` · **Waits:** — (the gate's answer is recorded in `B6a-6`'s precondition as `event:G-a-1`)

```text
B6a-5 — the Dashboard forward surface and information model
Class every open Dashboard V1 row as reserve / absorbed / no-UI, classify the settings, and write the information model the IA will rest on; put the result to the operator as gate G-a-1.
Context: step B6a-5 of the GUI rework runbook (§3); rules: kickoff §2; inputs: the gap map (B6a-4), AUDIT_batch-packages_2026-10-13.md §7.3 (the Dashboard rows and the relation B6 has to each), AUDIT_gui-current-state-dashboard_2026-10-13.md §7.6 (§2 tier-1 candidates, §3 subsystems), the methodology prompt 06a and its template; the question Q-A7-08 (functional screen rows stay functional).
Where: the Dashboard submodule on main, in place; one commit.
Scope: the forward-surface table (every open row of PlantLibrary_Dashboard/implementation/System_V1_Implementation/TASK_CHECKLIST.md with a UI effect; status untouched), the settings classification, the information model, and the gate section listing the decisions the operator takes at G-a-1 with (a) recommendations. Not here: the IA (B6a-6); any row edit.
Read first: the prompt and template; the gap map; the checklist rows.
Write: the file and its INDEX line.
Constraints: as B6a-2; no row cell changed.
Questions: the gate's decisions are the step's output, not Q rows; anything else as proposed Q-B6a-<nn> rows.
If the context runs short: commit, stop; restart as B6a-5-r2.
Done when: the file is complete and ends with the gate section; one commit; the final message names it and restates the gate's decisions in plain words for the operator.
Commit line: rework: B6a-5 - Dashboard forward surface and information model 06a; G-a-1 put
```

*Orchestrator note:* `G-a-1` is put to the operator (chat or §O session); the answer is recorded in the workspace `STATE.md` by `B6a-6` and quoted in its note.

#### `B6a-6` — IA and mockups (06b), mockup audit (06c); gates `G-a-2`, `G-a-3`

**Model · reasoning:** Opus 5.5 · xhigh · **Route:** session (headless) · **Where:** Dashboard, then `PlantLibrary_SharedContracts` on `main` (serialized) · **Precondition:** `B6a-5`, `event:G-a-1` · **Writes:** workspace `06b_*`, `06c_*`; SharedContracts `design/contracts/{pages,patterns}/**`, `design/gallery/pages/**`, `design/gallery/fixtures/**`, `DESIGN_VERSION.md` · **Waits:** Q-A9D-06

```text
B6a-6 — the Dashboard IA, the page and pattern contracts, the mockups, the mockup audit
Write the information architecture first and put it to the operator (G-a-2); then author the page and pattern contracts and the fixture-driven page mockups into the Configuration as static HTML (the round-6 mockup kit's authoring shape), step the Configuration version, run the mechanical and rubric legs of the mockup audit, and put the audit to the operator who opens the HTML (G-a-3).
This block runs as two sessions (B6a-6a, then B6a-6b): session a does everything up to the gate G-a-2, ends with the gate's decisions in its final message and stops; session b starts only after event:G-a-2 (the operator's words recorded in the workspace STATE.md by the orchestrator) and does the rest; both sessions paste this same block and say which part they are in their first line.
Context: step B6a-6 of the GUI rework runbook (§3); rules: kickoff §2; the answers: G-a-1 (workspace STATE.md), Q-A9D-06 (master §Q); inputs: 06a (B6a-5), AUDIT_design-kit-and-methodology_2026-10-13.md §7.5 (what of the round-6 tooling transfers: the mockup kit's AUTHORING.md, BRIEFS.md, kit.js, data.js, pages.css — read-only at C:\Programmierung\Conductor_GUI_Reconciliation_2026-10-12\mockups\; shot.py and sweep.py do not transfer), the methodology prompts 06b and 06c; the Kit's gallery-governance skill for the Gallery-first rule.
Where: the Dashboard workspace for 06b's IA and 06c's audit; SharedContracts for the contracts, mockups, fixtures and the version step; one commit per repository; SharedContracts is written only when no other step writes it (the orchestrator confirms in the note).
Scope: the IA (page tree, navigation, the route drift resolved per Q-A9D-06); the contracts under design/contracts/; the mockups under design/gallery/pages/ with fixtures, authored from the generated tokens.css and the gallery's pages.css, no build; DESIGN_VERSION.md stepped (minor) with the Consumers line — the clients' pins hash only the four core files, so a step that changes no core file needs no re-pin, and if the gate's contracts require a core change the client re-syncs in its first -8 batch as a row; 06c's mechanical leg (the Kit's checks over the mockup files) and rubric leg written; the operator's review recorded as G-a-3. Not here: a screenshot or a browser run (DV rows); any src/ change.
Read first: the prompts; the round-6 AUTHORING.md and BRIEFS.md; the Gallery's structure in SharedContracts design/gallery/; the Configuration's contracts folder.
Write: the files listed.
Constraints: sources read-only; the Kit's static checks only; no browser, no build, no test; LF for Configuration files, CRLF for workspace files; the SharedContracts verdict unchanged; no push.
Questions: G-a-2 and G-a-3 are the step's outputs; anything else as proposed Q-B6a-<nn> rows.
If the context runs short: commit the IA (Dashboard) and whatever Configuration files validate, list the rest, stop; restart as B6a-6-r2.
Done when: the IA is recorded with G-a-2's words; the contracts and mockups exist and the mechanical leg passes; G-a-3 is put; two commits; the final message names them.
Commit line: rework: B6a-6 - Dashboard IA 06b; contracts and mockups; mockup audit 06c; G-a-2/3
```

*Orchestrator note:* SharedContracts occupancy is granted here explicitly; the superproject lines are two (`bump PlantLibrary_Dashboard gitlink`, `bump PlantLibrary_SharedContracts gitlink`).
**Watch:** mockups rendered by a tool (the round-6 render tools need a browser — deferred); a token value typed into a mockup.

#### `B6a-7` — change classification (06d); plan-batch (07); SCOPE (08); gate `G-a-4`

**Model · reasoning:** Opus 5.5 · xhigh for 06d; the `/plan-batch` act Opus 5.5 · high · **Route:** session (headless), then plan · **Where:** Dashboard, in place · **Precondition:** `B6a-6`, `event:G-a-3` · **Writes:** workspace `06d_*`; `implementation/Design_Migration_V1/{BATCH_PLAN,TASK_CHECKLIST,TASK_CONTEXT,STATE}.md` (new rows and batches — Q-A7-08 (a), G-a-4 item 2, Q-B6a-19 (a), corrected 2026-10-14); V1 `TASK_CONTEXT.md` anchor notes, `STATE.md` supersession lines and the traceability rows only; workspace `SCOPE.md` · **Waits:** Q-A9D-03, Q-A7-08

```text
B6a-7 — the Dashboard change classification and the batches
Classify every change the gap map and the mockup audit imply as bugfix / additive-silent / amendment / already-owned, draft the amendment in PlantLibrary's format, cut the waves, put them to the operator (G-a-4), then write the rows and batches through plan-batch and the workspace SCOPE.
This block runs as two sessions (B6a-7a, then B6a-7b): session a does everything up to the gate G-a-4, ends with the gate's decisions in its final message and stops; session b starts only after event:G-a-4 (the operator's words recorded in the workspace STATE.md by the orchestrator) and does the rest; both sessions paste this same block and say which part they are in their first line.
Context: step B6a-7 of the GUI rework runbook (§3); rules: kickoff §2 (rule 4: plan-batch's schema; existing validation cells untouched; supersessions as STATE decisions); the answers: Q-A9D-03, Q-A7-08 (master §Q), G-a-3; inputs: 06c (B6a-6), AUDIT_batch-packages_2026-10-13.md §7.3 (which rows B6 supersedes or absorbs: WD-V1-DS-01/02/03/05/06; which it leaves), AUDIT_gui-current-state-dashboard_2026-10-13.md §0 items 3, 5 (the alias layer, Q-A9D-04), the methodology prompts 06d, 07, 08; the Dashboard's plan-batch skill.
Where: the Dashboard submodule on main, in place; two commits (06d + G-a-4; then plan-batch + SCOPE).
Scope: 06d's classification and amendment; the waves; G-a-4 put and recorded; the /plan-batch act into the V1 package (new rows whose validation cells the plan-batch skill authors from the row schema and the methodology's templates; every leg that needs a running app is carried as a deferred row by DV id; the superseded rows deferred with dated STATE lines; the alias-layer row per Q-A9D-04 first); the workspace SCOPE.md. Not here: any implementation; any validation.
Read first: the prompts; 06c; the package's five files; the plan-batch skill in full (its self-review through the batch-plan-auditor agent, in the foreground).
Write: the files listed.
Constraints: no test; CRLF; the census after the act reads 0 errors; the Dashboard verdict unchanged; no push.
Questions: G-a-4 is the step's output; others as proposed Q-B6a-<nn> rows.
If the context runs short: commit 06d, stop; restart as B6a-7-r2 for the plan-batch act.
Done when: the rows and batches exist; G-a-4 recorded; two commits; the final message names them and the batch keys in order.
Commit line: rework: B6a-7 - Dashboard change classification 06d; <n> rows in <m> batches; SCOPE 08
```

**Watch:** a validation cell that names a browser run as a Phase B proof (it is a deferred row); a renumbered id.

#### `B6a-8` — implementation of the classified changes, batch by batch

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless), one per batch · **Where:** Dashboard, in place · **Precondition:** `B6a-7`, `event:G-a-4` · **Writes:** `src/**`, `scripts/generate-theme.mjs` (fate per the alias row), `design/conformance/CONFORMANCE_MATRIX.md`, package `STATE.md`/`TASK_CHECKLIST.md` (statuses of the new rows) · **Waits:** Q-A9D-04, Q-R-01

```text
B6a-8 — one Dashboard batch implemented with mechanical checks only
Implement the rows of the batch named in the first line of your launch message with the mechanical checks Q-G-04 (a) admits, record every visual leg as a deferred row, and leave the package honest: a row's status is what the plan-batch status set allows for work whose named validation has not run.
Context: step B6a-8 of the GUI rework runbook (§3), one session per batch, the batch key in the orchestrator note; rules: kickoff §2 (rule 1: no browser, no build beyond the type check Q-G-04 (a) admits; rule 4); the answers: Q-A9D-04 and G-a-4; the package: PlantLibrary_Dashboard/implementation/Design_Migration_V1 (the batch's rows, their validation cells as the Phase B legs; corrected 2026-10-14 per Q-B6a-19 (a) — the V1 package receives notes and STATE lines only); the Kit's design-gate skill (run before touching a rendered surface) and design-audit (after); AUDIT_gui-current-state-dashboard_2026-10-13.md §7.7 (the mechanical checks it names).
Where: the Dashboard submodule on main, in place; one commit per batch.
Scope: the batch's rows only; the design gate before the first edit; the design audit over the touched paths after; the mechanical checks Q-G-04 (a) admits on the touched files; the conformance matrix rows updated; row statuses per Q-R-01: a row is done only when its validation cell is fully met by the admitted checks, else it keeps the status the plan-batch status set allows for implemented-but-unvalidated work, with a dated STATE line naming its deferred row. Not here: any other batch; any browser; any screenshot; any status the skills do not allow.
Read first: the batch's rows and anchors; the design-gate skill; the alias-layer decision.
Write: the files the rows name; the package status cells and STATE lines.
Constraints: sources read-only; no test, no browser, no production build (the type check only); design-audit green on the touched paths; CRLF/LF as found; the Dashboard verdict unchanged; no push.
Questions: proposed Q-B6a-<nn> rows; continue.
If the context runs short: commit the rows complete with their statuses, list the rest, stop; restart as B6a-8-r<k> for the same batch.
Done when: every row of the batch is done or honestly left; the audit is green; one commit; the final message names it, the row statuses and the deferred rows.
Commit line: rework: B6a-8 <the batch key from the launch message> - <rows> rows - mechanical checks
```

*Orchestrator note:* the batch key and its Requires state are launch values, given in the first line of the launch message. This is a runbook step under kickoff rule 4: it implements rows and records what it could not prove; a row closes only on its named validation, which Phase C runs, and the status rule is Q-R-01's answer.
**Watch:** a row set done on a validation that did not run; a drift-checker run against an unamended ban list.

## 4. Lane `B6c` — PyApp

#### `B6c-1` — workspace bootstrap (00)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** `C:\Programmierung\SW_Development\PlantLibrary_PyApp` on `main` (in place) · **Precondition:** `B5-5`, `R-4.2` · **Writes:** `implementation/Design_Migration_V1/**`, the two hygiene files · **Waits:** Q-A4-06, Q-A9P-09

```text
B6c-1 — the PyApp design-migration workspace
Bootstrap PyApp's design-migration workspace from the methodology 4.1.0 templates, pinned to the BINDING Configuration through design/conformance/CONSUMED_DESIGN.md, with the re-skin decision (Q-A9P-09) and the adapter route (B5-5's mapping.md, by pointer) recorded in STATE.md.
Context: step B6c-1 of C:\Programmierung\SW_Development\rework\PROMPTS_gui-rework-runbook_2026-10-13.md (§4); rules: kickoff §2; the answers: Q-A4-06, Q-A9P-09 (master §Q); the layout: AUDIT_design-kit-and-methodology_2026-10-13.md §7.5; the pilot README (read-only); the methodology's 00 prompt and templates; the history note of AUDIT_gui-current-state-pyapp_2026-10-13.md (the methodology was first derived from PyApp work: name in the README what still applies).
Where: the PyApp submodule on main, in place; one commit.
Scope: the workspace with the required files and hierarchy v4; the D-entry (next free id by grep) declaring planning/, proposal/, handovers/ with seeded INDEX.md and the roots-table edit. Not here: census content; any app/ or resources/ file.
Read first: the 00 prompt and templates; the pilot README; the hygiene files' tails; B5-5's mapping.md.
Write: the workspace; the two hygiene files.
Constraints: sources read-only; no DRIVER_SCRIPT.md and no _ACT_STATE.md are generated in the new workspace (the methodology's driver template is not instantiated; the run-batch skill is the procedure); no test, no app launch; the PyApp verdict green after the declaration; CRLF; no push.
Questions: proposed Q-B6c-<nn> rows; continue.
If the context runs short: commit what folds green, stop; restart as B6c-1-r2.
Done when: the workspace exists; the verdict is green; one commit; the final message names it and the D-id.
Commit line: rework: B6c-1 - PyApp Design_Migration_V1 workspace bootstrapped; roots declared; D-<date>-<nn>
```

#### `B6c-2` — census (01, 01a)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** PyApp, in place · **Precondition:** `B6c-1` · **Writes:** workspace `01_*` · **Waits:** —

```text
B6c-2 — the PyApp census
Re-issue the mechanical design census (01) at the current commit from lane A9's draft — 164 hex literals in design_tokens.py, 0 in QSS, the 18 files bypassing the role layer, the 126 px literals, the sub-scale font sizes — with the Kit's literal check as the detector over app/gui/**/*.py and resources/styles/*.qss; 01a as input only (re-skin), its pass-A totals re-measured by name match.
Context: step B6c-2 of the GUI rework runbook (§4); rules: kickoff §2; inputs: AUDIT_gui-current-state-pyapp_2026-10-13.md §7.1-§7.6; the methodology prompts 01 and 01a; the Kit's static checks installed at B5-5, their output quoted into the census file.
Where: the PyApp submodule on main, in place; one commit.
Scope: the 01 census file complete; the 01a header and pass-A table as the re-skin's input; the PRIMARY-versus-canon table and the 26 DARK_THEME role differences restated at this commit. Not here: any fix; any app import or launch; screenshots (DV-A9P-01 by id).
Read first: the audit sections; the prompts; app/gui/design_tokens.py and theme_utils.py (read, not changed).
Write: the census files and INDEX lines.
Constraints: sources read-only; the Kit's static checks and plain text scans only; no app import; CRLF; no push.
Questions: proposed Q-B6c-<nn> rows; continue.
If the context runs short: commit the census as filled, stop; restart as B6c-2-r2.
Done when: 01 complete, 01a input recorded; one commit; the final message names it.
Commit line: rework: B6c-2 - PyApp census 01/01a - <literals> literals, <bypass> role-bypass files
```

#### `B6c-3` — screen contracts and target normalisation (02, 04)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** PyApp, in place · **Precondition:** `B6c-2` · **Writes:** workspace `02_*`, `04_*`, `03_*` (deferred note) · **Waits:** Q-A9P-07

```text
B6c-3 — PyApp screen contracts and the normalised target
Write one contract per view, dialog and wizard step from the desktop-web page contracts and the suite's own GUI/screen_structures/ set (the design targets per Q-A9P-07: contracts and Gallery, the V3 mockups as history only), normalise the target, record 03 capture as deferred (DV-A9P-01).
Context: step B6c-3 of the GUI rework runbook (§4); rules: kickoff §2; the answer: Q-A9P-07; inputs: AUDIT_gui-current-state-pyapp_2026-10-13.md §7.4 (11 views, 1 wizard of 6 steps, 14 dialogs; the 31 screen structures), PlantLibrary_SharedContracts/page-contracts/desktop-web/*, PlantLibrary_PyApp/GUI/screen_structures/*; the prompts 02, 03, 04.
Where: the PyApp submodule on main, in place; one commit.
Scope: the contracts; 04's target; 03 deferred. Not here: any GUI file; any capture.
Read first: the prompts; the contracts and screen structures; the census.
Write: the workspace files and INDEX lines.
Constraints: as B6c-2.
Questions: proposed Q-B6c-<nn> rows; continue.
If the context runs short: commit the contracts written, stop; restart as B6c-3-r2.
Done when: every view, dialog and wizard step has a contract; one commit; the final message names it.
Commit line: rework: B6c-3 - PyApp screen contracts 02; target 04; capture 03 deferred
```

#### `B6c-4` — comparison and gap map (05, 06)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** PyApp, in place · **Precondition:** `B6c-3` · **Writes:** workspace `05_*`, `06_*` · **Waits:** —

```text
B6c-4 — the PyApp static comparison and gap map
Compare source and contracts against the normalised target with no visual leg, and write the gap map; every A9 finding (F-A9P-01…) is placed or dismissed with a reason, the 124 composed role keys are one gap row for the adapter decision.
Context: step B6c-4 of the GUI rework runbook (§4); rules: kickoff §2; inputs: B6c-2, B6c-3 by pointer; AUDIT_gui-current-state-pyapp_2026-10-13.md §2 and §7.7; the prompts 05 and 06 and the gap-map template.
Where: the PyApp submodule on main, in place; one commit.
Scope: 05 (visual column "deferred: DV-A9P-01"); 06. Not here: any fix.
Read first: the prompts; the earlier workspace files.
Write: the two files and INDEX lines.
Constraints: as B6c-2.
Questions: proposed Q-B6c-<nn> rows; continue.
If the context runs short: commit, stop; restart as B6c-4-r2.
Done when: the gap map is complete; one commit; the final message names it.
Commit line: rework: B6c-4 - PyApp comparison 05 and gap map 06 - <n> gaps
```

#### `B6c-5` — forward surface and information model (06a); gate `G-c-1`

**Model · reasoning:** Opus 5.5 · xhigh · **Route:** session (headless), then gate · **Where:** PyApp, in place · **Precondition:** `B6c-4` · **Writes:** workspace `06a_*` · **Waits:** —

```text
B6c-5 — the PyApp forward surface and information model
Class every open PyApp V1 row with a UI effect as reserve / absorbed / no-UI (PY-V1-UX-01..03 functional and kept per Q-A7-08; PY-V1-DS-01/02/03 per AUDIT_batch-packages §7.3), classify the eight settings tabs, write the information model, and put the decisions to the operator as G-c-1.
Context: step B6c-5 of the GUI rework runbook (§4); rules: kickoff §2; inputs: the gap map (B6c-4), AUDIT_batch-packages_2026-10-13.md §7.3 (PyApp rows), AUDIT_gui-current-state-pyapp_2026-10-13.md §7.6 (the 06a inputs: forward rows, the settings tabs, the page tree, the provenance markers); the prompt 06a and template.
Where: the PyApp submodule on main, in place; one commit.
Scope: the forward-surface table (statuses untouched), the settings classification, the information model, the gate section with (a) recommendations. Not here: the IA; any row edit.
Read first: the prompt and template; the gap map; the checklist rows.
Write: the file and INDEX line.
Constraints: as B6c-2; no row cell changed.
Questions: the gate decisions are the output; others as proposed Q-B6c-<nn> rows.
If the context runs short: commit, stop; restart as B6c-5-r2.
Done when: the file ends with the gate section; one commit; the final message restates the gate's decisions in plain words.
Commit line: rework: B6c-5 - PyApp forward surface and information model 06a; G-c-1 put
```

#### `B6c-6` — IA and mockups (06b), mockup audit (06c); gates `G-c-2`, `G-c-3`

**Model · reasoning:** Opus 5.5 · xhigh · **Route:** session (headless) · **Where:** PyApp, then SharedContracts (serialized, after `B6a-6`) · **Precondition:** `B6c-5`, `event:G-c-1`, `B6a-6` · **Writes:** workspace `06b_*`, `06c_*`; SharedContracts `design/contracts/**`, `design/gallery/pages/**`, `design/gallery/fixtures/**`, `DESIGN_VERSION.md` · **Waits:** —

```text
B6c-6 — the PyApp IA, contracts, mockups and mockup audit
Write the IA for the desktop client and put it to the operator (G-c-2); author the page and pattern contracts and the fixture-driven page mockups into the Configuration as static HTML (desktop variants beside the Dashboard's, the Gallery-first rule), step the Configuration version, run the mechanical and rubric legs of the mockup audit, and put it to the operator (G-c-3).
This block runs as two sessions (B6c-6a, then B6c-6b): session a does everything up to the gate G-c-2, ends with the gate's decisions in its final message and stops; session b starts only after event:G-c-2 (the operator's words recorded in the workspace STATE.md by the orchestrator) and does the rest; both sessions paste this same block and say which part they are in their first line.
Context: step B6c-6 of the GUI rework runbook (§4); rules: kickoff §2; the answer: G-c-1 (workspace STATE.md); inputs: 06a (B6c-5), the Dashboard's contracts and mockups as landed at B6a-6 (by pointer; a shared page gets a desktop variant, not a copy), the round-6 mockup kit's AUTHORING.md and BRIEFS.md (read-only), the prompts 06b and 06c, the gallery-governance skill.
Where: the PyApp workspace for the IA and the audit; SharedContracts for the Configuration writes, only when the orchestrator grants occupancy; one commit per repository.
Scope: the IA (view tree, sidebar order, dialogs; the "Follow system setting" theme question Q-A9P-03 carried as an IA item); the contracts and mockups; DESIGN_VERSION.md stepped; 06c's two static legs; G-c-3 put and recorded. Not here: a Qt render or screenshot (DV rows); any app file.
Read first: the prompts; the Dashboard's landed contracts; AUTHORING.md; the Gallery structure.
Write: the files listed.
Constraints: as B6a-6.
Questions: G-c-2 and G-c-3 are the outputs; others as proposed Q-B6c-<nn> rows.
If the context runs short: commit the IA and the validated Configuration files, list the rest, stop; restart as B6c-6-r2.
Done when: the IA recorded with G-c-2's words; the contracts and mockups exist and the mechanical leg passes; G-c-3 put; two commits; the final message gives the §L row and the commit the gitlink takes.
Commit line: rework: B6c-6 - PyApp IA 06b; contracts and mockups; mockup audit 06c; G-c-2/3
```

#### `B6c-7` — change classification (06d); plan-batch (07); SCOPE (08); gate `G-c-4`

**Model · reasoning:** Opus 5.5 · xhigh for 06d; the `/plan-batch` act Opus 5.5 · high · **Route:** session (headless), then plan · **Where:** PyApp, in place · **Precondition:** `B6c-6`, `event:G-c-3` · **Writes:** workspace `06d_*`; `implementation/Design_Migration_V1/{BATCH_PLAN,TASK_CHECKLIST,TASK_CONTEXT,STATE}.md` (new rows and batches — Q-A7-08 (a), G-c-4 item 2, Q-B6c-21 (a), corrected 2026-10-14); the V1 package receives the anchor notes, the DS-row supersession lines and statuses, the eight DV rows' `requirements` cells (CC-78) and the one engineering row (CC-80) only; workspace `SCOPE.md` · **Waits:** Q-A9P-02, Q-A7-08 (Q-A9P-08 is recorded at `B5-3`)

```text
B6c-7 — the PyApp change classification and the batches
Classify every change as bugfix / additive-silent / amendment / already-owned, draft the amendment, cut the waves, put them to the operator (G-c-4); then write the rows and batches through plan-batch and the workspace SCOPE — with the adapter (B5-5's route) as the first batch, the role-layer migration of the 18 bypassing files second, the dark-theme roles third, the defects (missing check-white.svg, the theme mapping, the off-scale radii and sub-scale sizes) as bugfix rows.
This block runs as two sessions (B6c-7a, then B6c-7b): session a does everything up to the gate G-c-4, ends with the gate's decisions in its final message and stops; session b starts only after event:G-c-4 (the operator's words recorded in the workspace STATE.md by the orchestrator) and does the rest; both sessions paste this same block and say which part they are in their first line.
Context: step B6c-7 of the GUI rework runbook (§4); rules: kickoff §2 (rule 4; PyApp's plan contract: instance 2 holds PY1-B08 — the V1 package's batch order, goals, Model lines, primary rows and Requires are not changed; new rows and batches are appended after the existing ones, or, if plan-batch's amendment rule cannot append without moving the contract, the rows go into the workspace package and a re-intake item is proposed for B8); the answers: Q-A9P-02, Q-A9P-08, Q-A7-08, G-c-3; inputs: 06c, AUDIT_batch-packages_2026-10-13.md §7.3 (PyApp rows), AUDIT_gui-current-state-pyapp_2026-10-13.md §0 items 2-4, 6; the prompts 06d, 07, 08; the PyApp plan-batch skill.
Where: the PyApp submodule on main, in place; two commits.
Scope: 06d; G-c-4; the plan-batch act (validation cells authored by the plan-batch skill from the row schema; every leg that needs the running app carried as a deferred row by DV id); the PY-V1-DS-01/02/03 supersessions as STATE lines; SCOPE 08 listing resources/styles/*.qss as touchable and the harness refusal (Q-A9P-04) as a standing note. Not here: implementation.
Read first: the prompts; 06c; the package's five files; the plan-batch skill (self-review through the batch-plan-auditor agent in the foreground); the parser's plan-contract hash before (quoted) and after.
Write: the files listed.
Constraints: no test; CRLF; census 0 errors; the plan-contract hash unchanged or the PyApp stop reported; no push.
Questions: G-c-4 is the output; others as proposed Q-B6c-<nn> rows.
If the context runs short: commit 06d, stop; restart as B6c-7-r2 for the act.
Done when: rows and batches exist (or the stop is reported with the re-intake item); G-c-4 recorded; two commits; the final message gives the §L row and the commit the gitlink takes.
Commit line: rework: B6c-7 - PyApp change classification 06d; <n> rows in <m> batches; SCOPE 08
```

**Watch:** a plan-contract hash that moves (instance 2 refuses the retry; the step stops and reports).

#### `B6c-8` — implementation of the classified changes, batch by batch

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless), one per batch · **Where:** PyApp, in place · **Precondition:** `B6c-7`, `event:G-c-4` · **Writes:** `app/gui/**`, `resources/styles/*.qss`, `design/conformance/CONFORMANCE_MATRIX.md`, package status cells and `STATE.md` · **Waits:** Q-A9P-03, Q-A9P-04, Q-A9P-05, Q-R-01

```text
B6c-8 — one PyApp batch implemented with mechanical checks only
Implement the rows of the batch named in the first line of your launch message — the adapter in theme_utils.py over the emitted tokens.py first, design_tokens.py re-exporting generated data until its importers migrate, then the role-layer and dark-theme rows, then the bugfix rows — with the mechanical checks Q-G-04 (a) admits, record every visual leg as a deferred row, and keep the package honest (statuses per Q-R-01).
Context: step B6c-8 of the GUI rework runbook (§4), one session per batch, the key in the orchestrator note; rules: kickoff §2 (rule 1: no app launch, no Qt, no screenshot; rule 4); the answers: Q-A9P-03, Q-A9P-04, Q-A9P-05, G-c-4; the package rows; the design-gate skill before, design-audit after; AUDIT_gui-current-state-pyapp_2026-10-13.md §7.7 (the adapter shape, the units rule, the flattening rule, the allow-listed files, the closeout coupling).
Where: the PyApp submodule on main, in place; one commit per batch.
Scope: the batch's rows only; design gate before the first edit; design audit over touched paths after; the admitted mechanical checks on touched files; a syntax parse of every changed module; the conformance matrix; row statuses per Q-R-01 with a dated STATE line per row naming its deferred row (every QSS-touching batch proposes the harness row of Q-A9P-04 by id until settled). Not here: any other batch; any run of the app.
Read first: the batch's rows and anchors; the design-gate skill; B5-5's mapping.md.
Write: the files the rows name; the package status cells and STATE lines.
Constraints: sources read-only; no test, no app import; design-audit green; line endings as found (pyproject.toml and .gitignore are mixed: byte-exact substitution, never the Edit tool — Q-B6b-42 (a), corrected 2026-10-14); the PyApp verdict unchanged; no push.
Questions: proposed Q-B6c-<nn> rows; continue.
If the context runs short: commit the complete rows with statuses, stop; restart as B6c-8-r<k>.
Done when: every row done or honestly left; the audit green; one commit; the final message names it, the statuses and the deferred rows.
Commit line: rework: B6c-8 <the batch key from the launch message> - <rows> rows - mechanical checks
```

**Watch:** a QSS edited by a text tool that changes its endings; a value transcribed by hand into design_tokens.py (the adapter derives, never copies).

## 5. Lane `B6b` — AndroidApp

#### `B6b-1` — workspace bootstrap (00)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** `C:\Programmierung\SW_Development\PlantLibrary_AndroidApp` on `main` (in place) · **Precondition:** `B5-6`, `R-4.2` · **Writes:** `implementation/Design_Migration_V1/**`, the two hygiene files · **Waits:** Q-A4-06, Q-A9A-07

```text
B6b-1 — the AndroidApp design-migration workspace
Bootstrap the AndroidApp's design-migration workspace from the methodology 4.1.0 templates, pinned to the BINDING Configuration through design/conformance/CONSUMED_DESIGN.md, with the restructure-or-re-skin decision (Q-A9A-07) and the Kit-session dependency (Q-A4-05, by id) recorded in STATE.md.
Context: step B6b-1 of C:\Programmierung\SW_Development\rework\PROMPTS_gui-rework-runbook_2026-10-13.md (§5); rules: kickoff §2; the answers: Q-A4-06, Q-A9A-07; the layout: AUDIT_design-kit-and-methodology_2026-10-13.md §7.5; the pilot README (read-only); the 00 prompt and templates.
Where: the AndroidApp submodule on main, in place; one commit.
Scope: the workspace; the D-entry declaring the three roots with seeded INDEX.md and the roots-table edit. Not here: census; any Kotlin or Gradle file.
Read first: the 00 prompt and templates; the pilot README; the hygiene tails; B5-6's mapping.md.
Write: the workspace; the two hygiene files.
Constraints: sources read-only; no DRIVER_SCRIPT.md and no _ACT_STATE.md are generated in the new workspace (the methodology's driver template is not instantiated; the run-batch skill is the procedure); no Gradle, no emulator, no test; the AndroidApp verdict green after the declaration; CRLF; no push.
Questions: proposed Q-B6b-<nn> rows; continue.
If the context runs short: commit what folds green, stop; restart as B6b-1-r2.
Done when: the workspace exists; the verdict green; one commit; the final message names it and the D-id.
Commit line: rework: B6b-1 - AndroidApp Design_Migration_V1 workspace bootstrapped; roots declared; D-<date>-<nn>
```

#### `B6b-2` — census (01, 01a)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** AndroidApp, in place · **Precondition:** `B6b-1` · **Writes:** workspace `01_*` · **Waits:** Q-A9A-03

```text
B6b-2 — the AndroidApp census
Re-issue the mechanical design census (01) at the current commit from lane A9's draft — the hand mirror's 59/26/49 split against the canon, the six banned-green lines, the 82 raw dp literals, the 17 of the Material3 colour roles set — using the interim Kotlin literal scan Q-A9A-03 admits (plain text patterns for Color(0x…) and N.dp, since the Kit's check is blind to them), and 01a (61 repository operations, 47 reached, the four capability-missing candidates) re-measured.
Context: step B6b-2 of the GUI rework runbook (§5); rules: kickoff §2; the answer: Q-A9A-03; inputs: AUDIT_gui-current-state-androidapp_2026-10-13.md §7.1-§7.6; the prompts 01 and 01a; the Kit checks installed at B5-6 (quoted with their Kotlin blindness stated).
Where: the AndroidApp submodule on main, in place; one commit.
Scope: 01 and 01a complete; the CM-* candidates confirmed by hand. Not here: any fix; Gradle; the emulator; screenshots (DV-A9A-b, -i, -l by id).
Read first: the audit sections; the prompts; core/design/src/main/java/com/plantlibrary/android/core/design/*.kt (read, not changed); the navigation graph.
Write: the census files and INDEX lines.
Constraints: sources read-only; text scans and the Kit's static checks only; no Gradle; CRLF; no push.
Questions: proposed Q-B6b-<nn> rows; continue.
If the context runs short: commit as filled, stop; restart as B6b-2-r2.
Done when: both files complete; one commit; the final message names it.
Commit line: rework: B6b-2 - AndroidApp census 01/01a - <literals> literals, <ops> operations
```

#### `B6b-3` — screen contracts and target normalisation (02, 04)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** AndroidApp, in place · **Precondition:** `B6b-2` · **Writes:** workspace `02_*`, `04_*`, `03_*` (deferred) · **Waits:** —

```text
B6b-3 — AndroidApp screen contracts and the normalised target
Write one contract per destination (15 views: 3 gate, 5 bottom-nav, 7 pushed) from the five Android page contracts and the approved mockup's four phones, note the route-name drift between contracts and code for the IA, normalise the target, and record 03 capture as deferred (DV-A9A-b).
Context: step B6b-3 of the GUI rework runbook (§5); rules: kickoff §2; inputs: AUDIT_gui-current-state-androidapp_2026-10-13.md §7.4 and §0 item 5; PlantLibrary_SharedContracts/page-contracts/android/*; the approved mockup record in PlantLibrary_Workspace/implementation/System_Design_Architecture; the prompts 02, 03, 04.
Where: the AndroidApp submodule on main, in place; one commit.
Scope: 15 contracts; the drift table; 04's target; 03 deferred. Not here: any Kotlin; any emulator.
Read first: the prompts; the contracts; the census.
Write: the workspace files and INDEX lines.
Constraints: as B6b-2.
Questions: proposed Q-B6b-<nn> rows; continue.
If the context runs short: commit the contracts written, stop; restart as B6b-3-r2.
Done when: 15 contracts and the target; one commit; the final message gives the §L row and the commit the gitlink takes.
Commit line: rework: B6b-3 - AndroidApp screen contracts 02; target 04; capture 03 deferred
```

#### `B6b-4` — comparison and gap map (05, 06)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless) · **Where:** AndroidApp, in place · **Precondition:** `B6b-3` · **Writes:** workspace `05_*`, `06_*` · **Waits:** —

```text
B6b-4 — the AndroidApp static comparison and gap map
Compare source and contracts against the normalised target with no visual leg and write the gap map; the Material3 baseline fallbacks, the light-only launch theme, the background binding (NEUTRAL.50 against the canon's NEUTRAL.100), the icon set (SDA-DEC-04 does not hold) and the raw dp literals are gap rows; every F-A9A-* finding is placed or dismissed.
Context: step B6b-4 of the GUI rework runbook (§5); rules: kickoff §2; inputs: B6b-2, B6b-3; AUDIT_gui-current-state-androidapp_2026-10-13.md §2 and §0 items 3, 4, 9; the prompts 05 and 06.
Where: the AndroidApp submodule on main, in place; one commit.
Scope: 05 (visual column "deferred: DV-A9A-b"); 06. Not here: any fix.
Read first: the prompts; the earlier workspace files.
Write: the two files and INDEX lines.
Constraints: as B6b-2.
Questions: proposed Q-B6b-<nn> rows; continue.
If the context runs short: commit, stop; restart as B6b-4-r2.
Done when: the gap map complete; one commit; the final message gives the §L row and the commit the gitlink takes.
Commit line: rework: B6b-4 - AndroidApp comparison 05 and gap map 06 - <n> gaps
```

#### `B6b-5` — forward surface and information model (06a); gate `G-b-1`

**Model · reasoning:** Opus 5.5 · xhigh · **Route:** session (headless), then gate · **Where:** AndroidApp, in place · **Precondition:** `B6b-4` · **Writes:** workspace `06a_*` · **Waits:** —

```text
B6b-5 — the AndroidApp forward surface and information model
Class every open AndroidApp V1 row with a UI effect (the functional screen rows AN-V1-SHELL/HOME/PLANTS/DETAIL/ADD/CARE/MEDIA/SYNC/SETTINGS/MORE stay functional per Q-A7-08 and are routed as reserve with notes to their anchors; AN-V1-DS-01/02/03/04/05 per AUDIT_batch-packages §7.3), classify the settings, write the information model (bottom-nav order against the approved mockup's), and put the decisions to the operator as G-b-1.
Context: step B6b-5 of the GUI rework runbook (§5); rules: kickoff §2; inputs: the gap map (B6b-4), AUDIT_batch-packages_2026-10-13.md §7.3 (AndroidApp rows), AUDIT_gui-current-state-androidapp_2026-10-13.md §7.6; the prompt 06a and template; Q-A7-08.
Where: the AndroidApp submodule on main, in place; one commit.
Scope: the forward-surface table (statuses untouched), the settings classification, the information model, the gate section. Not here: the IA; any row edit.
Read first: the prompt and template; the gap map; the checklist rows.
Write: the file and INDEX line.
Constraints: as B6b-2; no row cell changed.
Questions: the gate decisions are the output; others as proposed Q-B6b-<nn> rows.
If the context runs short: commit, stop; restart as B6b-5-r2.
Done when: the file ends with the gate section; one commit; the final message restates the decisions.
Commit line: rework: B6b-5 - AndroidApp forward surface and information model 06a; G-b-1 put
```

#### `B6b-6` — IA and mockups (06b), mockup audit (06c); gates `G-b-2`, `G-b-3`

**Model · reasoning:** Opus 5.5 · xhigh · **Route:** session (headless) · **Where:** AndroidApp, then SharedContracts (serialized, after `B6c-6`) · **Precondition:** `B6b-5`, `event:G-b-1`, `B6c-6` · **Writes:** workspace `06b_*`, `06c_*`; SharedContracts `design/contracts/**`, `design/gallery/pages/**`, `design/gallery/fixtures/**`, `DESIGN_VERSION.md` · **Waits:** Q-A9A-05

```text
B6b-6 — the AndroidApp IA, contracts, mockups and mockup audit
Write the IA for the phone client (routes, tab order and nav selection per Q-A9A-05) and put it to the operator (G-b-2); author the page and pattern contracts and the fixture-driven page mockups into the Configuration as static HTML phone variants (the Gallery renders dp as px — stated in each mockup's note), step the Configuration version, run the mechanical and rubric legs of the mockup audit, put it to the operator (G-b-3).
This block runs as two sessions (B6b-6a, then B6b-6b): session a does everything up to the gate G-b-2, ends with the gate's decisions in its final message and stops; session b starts only after event:G-b-2 (the operator's words recorded in the workspace STATE.md by the orchestrator) and does the rest; both sessions paste this same block and say which part they are in their first line.
Context: step B6b-6 of the GUI rework runbook (§5); rules: kickoff §2; the answers: G-b-1, Q-A9A-05; inputs: 06a (B6b-5), the Dashboard's and PyApp's landed contracts (by pointer), the approved mockup's four phones, the round-6 mockup kit's AUTHORING.md (read-only), the prompts 06b and 06c, gallery-governance.
Where: the AndroidApp workspace for the IA and audit; SharedContracts for the Configuration writes when occupancy is granted; one commit per repository.
Scope: the IA; the contracts and mockups; DESIGN_VERSION.md stepped; 06c's two static legs; G-b-3 put and recorded. Not here: an emulator, a screenshot; any Kotlin.
Read first: the prompts; the landed contracts; AUTHORING.md; the Gallery structure.
Write: the files listed.
Constraints: as B6a-6.
Questions: G-b-2 and G-b-3 are the outputs; others as proposed Q-B6b-<nn> rows.
If the context runs short: commit the IA and the validated Configuration files, stop; restart as B6b-6-r2.
Done when: the IA recorded with G-b-2's words; contracts and mockups exist and the mechanical leg passes; G-b-3 put; two commits; the final message gives the §L row and the commit the gitlink takes.
Commit line: rework: B6b-6 - AndroidApp IA 06b; contracts and mockups; mockup audit 06c; G-b-2/3
```

#### `B6b-7` — change classification (06d); plan-batch (07); SCOPE (08); gate `G-b-4`

**Model · reasoning:** Opus 5.5 · xhigh for 06d; the `/plan-batch` act Opus 5.5 · high · **Route:** session (headless), then plan · **Where:** AndroidApp, in place · **Precondition:** `B6b-6`, `event:G-b-3` · **Writes:** workspace `06d_*`; `implementation/Design_Migration_V1/{BATCH_PLAN,TASK_CHECKLIST,TASK_CONTEXT,STATE}.md` (new rows and batches — Q-A7-08 (a), the Q-B6a-19 / Q-B6c-21 precedent, corrected 2026-10-14); the V1 package receives anchor notes, the DS-row supersession lines and statuses, and the DV rows' `requirements` cells the classification maps (AN-V1-DV-06 incl., Q-B6b-18) only; workspace `SCOPE.md` · **Waits:** Q-A9A-02, Q-A7-08

```text
B6b-7 — the AndroidApp change classification and the batches
Classify every change as bugfix / additive-silent / amendment / already-owned, draft the amendment, cut the waves, put them to the operator (G-b-4); then write the rows and batches through plan-batch and the workspace SCOPE — the Tokens.kt wiring and the hand-written ColorScheme/Typography/Shapes adapter as the first batch (its compile a deferred row, DV-A9A-a), the spacing-literal replacement second, the dark theme and launch theme third, the icon-set decision as an amendment row.
This block runs as two sessions (B6b-7a, then B6b-7b): session a does everything up to the gate G-b-4, ends with the gate's decisions in its final message and stops; session b starts only after event:G-b-4 (the operator's words recorded in the workspace STATE.md by the orchestrator) and does the rest; both sessions paste this same block and say which part they are in their first line.
Context: step B6b-7 of the GUI rework runbook (§5); rules: kickoff §2 (rule 4); the answers: Q-A9A-02, Q-A7-08, G-b-3; inputs: 06c, AUDIT_batch-packages_2026-10-13.md §7.3 (AndroidApp rows), AUDIT_gui-current-state-androidapp_2026-10-13.md §7.7 (the adapter minimum, the six requirements); the prompts 06d, 07, 08; the AndroidApp plan-batch skill.
Where: the AndroidApp submodule on main, in place; two commits.
Scope: 06d; G-b-4; the plan-batch act (validation cells authored by the plan-batch skill from the row schema; every leg that needs a compile, an emulator or a device carried as a deferred row by DV id); the AN-V1-DS-01/02/03/04/05 supersessions as STATE lines; SCOPE 08. Not here: implementation; Gradle.
Read first: the prompts; 06c; the package's five files; the plan-batch skill (self-review through the batch-plan-auditor agent, in the foreground).
Write: the files listed.
Constraints: no test; CRLF; census 0 errors; no push.
Questions: G-b-4 is the output; others as proposed Q-B6b-<nn> rows.
If the context runs short: commit 06d, stop; restart as B6b-7-r2 for the act.
Done when: rows and batches exist; G-b-4 recorded; two commits; the final message gives the §L row and the commit the gitlink takes.
Commit line: rework: B6b-7 - AndroidApp change classification 06d; <n> rows in <m> batches; SCOPE 08
```

#### `B6b-8` — implementation of the classified changes, batch by batch (after the Kit session)

**Model · reasoning:** Opus 5.5 · high · **Route:** session (headless), one per batch · **Where:** AndroidApp, in place · **Precondition:** `B6b-7`, `event:G-b-4`, `event:Kit-session-done` (the owed item 12 of the master runbook §3b, Q-A4-05) · **Writes:** `core/design/**`, `feature/**`, `app/**`, `design/conformance/CONFORMANCE_MATRIX.md`, package status cells and `STATE.md` · **Waits:** Q-A4-05, Q-G-04, Q-R-01

```text
B6b-8 — one AndroidApp batch implemented with mechanical checks only
Implement the rows of the batch named in the first line of your launch message — the Tokens.kt wiring and the adapter first — with the Kit's static checks (Kotlin-aware after the Kit session) and the interim text scan, record every leg the row's cell names that Phase B cannot run as a deferred row by DV id (if Q-G-04 (b) admitted a compile, it is a named leg of the row and runs as such), and keep the package honest (statuses per Q-R-01).
Context: step B6b-8 of the GUI rework runbook (§5), one session per batch, the key in the orchestrator note; rules: kickoff §2 (rule 1: no Gradle task unless Q-G-04 (b); no emulator; rule 4); the answers: Q-A4-05 (the Kit session's result by pointer), Q-G-04, G-b-4; the package rows; the design-gate skill before, design-audit after; AUDIT_gui-current-state-androidapp_2026-10-13.md §7.7 (the adapter minimum items 1-6).
Where: the AndroidApp submodule on main, in place; one commit per batch.
Scope: the batch's rows only; design gate before the first edit; design audit after; the text scan for 0xFF… and .dp literals on touched files; the conformance matrix; row statuses per Q-R-01 with a dated STATE line per row naming its deferred rows (DV-A9A-a, -j by id). Not here: any other batch; the emulator; a Gradle task unless admitted.
Read first: the batch's rows and anchors; the design-gate skill; B5-6's mapping.md and the Kit session's findings.
Write: the files the rows name; the package status cells and STATE lines.
Constraints: sources read-only; no test; design-audit green; line endings as found (eight .kt files and three build.gradle.kts are mixed: byte-exact substitution, never the Edit tool — Q-B6b-42 (a), corrected 2026-10-14); the AndroidApp verdict unchanged; no push.
Questions: proposed Q-B6b-<nn> rows; continue.
If the context runs short: commit the complete rows with statuses, stop; restart as B6b-8-r<k>.
Done when: every row done or honestly left; the audit green; one commit; the final message names it, the statuses and the deferred rows.
Commit line: rework: B6b-8 <the batch key from the launch message> - <rows> rows - mechanical checks
```

**Watch:** `Tokens.kt` wired into a source set with no compile deferred row; a hand-transcribed colour.

## L. Lane ledger — flip as you go

Status vocabulary as the master runbook §L. The master runbook's rows `B6a-1`…`B6b-8` read "pointed" and this table is of record for them.

| Step | Title | Status | Decision | Note |
|---|---|---|---|---|
| `B6a-1` | Dashboard workspace bootstrap | done 2026-10-13 — Dashboard `a3f5211` | — | restructure brief (DM-DEC-01); pin by pointer; roots D-2026-10-13-05; package seeded empty (DM-DEC-05); lint ignores, Design context, authority row; Q-B6a-01..03 (a) |
| `B6a-2` | Dashboard census | done 2026-10-13 — Dashboard `c4e348b` | — | 13 routes/12 views; 42 ops, 13 reached; CM-01..31 (24 T1, 7 T2); literals 1c+87d; legacy theme 3 values off canon; role layer unused; Q-B6a-04..06 (a) |
| `B6a-3` | Dashboard contracts, target | done 2026-10-13 — Dashboard `7098108` | — | 13 contracts WSC-01..13 (/login new); 78 regions on roles; GM-01..08; RD-01..06 for the IA; 28 captures deferred (DVC-A9D-01/02); 16 targets, 1 active; Q-B6a-07..09 (a) |
| `B6a-4` | Dashboard comparison, gap map | done 2026-10-13 — Dashboard `5a2d9c7` | — | 72 gaps: P0 1 (role layer unused), P1 11, P2 38, P3 22; A9 15 placed / 5 dismissed; owners B6a-5 20, B6a-6 22, B6a-7 8, B6a-8 22; Q-B6a-10 (a) |
| `B6a-5` | Dashboard forward surface; `G-a-1` | done 2026-10-14 — Dashboard `6eca8eb` | — | 16 open rows: reserve 6 / absorbed 4 / no-UI 6, 13 notes owed at B6a-7 (DS-03 done by B5-4); settings 47 keys 3/16/28; UQ-1..11; D-1 defect; G-a-1 put as Q-G-a-1-01..09 (open); Q-B6a-11/12 (a); UB-20 |
| `B6a-6` → split `B6a-6a` (to the gate), `B6a-6b` (after `event:G-a-2`) | Dashboard IA, mockups, audit; `G-a-2`, `G-a-3` | done 2026-10-14 — Dashboard `7279eb2` (6a), SharedContracts `a532496` + Dashboard `4cc67d5` (6b) | — | IA 14 pages; Configuration 1.1.0 (14 web page contracts, 2 patterns, 14 mockups, 15 fixtures; no core change; C-24/C-25 and the token groups refused by the Kit's schemas → K-3); audit 43 findings, 29 fixed; G-a-3: 11 items (a) under Q-G-10, items 2/3/4 flagged → the operator |
| `B6a-7` → split `B6a-7a` (to the gate), `B6a-7b` (after `event:G-a-4`) | Dashboard classification, plan-batch, SCOPE; `G-a-4` | done 2026-10-14 — Dashboard `25712d6` (7a), `e951f65` (7b); G-a-4 item 5 open (the amendment, B6a-7.1) | — | 84 changes → 44 rows / 20 batches WDM1-B01..B20 (30 todo, 14 blocked on G-a-3 items 2/3/4, item 5, K-3, Server rows); SCOPE; base sha 25712d6; 14 V1 notes, DS-01/06 superseded, GAP-69 cell fixed; Q-B6a-23..26 (a) |
| `B6a-8` | Dashboard implementation (per batch) | todo (runnable next: WDM1-B16, then WDM1-B19 — released and detailed by the WDM1 plan touch of 2026-11-30, DM-DEC-49; WDM1-B18 waits SV-V1-JOBS-01, SV-V1-REVIEW-01, SC1-B02 and its detailing; WDM1-B20 waits SC1-B02's regeneration and WD-V1-QUERY-02 (the parent field)) | — | one row per batch below; Q-R-01 (a): rows end needs-reverify until Phase C |
| `B6a-8 WDM1-B01` | foundation: alias layer, theme names, legacy pipeline, token test, drift checker, Configuration sync | done 2026-10-14 — Dashboard `fecdfae` | — | 3 rows needs-reverify (vitest and build legs to Phase C, DV-B6a-15/16); pin 1.1.0; drift/pin/bans green; literals 88 pre-existing (TOK-08), coverage red (live Kit 1.12.0, B5-9); 4 deviations recorded; Q-B6a-27..30 (a) |
| `B6a-8 WDM1-B02` | shared layer on roles and dark; charts | done 2026-10-14 — Dashboard `cb27b56` (+ amendment `26b7a66`) | — | 2 rows needs-reverify; 123 role refs, 0 dark overrides, charts on series roles; no new literal vs baseline; coverage red-external; 4 deviations (Q-B6a-32); Q-B6a-31 (a) |
| `B6a-8 WDM1-B03` | page layer on roles; rename and alias removal; literals | done 2026-10-14 — Dashboard `b792f63` (+ amendment `b524da7`) | — | 3 rows needs-reverify (coverage red-external until TOK-10; TOK-07's vitest leg DV-B6a-15); literal census 0 beyond the allowlist (9 entries, owner TOK-10); alias file and generator removed; tsc/eslint/prettier clean; closeout reviewer 0 blocking; 5 deviations recorded; Q-B6a-33..35 (a); DV-B6a-19..21 |
| `B6a-8 WDM1-B21` | Configuration 1.3.0 re-pin (TOK-10, moved out of B19 by Q-B6a-34) | done 2026-10-14 — Dashboard `977d990` (+ amendment `c578c70`, DM-DEC-40/41) | — | TOK-10 needs-reverify (vitest DV-B6a-15, build DV-B6a-16); 120 Configuration files synced byte-equal from `bc37a0e`, pin design 1.3.0 / Kit 1.12.0 `b01d8cc`; coverage 23/25 → 25/25, run-all green; 40 widths on `border.width.*`; 7 allowlist entries kept (no scrim role yet, revisit B5-10, owner TOK-09); installer re-run NOT done (outside SCOPE §2) → Q-B6a-36; auditor FAIL→PASS after 3 static legs added; reviewer 0 blocking; 6 deviations; Q-B6a-36..38 (a) |
| `B6a-8 WDM1-B22` | Kit 1.12.0 installer re-run (TOK-11, Q-B6a-36); TOK-03/08 re-verify (Q-B6a-37) | done 2026-10-14 — Dashboard `075a3d8` (+ amendment `4ea8ce0`, DM-DEC-42) | — | installer from a staged mirror: 5 paths changed (workflow, the `Kit:` line of CLAUDE.md and AGENTS.md, check-literals.mjs, run-all.mjs), 13 byte-equal, `.codex` untouched; harness parity 7/7 green; TOK-03, TOK-08, TOK-11 `done`; B03's prettier record corrected (Q-B6a-38); `DESIGN_KIT_REF` variable still v1.11.0 → Q-B6a-44 (the operator) |
| `B6a-8 WDM1-B04` | shell frame: navigation, status block, toolbar, connection state | done 2026-10-14 — Dashboard `96c3183` | — | 3 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-10, live banner DV-B6a-22); closeout reviewer pass-with-fixes (offline banner via `onlineManager`, Add plant gated by availability, tests added); nav current item as tint + weight, the stripe waits B5-10 / SHELL-08; 6 deviations; Q-B6a-45..48 (a) |
| `B6a-8 WDM1-B05` | shell behaviour: quick switcher, compact rail, routes and URL state, notifications and motion | done 2026-10-14 — Dashboard `cee0831` (+ amendment `3bec684`, DM-DEC-43) | — | 4 rows needs-reverify (vitest DV-B6a-15, build DV-B6a-16, visual DV-B6a-10/23/24, WD-V1-DV-06/10); auditor pass-with-fixes; reviewer (fresh, after a turn-limit loss) pass-with-fixes — B-1 fixed (centred-frame routes set title and focus); rail at the 1.3.0 900px value, waits the TOK-09 re-pin (1024); 9 deviations; Q-B6a-49..55 (a) |
| `B6a-8 WDM1-B06` | shared patterns: page anatomy; disabled reasons | done 2026-10-14 — Dashboard `7e5fbdf` (+ the B9-5 cherry-pick `357a130` on top) | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-12, WD-V1-DV-11, DV-B6a-25); the page header on all 11 pages, breadcrumb, C-21 rows, confidence as a word (meter retired), `Button reason` + `useWriteReason()` on every write control, true reasons replace the shared false ones; reviewer (fresh) pass-with-fixes (a Shell test's `current` boolean); SHELL-03 not flipped (vitest leg); 8 deviations; Q-B6a-56..61 (a) |
| `B6a-8 WDM1-B07` | pages: sign in; the garden plant's page (read) | done 2026-10-14 — Dashboard `1308fda` (+ amendment `dc9f3a2`, DM-DEC-44) | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-12, live DV-B6a-26/27); the first web page bound under D-V1-13; reviewer pass-with-fixes (NoticePanel, loading width); coverage red-external — the live Kit checkout sits mid-K-4 (`v1.12.0-6`, C-27/C-28 listed), green against the pinned `b01d8cc` export (Q-B6a-62; RC-B6-13 in K-4's scope); 10 deviations; Q-B6a-62..67 (a) |
| `B6a-8 WDM1-B08` | pages: Dashboard (the D-1 fix first) | done 2026-10-14 — Dashboard `35e45c6` | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-12/WD-V1-DV-13, live DV-B6a-28/29); **D-1 fixed**: due-task links now `/plants/:profileId/instances/:instanceId` (was the instance id in the profile route), asserted by test; reviewer pass (0 findings, 5 notes); coverage green against the pinned export and, from Kit `6b822b3` on, on the live route too (RC-B6-13 fixed); Q-B6a-67 applied (lowercase task words); 6 deviations; Q-B6a-68..73 (a) |
| `B6a-8 WDM1-B09` | pages: Plants; plant profile | done 2026-10-14 — Dashboard `16b6f55` | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-12, live DV-B6a-30/31; PAGE-06's "nothing links to it" clause waits PAGE-10/13); Plants on C-03 roles with URL filters, sort and a health facet, selection and the bulk write controls removed (Q-B6a-60); the profile reduced to the breadcrumb, title and "Your plants of this species" (Q-B6a-53); reviewer (fresh) pass 0 findings; coverage green on both routes; 2 files deleted as orphaned; Q-B6a-74..78 (a) |
| `B6a-8 WDM1-B10` | pages: Calendar; Statistics | done 2026-10-14 — Dashboard `4dffecb` | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-12/WD-V1-DV-09, live DV-B6a-32/33); two defects fixed on the way (the Server's task range returns every status — open only kept; a UTC off-by-one dropped the month's last day); duplicate `unknown` health groups merged after the reviewer; coverage green on both routes; 7 deviations; Q-B6a-79..83 (a) |
| `B6a-8 WDM1-B11` | pages: Locations (read); Admin review | done 2026-10-14 — Dashboard `bf0d801` | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-11/12, live DV-B6a-34/35); Admin review: two outline decisions, no dialog, the pressed button busy until the toast, a second press sends nothing; the reviewer (fresh) found a lost decision when two were in flight — fixed; Admin review no longer links to `/plants/:profileId` (Sources still does → PAGE-13); 4 deviations; Q-B6a-84..90 (a); UB-26 (CareTaskOut lacks completion and snooze dates) |
| `B6a-8 WDM1-B12` | pages: Settings | done 2026-10-14 — Dashboard `32516e6` | — | 1 row needs-reverify (vitest DV-B6a-15, visual DV-B6a-12, build DV-B6a-16, live DV-B6a-36); new C-08 `RadioGroup` and C-09 `Switch` web components; `theme-mode.ts` gains "follow the system" (GAP-33: the old hook saved the OS scheme as an explicit choice); reviewer pass with 2 should-fix (skeleton and error for the sync read) fixed; 8 deviations; Q-B6a-91..98 (a) — WDM1-B13's rows still read `blocked` on the answered G-a-3 items → the WDM1-B13 session's amendment and the re-pin |
| `B6a-8 WDM1-B13` | the Configuration 1.8.0 re-pin; the navigation indicator; the 1.6.0–1.8.0 copy and icons | done 2026-10-15 — Dashboard `d3becf5` (+ amendment `4bb93e7`, DM-DEC-45/46: G-a-3 items 2–4 recorded, TOK-09 and SHELL-08 un-blocked, the new row TOK-12) | — | SHELL-08 done; TOK-09 and TOK-12 needs-reverify (vitest DV-B6a-15, build DV-B6a-16, visual DV-B6a-10/12/13/14/24, DV-B5-07..09, DV-B6a-37..39); pin design 1.8.0 (`936abf3`) / Kit 1.13.0 (`6b822b3`), 272 synced files byte-equal, installer 14 paths, harness parity 7/7; coverage 25/25 → 30/30 (152/152), contrast 194/0; the scrim on `--role-scrim`, the rail at 1024, the danger button on `states.error.*`, allowlist pruned to 5; the CR-05 stripe on the nav item and tree row; `countNoun` singular forms at 8 sites; `check-token-drift.mjs` drops the `families` segment; auditor pass-with-fixes, reviewer pass; Q-B6a-99..104 (a) |
| `B6a-8 WDM1-B14` | write surface; garden plant edit and delete | done 2026-11-23 — Dashboard `cfa7083` (restart B6a-8-r2 on the 2026-10-15 tree, master guide v3 g3-8) | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-11, live DV-B6a-40); C-13 side panel, C-11 destructive dialog, toast action, Button busy, FormField error; Edit/Delete with "Change status instead" first; the deleted plant's tasks hidden in Due tasks and the Calendar (D-3 client half); reviewer fail → 1 blocking (double DELETE on a fast double press) + 2 should-fix fixed in generation 3; audits, eslint, tsc -b green; Q-B6a-105..109 (a) |
| `B6a-8 WDM1-B15` | write surface: Log care, notes; Locations add and edit | done 2026-11-23 — Dashboard `125542f` | — | 2 rows needs-reverify (vitest DV-B6a-15, build DV-B6a-16, visual DV-B6a-11, live DV-B6a-41); Log care the header's one primary on `create_plant_event`, Add note and Edit note, disabled reasons offline and for a viewer; Q-B6a-107 (a) applied (result toasts and Retry in the mutation hooks); Locations Add (primary and empty state) and Edit with name, type, description, created top-level; one side panel at a time with "Discard changes?"; reviewer pass-with-fixes (Discard kept typed input) fixed; audits, eslint, tsc -b, prettier green; Q-B6a-110..112 (a) |
| `B6a-8 WDM1-B17` | pages: Add plant, Search, Sources waiting states | done 2026-11-23 — Dashboard `9b53a77` | — | 2 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-12, build DV-B6a-16); while their availability switches are off, `/plants/new`, `/search` and `/sources` show only the header, the contract's waiting message and one link, and send no request; on, each page renders unchanged; reviewer pass with three notes (no-request assertions added in generation 2; static candidates stay behind the switch; the waiting panel hand-written on two pages); audits, eslint, tsc -b green; Q-B6a-113 (a) |
| `B6a-8 WDM1 plan touch 2026-11-23` | plan: Undo row (Q-B6a-109), Log care time (Q-B6a-112), Configuration notes, WDM1-B20 | done 2026-11-23 — Dashboard `c859153` (DM-DEC-48) | — | WDM1-B23 added (WD-DM1-WRITE-09, -07, -08 todo, runnable): Undo served by `update_task` back to the listed status, no Server row; Complete's busy and Retry on the Dashboard and the Calendar; today's care event sent with the time of Save; Q-B6a-105/106/108/110/113 noted for the next lane-B5 Configuration step (no step id exists yet — the orchestrator inserts one); WDM1-B20 left (no parent field at SharedContracts 936abf3: SC-V1-REGEN-01 in SC1-B02, then WD-V1-QUERY-02); auditor pass-with-fixes, all taken; guards green; Q-B6a-114/115 (a); DV-B6a-42 |
| `B6a-8 WDM1-B23` | Complete busy and Retry; Undo on Complete; today's care time | done 2026-11-23 — Dashboard `c846ad2` | — | 3 rows needs-reverify (vitest DV-B6a-15, visual DV-B6a-11, live DV-B6a-42 widened); Complete on the Dashboard and the Calendar busy with focus kept, a second press sends nothing, failure keeps the task with Retry; Undo on all three surfaces with one `update_task` back to the listed status, focus returned; today's care event sent with the time of Save, History's day reading unchanged (Q-B6a-114 (a)); Undo premise re-checked at SharedContracts 936abf3 / Server 5e23b9a; reviewer pass-with-fixes (a near-midnight test that could not fail at UTC+2) fixed; audits, eslint, tsc -b green; Q-B6a-116 (a) |
| `B6a-8 WDM1 plan touch 2026-11-30` | plan: re-gate WDM1-B16, -B19; B18/B20 hold check | done 2026-11-30 — Dashboard `2bc499e` (DM-DEC-49) | — | WDM1-B16 released (G-a-4 item 5 (a) 2026-10-14, Workspace f41d929; WRITE-05 todo, Phase B cells); WDM1-B19 detailed (K-3 done, C-24/C-25 in pinned 1.8.0; PAGE-17/-18 todo); B18, B20 held, text correct (SV-V1-JOBS/REVIEW-01, SC-V1-REGEN-01 todo; no parent field at 936abf3); SCOPE gains tests/auth/ProtectedRoute.test.tsx; one routed line in the V1 package's STATE.md (the owed "Amended" paragraph); auditor pass-with-fixes, F1–F5 taken (F6 kept); guards green, hygiene 0; no test, build or browser; Q-B6a-117/118/119 (a), listed for veto; Q-B6a-116 (a) not yet placed (owed to the next WDM1 plan touch) |
| `B6c-1` | PyApp workspace bootstrap | done 2026-10-13 — PyApp `62b5dd9` | — | re-skin, pin by pointer, unbound; roots D-2026-10-13-05; sentinel+harness routes (Q-B5-18/Q-A9P-04); DESIGN prose recovered, 71 cites; Q-B6c-01/02 (a) |
| `B6c-2` | PyApp census | done 2026-10-13 — PyApp `e203c95` | — | 164 hex (design_tokens.py, 0 QSS); Kit: 2 colour+369 dim open, 4 banned; 18 role-bypass files; 14 phase rows deferred (Q-B6a-02); Q-B6c-03/04 (a) |
| `B6c-3` | PyApp contracts, target | done 2026-10-13 — PyApp `de5551d` | — | 37 contracts (11 views, wizard frame+6 steps, 19 dialogs); Gallery the sole active target; 03 deferred DV-A9P-01 (74 rows); Q-B6c-05..10 (a); DV-B6c-02; UB-18 |
| `B6c-4` | PyApp comparison, gap map | done 2026-10-14 — PyApp `573590c` | — | 118 gaps: P0 1 (tokens.py unused), P1 13, P2 79, P3 25; owners B6c-5 11 / B6c-6 6 / B6c-7 41 / B6c-8 60; F-A9P 11 placed, 5 dismissed; AVD-PY-01..06; Q-B6c-11..13 (a) |
| `B6c-5` | PyApp forward surface; `G-c-1` | done 2026-10-14 — PyApp `cac2e5f` (r2) | — | re-skin form: 8 open rows reserve 3 / absorbed 2 / no-UI 3; 9 notes owed at B6c-7; settings 47 entries 25/9/13, 9 never read; G-c-1 put as Q-G-c-1-01..08 (open); Q-B6c-14 (a); UB-21 |
| `B6c-6` → split `B6c-6a` (to the gate), `B6c-6b` (after `event:G-c-2`) | PyApp IA, mockups, audit; `G-c-2`, `G-c-3` | done 2026-10-14 — PyApp `c1a48aa` (6a), SharedContracts `51f2bf5` + PyApp `12c27c1` (6b) | — | IA 12 pages (today's tree); Configuration 1.2.0 (11 desktop contracts, 11 mockups, 12 fixtures, 104 regions; no core change); audit 68 findings, 30 fixed; GUI routers retired; G-c-3: 13 items (a) under Q-G-10, item 7 follows Q-G-a-3-03 |
| `B6c-7` → split `B6c-7a` (to the gate), `B6c-7b` (after `event:G-c-4`) | PyApp classification, plan-batch, SCOPE; `G-c-4` | done 2026-10-14 — 7a PyApp `47d2ffc`, 7b PyApp `1336b22` (`cfb9fdb` plan + SCOPE, `e31b179` V1 writes, `1336b22` PRODUCT.md) | — | 68 rows / 22 batches PYDM1-B08..B29 in `implementation/Design_Migration_V1/` (65 todo in 20 batches; FIELD-01 blocked on `B5-10`; VGATE-02/QA-02 deferred); G-c-4 18/18 (a); auditor FAIL→PASS→PASS (3 rounds); guards 0 errors (128 batches / 380 rows), hygiene 0/0; V1: 9 anchor notes, DS-01..03 deferred, 8 DV requirements cells (CC-78, "implemented" not "done" — Q-B6c-25), PY1-B11 OPS-01, PRODUCT.md §4.1/§4.4; base sha `47d2ffc`; AVD-PY-07..11; ids CMP-02..05/SRC-02..03 (DMD-23); Q-B6c-24..29, -33..-36 (a); DV-B6c-17..19 |
| `B6c-8` | PyApp implementation (per batch) | held (every Phase B row implemented, needs-reverify; Q-B6c-164..173 queued for the next PYDM1 plan touch; B29 is Phase C; paused 2026-11-24 to hold the operator's 5-hour usage cap) | — | one row per batch below; Q-R-01 (a): mechanical checks only in Phase B, rows end needs-reverify; the harness closeout and every pytest/app leg wait Phase C (DV-B6c-*) |
| `B6c-8 PYDM1-B08` | foundation: Configuration 1.3.0 re-anchor, the adapter, the composed keys, `design_tokens` re-exports | done 2026-10-14 — PyApp `304dd54` (DMD-29..31) | — | TOK-01 done; TOK-02/03/04 needs-reverify (pytest DV-B6c-20; DV-B5-03, DV-A9P-06/08); pin 1.3.0 / Kit 1.12.0 (installer run, `.codex` untouched, harness parity 7/7); coverage 117/119 → 127/127; census 176 allowlisted → 0, banned 4 → 0; 132 aliases, 175 placeholders; `design_tokens.py` 623 → 77 lines; check-parity red-external (45 pre-existing impeccable mirror diffs, Q-B6c-37); reviewer pass with notes, both should-fix applied (DMD-31 cell amendment); 7 deviations; Q-B6c-37..42 (a) |
| `B6c-8 PYDM1-B30` | tooling: impeccable mirror re-sync; design file eol attributes (Q-B6c-37/42) | done 2026-10-14 — PyApp `50bf4a1` (+ amendment `bf6109f`, DMD-32) | — | TOOL-03/04 done; Kit check-parity 45 FAIL → pass; 32 design files `eol=lf`, no renormalisation diff; three `.agents`-only Codex-harness files deleted (deviation, **listed for veto**, Q-B6c-47); superproject harness parity 7/7 |
| `B6c-8 PYDM1-B09` | theme behaviour; the check glyph and url(); the harness asset → consumer route | done 2026-10-14 — PyApp `dc418ea` (DMD-33) | — | 4 rows needs-reverify (pytest DV-B6c-17/22; DV-A9P-02..05); run-all green, 0 new literals; icon route 3 targets, QSS route 8; C-08 and Settings `partial` in the matrix; reviewer pass with notes; 8 deviations; Q-B6c-43..46 (a) |
| `B6c-8 PYDM1-B10` | the role layer; drift tooling and the detector; scenario variants | done 2026-10-14 — PyApp `209920b` (+ amendment `6af60e2`, DMD-34/35) | — | 5 rows needs-reverify (pytest DV-B6c-25, DV-A9P-01/06, the real-import drift leg DV-B6c-24); 93 role reads converted, greps empty; the checker reads the emitted tokens and `banned-colors.json`; TOOL-05 bytecode-free loader; auditor pass, reviewer (fresh) pass; 5 deviations; Q-B6c-48..50 (a) |
| `B6c-8 PYDM1-B11` | dark-theme roles; category hues | done 2026-10-14 — PyApp `b201d39` (+ amendment `8812de3`, DMD-36/37; + the B9-5 cherry-pick `3357a39` on top) | — | 2 rows needs-reverify (pytest DV-B6c-26, DV-A9P-06); 49 light-only reads converted, `domain_color()` accessor; calendar chips and provider labels neutral; tag text by contrast; run-all 0 new literals, coverage 127/127; auditor fail→fixed, reviewer pass; new late batch PYDM1-B31 (closeout path coverage, TOOL-06); 5 deviations; Q-B6c-51..55 (a) |
| `B6c-8 PYDM1-B12` | the literal defects; colour literals and `pill_input`; per-widget sheets | done 2026-10-14 — PyApp `294a477` (+ amendment `462ff97`, DMD-38/39: B31 gains TOOL-07 and DARK-03) | — | 3 rows needs-reverify (DV-B6c-03/27/28, DV-A9P-07); 25 font sizes on `typography.*`; 83 → 13 `setStyleSheet` calls, component rules in both templates, 6 new placeholders; run-all 0 new literals (324 → 255); reviewer fail → fixed (the dialog scaffold's radius stays in code — `test_wg19`; DLG-01 moves it); coverage 127/127 against the pinned export (the live Kit is mid-K-4); 7 deviations; Q-B6c-56..60 (a) |
| `B6c-8 PYDM1-B13` | layout literals: views, dialogs and widgets; the wizard | done 2026-10-14 — PyApp `ad7e4b1` (+ amendment `74b1deb`, DMD-40/41: B31 TOOL-08, the pinned-export audit rule) | — | 2 rows needs-reverify (DV-B6c-03/29/30); 282 dimension reads + 410 layout integers on `token()` with no value change; off-scale values to the contract token or the nearest step; 51 layout sizes with no token allow-listed (Q-B6c-61: a Configuration layout-size group); wizard sheets 71 → 9; LIT-04 audit 3 → 0; reviewer (fresh) pass with notes (FORM-01's 1 px error border — veto-listed); Q-B6c-61..65 (a) |
| `B6c-8 PYDM1-B14` | dialogs: the C-11 frame, D-19, messages at the field, resilience | done 2026-10-14 — PyApp `c1a9087` (+ amendment `6ae1ed0`, DMD-42..44: B31 TOOL-09 and LIT-06, DLG-04's `resize()`, DLG-01's `test_wg19`) | — | 4 rows needs-reverify (pytest DV-B6c-31, DV-B6c-02/04/08/32, DV-A9P-01); the `DialogScaffold` radius in the templates (Q-B6c-60); run-all 0 new literals, 17 `resize()` lines allow-listed; D-19 on 1.3.0's `states.error.main` until the B27 re-pin (1.6.0 hover/active/on_main, the scrim); reviewers (resumed + fresh) pass with notes, fixes applied; a mid-batch cell amendment DMD-43 (veto-listed); Q-B6c-66..70 (a) |
| `B6c-8 PYDM1-B15` | toasts, notices, error and empty states, the offline member | done 2026-10-14 — PyApp `612bba7` (+ amendment `8b72976`, DMD-45: TOOL-09's 16th test, FIX-02..05 in B31, GRID-02 the Calendar day form in B28) | — | 4 rows needs-reverify (pytest DV-B6c-33, DV-B6c-04/08/34); STATES-02's done-when unmet in four places (DMD-47 → Q-B6c-72..75); the reviewer (fresh) caught a delete-toast defect (the pending delete committed the wrong plant) — fixed; a B14 `NameError` in `dialog_recovery.py` (`SPACE` unimported; ruff ignores F821 under `app/**`) fixed here → a standing pyflakes pass (Q-B6c-78); run-all 0 new literals; 6 deviations; Q-B6c-71..79 (a) |
| `B6c-8 PYDM1-B16` | the list row; status and confidence words; hues, accent, links | done 2026-10-15 — PyApp `d81a1e0` (+ amendment `3ac4c1b`, DMD-48: STATES-02's reading, STATES-03 in B31, the offline triggers, the pyflakes leg) | — | 3 rows needs-reverify (pytest DV-B6c-35, DV-B6c-04/08, DV-A9P-06); template census 255 → 245 (removals only); the isolated pyflakes pass 3 = HEAD's 3; reviewer pass (two should-fix fixed: an inherited `text_inverse`, an orphaned key handler); two mid-batch cell amendments DMD-49 (veto-listed); the USDA download swallows its failure (UB-27); Q-B6c-80..86 (a) |
| `B6c-8 PYDM1-B17` | controls: variants and primaries, disabled reasons and names, focus, disclosure and busy | done 2026-11-23 — PyApp `903d92c` (+ act-1 amendment `5568e6f`, DMD-51; restart `B6c-8-r2` on the first session's tree, master guide v3 g3-9; DMD-52, DMD-53) | — | 4 rows needs-reverify (pytest DV-B6c-36; DV-B6c-08, DV-B6c-04); found CTL-01 done, CTL-02/03 partial, CTL-04 missing, nothing discarded; run-all 0 new literals (245 → 245), coverage 127/127, placeholders 187 = 187, pyflakes 13 = 13; reviewer fail → fixed (step 6's enriched save re-enabled mid-download; text-align on QToolButton); scope 34/42 mapped, 8 refused (7 owned by TOOL-08/-09, state_helpers by none); Q-B6c-87..91 (a) |
| `B6c-8 PYDM1-B18` | components: panels, tabs and progress; charts; segments, count pill, popup, D-14 list, image viewer; the page header | done 2026-11-23 — PyApp `47723e1` (DMD-54) | — | 4 rows needs-reverify (pytest DV-B6c-37; DV-B6c-02, DV-B6c-08, DV-A9P-10); run-all 0 new literals (template literals 245 → 235), coverage 127/127, placeholders 187 = 187, pyflakes 10 = HEAD; the chart track on `surface_3` (the contract over the task note), the selected segment's weight cue; C-10 and Statistics `partial`; reviewer fail → 2 blocking (a test call without the new legend argument; the selected segment's colour-only cue) + 3 notes fixed; scope 19/22 mapped, 3 refused; Q-B6c-92/93 (a) |
| `B6c-8 PYDM1-B19` | copy: sentence case; italics, names and errors; escaping and stale design text | done 2026-11-23 — PyApp `df2a3e9` (DMD-55, DMD-56) | — | 3 rows needs-reverify (pytest DV-B6c-38; DV-B6c-03, DV-B6c-08); Title Case census 174 → 12 recorded exceptions across 28 files, contract wording where a contract writes the string; scientific names italic, "{parent} › {name}" paths, number-worded plurals, `{exc}` out of dialogs (logged, plain sentence shown); provider and user values as plain text, link labels escaped; run-all 0 literals, coverage 127/127, pyflakes 12 = HEAD; reviewer fail (one missed test string) fixed; the package's "Next actionable" row left on B19 (corrected at B20); Q-B6c-94..99 (a) |
| `B6c-8 PYDM1-B20` | shell: shortcuts, menus, disabled reasons; Dashboard: Need review, Open task, overdue | done 2026-11-23 — PyApp `eef6219` (DMD-57) | — | 2 rows needs-reverify (DV-B6c-08, DV-B6c-12, pytest DV-B6c-39); View shortcuts in sidebar order read from the actions, Tools "Review data conflicts…" to Admin review's conflicts tab, Export to PDF, Check for updates and Open user guide disabled with the contract's sentence, Edit's "Select a plant first.", three orphaned handlers removed; Need review opens Admin review with one distinct-plant count, the low-confidence cut-off 0.45 from `CONFIDENCE_DISPLAY`, Open task to the Calendar's month and popup, one local-date overdue rule; reviewer pass, six notes; Q-B6c-95 (a) not applied (needs a plan amendment — the plan touch); Q-B6c-100/101 (a); the package's Next actionable row corrected to B21 |
| `B6c-8 PYDM1 plan touch 2026-11-23` | plan: B31 rows and TOOL-09 cases for Q-B6c-87..101; the sidebar labels | done 2026-11-23 — PyApp `07f1418` (DMD-58) | — | B31 gains PY-DM-WORD-03 (Q-B6c-87), PY-DM-CMP-06 (Q-B6c-92), PY-DM-COPY-04 (Q-B6c-99), PY-DM-SHELL-02 (Q-B6c-95: SHELL-01 is implemented, so a new row), PY-DM-FIX-07 (Q-B6c-101); PY-DM-TOOL-09 grows by five module-path cases (Q-B6c-88/93/97/100); Q-B6c-89/90/91/98 accepted readings, Q-B6c-94/96 to the next Configuration step; auditor fail (a column header) fixed; guards green; the package's Expected next batch corrected to B21; Q-B6c-102 (a) |
| `B6c-8 PYDM1-B21` | Plants row menu and Health; Plant detail disabled reasons, re-enrichment, adopt and replace | done 2026-11-23 — PyApp `da45944` (DMD-59) | — | 4 rows needs-reverify (pytest DV-B6c-40 — the session's "DV-B6c-39" was taken by B20; DV-B6c-08, DV-B6c-12); Plants' row menu acts as named (Garden and Media tabs through `PlantDetailView.open_at`, per-row export, separate editors), "Health" column on the stored word; Plant detail's four not-yet controls disabled with their contract reasons, one-click Mark done; re-enrichment on the providers picked in D-03, D-14 saves in one transaction, missing-field chips open D-14 focused; adopt closes D-15/D-16, D-19 before a source replaces an entered value, "Approve" from Admin review, locale-formatted D-13; run-all 0 literals, coverage 127/127, pyflakes 5 = HEAD; reviewer pass, six notes; Q-B6c-103..105 (a) |
| `B6c-8 PYDM1-B22` | Search; Calendar task writes and colours | done 2026-11-23 — PyApp `3cff582` (DMD-60) | — | 3 rows needs-reverify (pytest DV-B6c-41; DV-B6c-08, DV-B6c-12); provider names from the registry (the reviewer's blocking "WFO" in the Add-plant wizard fixed), offline and error states where a provider raises (partial: seven providers swallow errors — Q-B6c-107); CAL-02's "blooming" grep hits one unread stat-card key (left as found, Q-B6c-110); run-all 0 new literals (235 pre-existing template literals), coverage 127/127, placeholders 186/186; scope 9/12 mapped; B21's DV-B6c-39 references corrected to DV-B6c-40 in the suite; Q-B6c-106..112 (a) |
| `B6c-8 PYDM1-B23` | Statistics; Locations counts, detail and delete | done 2026-11-23 — PyApp `a59d2b0` (DMD-61) | — | 3 rows needs-reverify (pytest DV-B6c-42; DV-B6c-08, DV-B6c-09, DV-B6c-12); Statistics without Recalculate, the header line, twelve-month sections; a parent location counts and lists its sub-locations' plants, the detail headed by its name, "Show plants here"; the delete prompt's leaf and parent wording, no descendant offered as parent; reviewer pass — the delete clears its tasks' location (SQLAlchemy), the cascade never fires, recorded for DV-B6c-09 (DMD-61 (5)); run-all 0 literals, coverage 127/127, pyflakes 1 = HEAD; Q-B6c-113..118 (a) |
| `B6c-8 PYDM1-B24` | Admin review; Sources jobs and health; one provider role vocabulary | done 2026-11-23 — PyApp `6adf770` (DMD-62) | — | 3 rows needs-reverify (pytest DV-B6c-43; DV-B6c-08, DV-B6c-10, DV-B6c-12); "Data conflicts (n)", D-12 titled per field with Apply enabled only on a choice and never default (the reviewer's blocking Enter-applies fixed in two rounds), D-04 and AI-extraction actions disabled with reasons, confidence words; Sources: health below API sources, Retry on failed refresh and enrichment jobs, the disabled "Review →", jobs carry their provider code; `app/gui/provider_roles.py` shared by Sources and Settings, "Unreachable", the offline notice on both panels; run-all 0 literals, coverage 127/127, pyflakes 6 = HEAD; scope 10/11 mapped; Q-B6c-119..125 (a) |
| `B6c-8 PYDM1-B25` | Settings: unread settings, sync and server, dialogs | done 2026-11-23 — PyApp `0abecf2` (DMD-63) | — | 3 rows needs-reverify (pytest DV-B6c-44; DV-B6c-02, DV-B6c-08, DV-B6c-12, DV-B6c-13); seven unread settings disabled with their reasons, switches showing what happens, care tasks skipped when "Auto-generate care tasks" is off, no "DE" region default; Connect re-shown on edit, D-19 before a server change naming the queued count, "{n} sync conflicts", a failed provider save stays unsaved, Restore through the main window, the offline notice after an unreachable sync, `SyncService.queued_change_count()` / `last_sync_unreachable()`; D-05 "Discard changes?", D-06 waits for its worker, D-08 Cancel and offline Start; reviewer pass; two Phase C reds predicted (Q-B6c-126/127); Q-B6c-126..131 (a) |
| `B6c-8 PYDM1-B26` | the Add-plant wizard: cancel and discard, inline messages, step 1–2 labels and toggles, skip and image limit, the adapter | done 2026-11-23 — PyApp `0338f49` (DMD-64) | — | 3 rows needs-reverify (pytest DV-B6c-45; DV-B6c-02, DV-B6c-12, DV-B6c-14, DV-A9P-01, DV-B5-03); one "Discard changes?" path for Escape, Cancel and close, Cancel on steps 2–6, skipped-step reasons, 20 message boxes replaced by in-step messages; visible "Plant name", manual path, masked Add key…, toggles say when they apply; Q-B6c-102 (a) "Turned off in Settings › Data sources" (DMD-64 (1) adds `enrichment_service.py`), Q-B6c-108 (a) names passed explicitly; skip saves no image, S-08 image limit, a new location rolls back with a failed plant insert, `design_tokens.py` deleted (14 files on the adapter); open: ADD-03's scroll half (DV-A9P-01) and one grep leg (Q-B6c-133); reviewer fail (two record findings) handled; Q-B6c-132..136 (a) |
| `B6c-8 PYDM1 plan touch 2 2026-11-23` | plan: TOOL-09 cases and rows for Q-B6c-103..136 | done 2026-11-23 — PyApp `7435d8d` (DMD-65) | — | TOOL-09 +10 module-path cases (23–32, a fourth test file); FIX-06 also removes `STAT_CARD_ICON_ROLES`; TOOL-10 first in B31 (the two predicted Phase C reds, Q-B6c-126/127); PYDM1-B32 (FIX-08, SEARCH-02, PLANTS-02, FIX-09, LOC-03) and PYDM1-B33 (SWEEP-01, SRC-04, SET-04, ADD-04, ADD-05) split for sizing (the skill over the note's "one new batch"); GRID-01, LOC-02, ADD-03 dated amendments (ADD-03's grep the only narrowing); Configuration-owned answers one deferred decision; DV-B6c-09 dated note (Q-B6c-114); next PYDM1-B28; Q-B6c-137/138 (a) |
| `B6c-8 PYDM1-B28` | QSS stroke widths on tokens; the Calendar month grid on C-25; the Locations tree on C-24 | done 2026-11-23 — PyApp `a98ffd8` (DMD-66) | — | BORDER-01, GRID-01, TREE-01 needs-reverify (pytest DV-B6c-46; DV-B5-03, DV-B6c-04, DV-B6c-08); GRID-02 still blocked (a Configuration re-pin at 1.8.0 or later, unplanned); templates' open literals 235 → 0 (32 allowlist records), two widths 2px → 3px on purpose (selected frame, today ring); C-25 markers, "+{n} more", one tab stop, the legend lists only what is drawn; C-24 arrow focus, tint and weight, `space.6` indent; reviewer fail on the radio ring's 2px (kept allow-listed, leg open — DMD-66 (1), Q-B6c-139); placeholders 198 = 198; scope 12 targets, none refused; Q-B6c-139..141 (a) |
| `B6c-8 PYDM1 plan touch 3 2026-11-23` | plan: B31 split (Q-B6c-138); allowlist narrowing (Q-B6c-141) | done 2026-11-23 — PyApp `7fd5307` (DMD-67) | — | B31 keeps TOOL-10 first + TOOL-06..08 (independent); B34 TOOL-09, FIX-03..05 (independent); B35 LIT-06, FIX-02, DARK-03, FIX-06; B36 STATES-03, CMP-06, WORD-03, SHELL-02; B37 COPY-04, FIX-07, new LIT-07 (the 1px/2px records name their selectors + a per-selector test); B32 → B34/B35/B36, B33 → B31/B35/B36; Q-B6c-139/140 Configuration notes, BORDER-01's leg open on 139; B29 left as found (no batch requires B37 — Q-B6c-142); auditor fail on B29 only; guards green; next PYDM1-B31; Q-B6c-142 (a) |
| `B6c-8 PYDM1-B31` | tooling: the two predicted Phase C red fixes (TOOL-10) and three module-path test files | done 2026-11-23 — PyApp `710fe2a` (DMD-68) | — | 4 rows needs-reverify (pytest DV-B6c-47, TOOL-10's before DV-B6c-44); TOOL-10: both Settings stand-ins answer `last_sync_unreachable()`, the D-05 test closes through `reject()` with no D-19; TOOL-06/07/08 new module-path test files (TOOL-08 seeds through the real `SyncService`, only a scripted sync-server client stands in); scope now maps all seven paths; no `app/` or QSS change; TOOL-07's done-when stale since B21's Health words (DMD-68 (1), Q-B6c-143); test-file literal census red only on 18 pre-existing test inputs (Q-B6c-144); reviewer pass; Q-B6c-143/144 (a) |
| `B6c-8 PYDM1-B34` | tooling: module-path coverage for 32 paths; three dialog fixes | done 2026-11-23 — PyApp `a7ce599` (DMD-69) | — | 4 rows needs-reverify (Phase C legs DV-B6c-48); TOOL-09 maps all 32 refused modules through four new test files (scope exit 2 → 0); FIX-03 the instance editor compares the price as typed, only Save parses it; FIX-04 the conflict dialog's keep-current has its own id and Apply branches on it — the reviewer's blocking finding (an exclusive QButtonGroup ignored the uncheck) fixed; FIX-05 switching tags with unsaved edits asks the discard prompt; mypy clean on the three dialogs; design audit green from the pinned export; Q-B6c-145/146 (a) |
| `B6c-8 PYDM1-B35` | literals, dead Settings tabs, dark tag swatches, orphaned maps | done 2026-11-24 — PyApp `6f0b18f` (DMD-70) | — | 4 rows needs-reverify (Phase C legs DV-B6c-49; DV-B6c-03, DV-A9P-06); LIT-06 the priority buttons' icons on `size.button.sm.icon_size`, the other 26 dimension integers allow-listed (26 of 26); FIX-02 `_ImagesTab`, `_ImportExportTab` and their orphaned header helper deleted; DARK-03 Purple and Grey swatches on tokens, swatches under 4.5:1 2 → 0 in both themes; FIX-06 `PROVIDER_OUTCOME_ICONS` and `STAT_CARD_ICON_ROLES` removed (CAL-02's grep now empty); design audit green from the pinned export, mypy clean; reviewer pass; Q-B6c-147 (a) |
| `B6c-8 PYDM1-B36` | the offline notice level; the image viewer backdrop states; confidence words; sidebar labels | done 2026-11-24 — PyApp `7deec5c` (DMD-71) | — | 4 rows needs-reverify (Phase C legs DV-B6c-50; DV-B6c-08, DV-B6c-34, DV-A9P-06); STATES-03 a `neutral` card variant and a `NoticePanel` `offline` level for the four named offline members; CMP-06 `media_backdrop_hover` / `_active` in both themes (15.62:1, 13.79:1); WORD-03 confidence words in the provenance and Sources columns; SHELL-02 "Admin review", "Sources & imports"; design audit green from the pinned export, placeholders 202/202, mypy clean; reviewer pass; Q-B6c-148 (a) |
| `B6c-8 PYDM1-B37` | provider text as plain text; one confidence-band home; allowlist records name their selectors | done 2026-11-24 — PyApp `57efeed` (DMD-72) | — | 3 rows needs-reverify (Phase C legs DV-B6c-51; DV-B6c-08); COPY-04 the provider name and meta line plain text in both provider-detail dialogs; FIX-07 `confidence_style_key` reads `CONFIDENCE_DISPLAY` (identical bands); LIT-07 the four 1px/2px allowlist records name selector and property (`selectors (Q-B6c-141):`) and a new check reads the real templates and allowlist; design audit green from the pinned export, mypy clean; reviewer pass, no findings |
| `B6c-8 PYDM1-B32` | name-service accessor; providers raise their errors; profile-row menu reason; dead SQL builder removed; failed delete on the toast | done 2026-11-24 — PyApp `e8786dc` | — | 5 rows needs-reverify (Phase C legs DV-B6c-52; DV-B6c-08, DV-B6c-12, DV-B6c-14); FIX-08 `PlantSearchService.name_resolution_service`; SEARCH-02 the seven taxonomy providers raise instead of returning `[]`, Enrichment records a failed search as a failure; PLANTS-02 "{plant} has no garden instance." on a profile row; FIX-09 `build_query` and `_LocationTreeWidget` removed; LOC-03 "Couldn't delete {location}." toast with Retry (the check refuses the delete through a temporary SQLite trigger); reviewer pass, two non-blocking (one fixed, one Q-B6c-149); Q-B6c-149..151 (a) |
| `B6c-8 PYDM1-B33` | small mismatches; offline notice on a failed read; Settings primaries and Sign in reason; creation rollback checks; step 6 waits and no double save | done 2026-11-24 — PyApp `708af6f` (DMD-74) | — | 5 rows needs-reverify (Phase C legs DV-B6c-53; DV-B6c-08, DV-B6c-12, DV-B6c-13, DV-B6c-14); SWEEP-01 equal outline Approve/Reject, "Confidence" headers, "Refresh provider health", no "(#id)", four unused imports removed; SRC-04 the notice re-stated on a failed health read; SET-04 Sync now outline, Sign in disabled with its reason while no server is stored, the restore copy key; ADD-04 location-rollback checks through a temporary SQLite trigger; ADD-05 step 6 waits for background work, Save plant stays disabled after a written save (the reviewer's two blocking findings fixed); design audit green, contrast 110/0; Q-B6c-152/153 (a) |
| `B6c-8 PYDM1 plan touch 4 2026-11-24` | plan: B29 names every Phase B batch (Q-B6c-142); amendments and rows for Q-B6c-143..153 | done 2026-11-24 — PyApp `727252c` (DMD-75) | — | B29's Requires and VGATE-02 name B08, B30, B09 … B28, B31, B34–B37, B32, B33, B38, B39 by key; dated amendments TOOL-07 (Q-143), FIX-03 (Q-145), TOOL-09 and FIX-05 (Q-146), SET-04 anchor; PYDM1-B38 (FIX-10 every OTL request honours `--offline` — first, SEARCH-03, FIX-11, TOOL-11) and PYDM1-B39 (LIT-08, STATES-04, SET-05); Q-144 a STATE reading; auditor pass; guards green; next PYDM1-B38; Q-B6c-154..156 (a) |
| `B6c-8 PYDM1-B38` | OTL honours the offline mode; Wikidata and OTL raise the standard errors; dead `_in_clause` removed; creation-test libraries under `.tmp/` | done 2026-11-24 — PyApp `e39f58f` (DMD-76) | — | 4 rows needs-reverify (Phase C legs DV-B6c-54; DV-B6c-12); FIX-10 OTL's `_post_json` refuses under `--offline` (the Add-flow enrichment leak closed); SEARCH-03 Wikidata no longer maps every lookup error to a connection error, OTL raises `ProviderHTTPError` with the status — "failed" for a server error, "offline" only for a lost connection, and Enrichment stores a server error as "Server error" (DMD-76 (2)); FIX-11 `_in_clause` removed; TOOL-11 libraries under `tmp_path`; mypy clean, design audit green from the pinned export; reviewer pass |
| `B6c-8 PYDM1-B39` | named size constants; the first-sync offline notice; Sign in after a failed issuer lookup | done 2026-11-24 — PyApp `615829c` (DMD-77) | — | 3 rows needs-reverify (Phase C legs DV-B6c-55; DV-B6c-03, DV-B6c-08, DV-B6c-13, DV-B6c-34); LIT-08 the hero corner on `radius.lg`, the toggle switch's three constants allow-listed (10 of 10 recorded); STATES-04 `firstSyncOfflineNotice` on the offline level; SET-05 Sign in's prerequisite reads `is_configured()` (URL and issuer), the check answers the issuer with HTTP 503 through an `httpx.MockTransport`; mypy clean, gallery 127/127; reviewer pass, no findings |
| `B6c-8 PYDM1 plan touch 5 2026-11-24` | plan: B27 re-gate; rows for Q-B6c-154..156 | done 2026-11-24 — PyApp `73c28ab` (DMD-78) | — | B27 re-gated (B5-10 `b4b389d` and B5-11 `936abf3` landed — the blocker was stale): TOK-05 new (re-pin to Configuration 1.8.0, Kit 1.13.0 `6b822b3`), FIELD-01 todo detailed, SHELL-03 new (GAP-PY-086); GRID-02 todo (requires TOK-05, FIELD-01; B28 requires B27); stripes not adopted (desktop page contracts keep none, Q-B6c-157); PYDM1-B40 (FIX-12 the PFAF and image offline guards — both callers unguarded, SET-06, TOOL-12..14); B29 and VGATE-02 name B40; auditor fail, 2 blocking fixed; guards green; Q-B6c-157/158 (a) |
| `B6c-8 PYDM1-B40` | the PFAF and image-download offline guards; Connect asks only on a real change; test libraries under `.tmp/` | done 2026-11-24 — PyApp `0b136dc` (DMD-79) | — | 5 rows needs-reverify (Phase C legs DV-B6c-56; DV-B6c-13); FIX-12 PFAF's page fetch and `ImageService.process_and_store` check `is_offline_mode()` first (the last two unguarded request paths closed; the offline check script prints []); SET-06 Connect asks "Change the sync server?" only when a stored value changes; TOOL-12..14 eleven test files' libraries and scratch on `tmp_path`; mypy clean, design audit green from the pinned export; reviewer pass, no finding; Q-B6c-159 (a) |
| `B6c-8 PYDM1-B27` | the re-pin to Configuration 1.8.0 / Kit 1.13.0; field boundaries; the compact rail at the minimum width | done 2026-11-24 — PyApp `2eb9ba7` (DMD-80) | — | 3 rows needs-reverify (Phase C legs DV-B6c-57; DV-B5-03, DV-B6c-04, DV-B6c-08); TOK-05 pin design 1.8.0 (SharedContracts `936abf3`) / Kit 1.13.0 (`6b822b3`), installer 14 paths byte-equal to the tag, 162 synced files byte-equal (63 assets), stack and impeccable regenerated, matrix rows for C-26…C-30 and the Garden plan page, destructive colours on the 1.6.0 error roles, the 39-file contract delta recorded (`validation/PYDM1-B27_contract-delta.md`); FIELD-01 `border_strong` on `input_bg` with `accent_border` hover, tinted chevrons, `_track_colors()`; SHELL-03 the compact rail at ≤ 1024; pin, drift, assets, coverage 152/152, contrast 0 failed (field pairs 3.22–3.68:1), parity one frozen `.codex` diff; reviewer pass; Q-B6c-160..162 (a) |
| `B6c-8 PYDM1-B28 GRID-02` | the Calendar day form ("+{n} more") | done 2026-11-24 — PyApp `791ac6e` (DMD-81) | — | GRID-02 needs-reverify (Phase C legs DV-B6c-58; DV-B6c-04, DV-B6c-08); "+{n} more" a small ghost button with its contract name, the popup's day form (heading, count, rows with marker shape and words, task type and description), arrow keys between rows, a row swaps in the task form, Escape returns focus; template-only styling; a new check on a migrated SQLite library with four real tasks; design audit green (66 allow-listed, none new), placeholders 204/204; reviewer fail (done tasks lacked "done") fixed; B28 implemented; Q-B6c-163 (a) |
| `B6c-8 PYDM1 plan touch 6 2026-11-24` | plan: rows for Q-B6c-158..163 (the 1.8.0 delta, offline Connect and Sign in) | done 2026-11-24 — PyApp `ed00c58` (DMD-82) | — | PYDM1-B41 (SET-07 offline Connect and Sign in — first, SET-08 provider-save error text, CTL-05 the Gallery's disabled knob, FIX-13 unused import), B42 (SHELL-04 nav-icons, SHELL-05 "Local only" line and singular counts, SHELL-06 one announcement for a region-error burst), B43 (ADMIN-02, DETAIL-04, DETAIL-05, SEARCH-04), B44 (GRID-03 day selection — unowned since 1.8.0, GRID-04 "done" on markers); B29 and VGATE-02 name B41–B44; Q-B6c-161 a deferred Configuration row; auditor fail (SET-07's check could pass without its guard) fixed; guards green; Q-B6c-164..168 (a) |
| `B6c-8 PYDM1-B41` | offline Connect and Sign in; the provider-save error; the disabled switch knob; an unused import | done 2026-11-24 — PyApp `bc686aa` (DMD-83) | — | 4 rows needs-reverify (Phase C legs DV-B6c-59; DV-B6c-03, DV-B6c-08, DV-B6c-34); SET-07 Connect and Sign in disabled under `--offline` with `settings.desktop.offline.sync`, both handlers return before any request (one extra call `refresh_status` → `_update_connect_visibility()`, Q-B6c-169); SET-08 `settings.desktop.error.provider_save`, the check makes the save fail through a SQLite trigger; CTL-05 `_knob_colors()`, the Gallery's C-09 disabled knob; FIX-13 the unused import removed with a commercial-only-branch check; design audit green (0 literals), coverage 152/152, mypy clean; reviewer pass, two minor (one fixed, one recorded); Q-B6c-169 (a) |
| `B6c-8 PYDM1-B42` | nav-icons in the sidebar; the "Local only" status line; one announcement for a region-error burst | done 2026-11-24 — PyApp `f84513d` (DMD-84) | — | 3 rows needs-reverify (Phase C legs DV-B6c-60; DV-B6c-03, DV-B6c-04, DV-B6c-08); SHELL-04 the nine destination icons from the synced `nav-icons` family with its fallback; SHELL-05 "Local only · {n} plants · {n} tasks due", singular at one, no resting "Ready"; SHELL-06 the twelve region-load notices report to one announcer — one assertive announcement per burst; design audit green (0 literals), coverage 152/152, mypy clean; reviewer pass, no findings; Q-B6c-170 (a) |
| `B6c-8 PYDM1-B43` | Apply's disabled reason; task delete confirmation; the not-editable-yet reasons; the pre-search line | done 2026-11-24 — PyApp `7cf6b5d` (DMD-85) | — | 4 rows needs-reverify (Phase C legs DV-B6c-61; DV-B6c-04, DV-B6c-08); ADMIN-02 "Choose a value to keep first." as visible text below the conflict dialog (Apply stays outline — Q-B6c-120); DETAIL-04 "Delete {task}?" then "Task deleted."; DETAIL-05 the five fields Edit profile cannot edit are disabled buttons with visible reasons; SEARCH-04 the contract's pre-search sentence, no provider named (the provider-list builder and `enabled_provider_names` removed); design audit green (0 literals), coverage 152/152, mypy clean; reviewer pass, one suggestion taken; Q-B6c-171/172 (a) |
| `B6c-8 PYDM1-B44` | Calendar day selection; "done" on the grid markers | done 2026-11-24 — PyApp `18cd5d1` (DMD-86) | — | 2 rows needs-reverify (Phase C legs DV-B6c-62; DV-B6c-04, DV-B6c-08); GRID-03 one selected day (click outside the markers, Enter or Space), C-25's selected mark in both templates, ", selected" in the accessible name, survives a redraw, opens nothing; GRID-04 "{plant} done" on markers and in their accessible names; placeholders 204/204, design audit green (66 allow-listed, none new), coverage 152/152; reviewer pass; every PyApp Phase B row implemented; Q-B6c-173 (a) |
| `B6b-1` | AndroidApp workspace bootstrap | done 2026-10-13 — AndroidApp `6ad8087` | — | restructure brief, unbound; 16 phase rows in ADM1-B00..B07; roots D-2026-10-13-05; hook file added; design-authority row repointed; Q-B6b-01..04 (a) |
| `B6b-2` | AndroidApp census | done 2026-10-13 — AndroidApp `e9ac4a8` | — | 215 literals (87 colour, 128 dim; 82 dp UI); 6 banned lines; mirror 58/27/49; 65 ops/51 reached; CM-01..04 confirmed; README fixed; Q-B6b-05..07 (a) |
| `B6b-3` | AndroidApp contracts, target | done 2026-10-13 — AndroidApp `c02f9bb` | — | 15 contracts (3/5/7; 8 contracted, 7 partial); 4 of 9 routes drift; 11 targets, 4 active; 03 deferred DV-A9A-b; 15 ADM1 rows deferred; Q-B6b-06 closed; UB-16 |
| `B6b-4` | AndroidApp comparison, gap map | done 2026-10-13 — AndroidApp `e6247a7` | — | 62 gaps: P0 1, P1 10, P2 39, P3 12; owners B6b-5 21 / B6b-6 13 / B6b-7→8 27 / C 1; F-A9A 14 placed, 9 dismissed; Q-B6b-08..10 (a); UB-17 |
| `B6b-5` | AndroidApp forward surface; `G-b-1` | done 2026-10-14 — AndroidApp `762bc1e` | — | 28 rows: reserve 21 / absorbed 3 / no-UI 4; 12 mandated absent; 40 settings keys 4/5/31; IM-Q1..8; G-b-1 put as Q-G-b-1-01..09 (open); Q-B6b-11/12 (a) |
| `B6b-6` → split `B6b-6a` (to the gate), `B6b-6b` (after `event:G-b-2`) | AndroidApp IA, mockups, audit; `G-b-2`, `G-b-3` | done 2026-10-14 — 6a AndroidApp `32ad3e6`; 6b SharedContracts `9e76d06` (Configuration 1.4.0: 16 phone page contracts, 2 pattern sections, 16 mockups + index, 17 fixtures, 3 product-contract amendments) + AndroidApp `28101da` (IA §0, audit 06c, G-b-3 put) | — | 1.4.0 is non-core (digests stay 1.3.0's); each client re-syncs the non-core files and moves its pin to 1.4.0 in its first -8 row; validator 110/0, coverage 127/127, literal census 0 over 19 files; 52 findings (26 fix-now applied, 14 fix-in-batch, 13 escalated); G-b-3: items 1–8, 13 (a) under Q-G-10, items 9–12, 14–18 flagged → the operator (§O step 4a); Q-B6b-16..19 (a); DV-B6b-07..09 |
| `B6b-7` → split `B6b-7a` (to the gate), `B6b-7b` (after `event:G-b-4`) | AndroidApp classification, plan-batch, SCOPE; `G-b-4` | done 2026-10-14 — 7a AndroidApp `c11052d`, 7b AndroidApp `a82cc91` (`32f2b37` plan + SCOPE, `a82cc91` V1 writes) | — | 45 rows / 16 batches ADM1-B08..B23 in `implementation/Design_Migration_V1/` (41 todo in B08–B21; B22 blocked skeleton; B23 deferred); CC-01 split into TOK-01 (re-sync 1.3.0+1.4.0+1.5.0, re-pin) and TOK-06 (installer re-run, SCOPE §2 paths); auditor FAIL→FAIL→PASS; guards 0 errors (146 batches / 430 rows), hygiene 0/0; V1: 30 anchor notes, DS-01/05 deferred, DV-02/03/10/11/12/13 cells name the rows (implemented, not done), DV-06 todo with TGT-12, 25 design-audit legs; base sha `c11052d`; the PLANTS-02 / item-15 blocks are stale (answered 17:05 UTC) → the ADM1-B08 session's amendment; Q-B6b-25..28 (a); DV-B6b-15; RC-B6-18 |
| `B6b-6c` | SharedContracts patch: the Configuration halves of the operator's G-b-3/G-b-4 answers (Q-B6b-19 (a)) | done 2026-10-14 — SharedContracts `7911c98` (Configuration 1.5.1, patch; no digest moved) | — | inserted 2026-10-14 after the operator's "all recommended" 17:05 UTC: viewer specimens + `shell.disabled.viewer` (G-b-3 9), the lifecycle word on the Plants row + the "Plant status" facet (10), the Add page's "In your catalog" primary (11), "Also complete {type} task" (12), the ghost "Sign in with another account" (14), Retry on the plant page's job (15), APG-08.R4 product-gap markers (16), MobilePageContract_add.md's product text (17), C-14's tab list and nav-label role, the facet list, the stale Settings line and "reminder defaults" (G-b-4 15, 17); design 1.5.1; after B5-10 (`b4b389d`), before B6b-8's first row; DR-1.5.1-01..13: items 9, 10, 11, 12, 14, 15, 16, 17 and G-b-4 15/17 done, item 18 to the Workspace lane (CC-82), item 6 recorded only (the chip stays); Q-B5-31 done; validator 124/0, coverage 127/127, census 0 over 19 files; three writes in `page-contracts/android/` (the product contracts the items name); Q-B6b-29..33 (a); DV-B6b-16/17 |
| `B6b-8` | AndroidApp implementation (per batch) | todo (runnable next: ADM1-B26 — AN-DM1-WRITE-01 re-planned on SyncScheduler.observeNetworkAvailable by the ADM1 plan touch of 2026-11-30, AMEND-PT2, Q-B6b-96 (a); every other Phase B row implemented; ADM1-B23 in Phase C; Conductor master guide v3 g3-18) | — | one row per batch below; Q-R-01 (a): mechanical checks only in Phase B (no Gradle, emulator or test), rows end needs-reverify; the closeout at Phase C |
| `B6b-8 ADM1-B08` | foundation: Configuration 1.5.1 re-sync and re-pin; `Tokens.kt`; the ColorScheme on roles; typography and shapes | done 2026-10-14 — AndroidApp `eb61d18` (+ amendment `b25b68c`: gate blocks lifted, CC-83, IM-P05/06) | — | 5 rows needs-reverify (DV-A9A-*, DV-B6b-10/18; the Phase C Gradle closeout); pin design 1.5.1 / Kit 1.12.0 (installer: 5 paths, `.codex` untouched, harness parity 7/7); 90 files byte-equal; coverage 117/117 → 127/127, contrast 124/0; `Color.kt` orphaned (TOK-05 deletes); Material 3 1.2.1 slot mapping corrected after the reviewer (cards on `surface_1`, chips `full`); `border.width.*` absent from `Tokens.kt` — Kit compose emitter gap (RC-B6-19, sent to K-4); auditor fail→fixed, reviewer pass-with-findings (nudged, not fresh — veto-listed); Q-B6b-34..40 (a) |
| `B6b-8 ADM1-B09` | the role layer and the spacing aliases; the 82 dp literals; the hand mirror retired; the launcher | done 2026-10-14 — AndroidApp `7a6c811` (+ amendment `5260a0b`: TOK-06 done, TOK-05 files, V1 CARE-02 cells) | — | 4 rows needs-reverify (DV-A9A-a/b/j, DV-B6b-08/19); `PlantLibraryRoles.kt` light/dark; census 87 colour · 121 dimension · 4 banned → 0 · 14 · 6 allowlisted · 0; `Color.kt`, `Spacing.kt`, the drift script deleted (THEME-01's banned clause closes); LIT-01 68/82 — 14 literals wait a `:core:design` dependency in `feature/auth` and `feature/more` (Q-B6b-41, the ADM1-B10 session's amendment); auditor fail→fixed, reviewer pass-with-findings (one run); 4 deviations; Q-B6b-41..45 (a) |
| `B6b-8 ADM1-B10` | launch theme; Appearance | done 2026-10-14 — AndroidApp `02b56e6` (+ amendment `071efd1`: LIT-01's `:core:design` dependency and its last 14 literals, the byte-exact rule) | — | 2 rows + LIT-01 needs-reverify on Phase C legs only (DV-A9A-a/h/j, DV-B6b-08/10/20/21); product census 0 colour · 0 dimension · 6 allowlisted; `plant_library_device_prefs` DataStore read before `setContent`; `Theme.DeviceDefault.DayNight`; auditor fail→fixed, reviewer pass-with-findings (the Theme radio group's help inside the group); 7 deviations; Q-B6b-46..49 (a) (49: the runbook's "Edit tool only" phrases corrected in this commit) |
| `B6b-8 ADM1-B11` | the bottom bar; the icons | done 2026-10-14 — AndroidApp `17a2bef` | — | 2 rows needs-reverify (DV-A9A-a/b/g/j, DV-B6b-08/09/22); bar order Home · Plants · Add · Tasks · More on `surface_2`/`text_secondary`, the current tab's `selected_bg` indicator; six Material Symbols drawables replace `material-icons-extended` (12 `24dp` literals allowlisted permanent, Q-B6b-50); the hairline waits the re-pin to Kit 1.13.0 / Configuration 1.6.0 (`border.width` emitted at K-4) → a re-pin batch before ADM1-B14 (Q-B6b-51); reviewer pass-with-findings; 5 deviations |
| `B6b-8 ADM1-B12` | the routes of record; the titles | done 2026-10-14 — AndroidApp `441a5bf` (+ amendment `6c12d83`: batch ADM1-B24 planned — the re-pin to Kit 1.13.0 / Configuration 1.6.0, TOK-07 + ICON-02 from `nav-icons`, before B14) | — | 2 rows needs-reverify (DV-A9A-a/b/g/j, DV-B6b-05/09/23..25); `settings`, `sync` (conflicts folded in), `capture_flow` out of `add_plant_flow`, `plant_detail?tab=`, `plants?placeSyncId=`; the IA title map, Today with the garden name; auditor died → inline §7 pass; reviewer pass-with-findings; 12 deviations; Q-B6b-52..58 (a); the back icon has no `nav-icons` entry → B5-11 |
| `B6b-8 ADM1-B13` | C-17 states; C-16 badge, status slot and notices; the C-05 button | done 2026-10-14 — AndroidApp `1cd8448` (+ amendment `d81e09c`: B24 pins the Configuration named at launch; B12's owner notes) | — | 3 rows needs-reverify (DV-A9A-a/f/j, DV-B6b-14/19/26/27); `StateQuartet.kt`, `StatusBadge.kt`, `Notice.kt`, `PlantButton.kt`, five roles added to the role layer (AMEND-B13b, in-batch); census unchanged 0/0/18; md and sm buttons draw at the 44 dp floor (AVD-04); reviewer pass-with-findings; the launch note misdescribed B13's content (the package was followed); Q-B6b-59..64 (a) |
| `B6b-8 ADM1-B24` | foundation: Kit 1.13.0 and Configuration 1.8.0 re-pin; nav-icons; the hairline | done 2026-10-14 — AndroidApp `fb27c25` | — | 2 rows needs-reverify (DV-A9A-a/b/j, DV-B6b-22/23/28); 158 synced paths byte-equal to `936abf3` (63 new assets); `Tokens.kt` with `BorderWidth*`, `SizeShellLayout*`, sp sizes; installer 14 paths (`check-assets.mjs`, `kit-ref.mjs` new; the `Kit:` lines; the design-audit skill row), `.codex` untouched, harness parity 7/7; coverage 127/127 → 152/152, contrast 194/0, `check-assets` 60/0; six nav drawables from the family, the back icon auto-mirrored, the hairline on `borderSubtle`; TOK-01/TOK-04/NAV-01's border clauses closed; `check-parity` red on the frozen `.codex` design-audit copy (Q-B6b-65); reviewer (fresh) pass; 7 deviations; Q-B6b-65..67 (a) |
| `B6b-8 ADM1-B14` | form rows; the list row and the italic name; C-13 rows; the chip group; the B13 edges and the destructive label | done 2026-10-15 — AndroidApp `1e2b727` (+ amendment `67c4b51`, AMEND-B14: the new row COMP-11, TOK-07's parity leg) | — | 5 rows needs-reverify (DV-A9A-a/f/j, DV-B6b-14/15/26/29/30); five new compositions (`FormRow`, `SelectField`, `ListRow`, `SettingsRows`, `ChoiceChipGroup`); the destructive label on `StatesErrorOnMain`, the B13 edges and focus rings on `BorderWidth*`; census 0/0/18, coverage 152/152, contrast 194/0; reviewer fail → fixed (a wrong `ExperimentalLayoutApi` import, two cell amendments); 6 deviations; Q-B6b-68..72 (a) |
| `B6b-8 ADM1-B15` | the screen header; C-11 dialog and bottom sheet; the diff pair; C-24/C-25 | done 2026-10-15 — AndroidApp `9f95224` | — | 4 rows needs-reverify (DV-A9A-a/f/j, DV-B6b-08/14/31); six new compositions (`ScreenHeader`, `ConfirmDialog`, `PlantBottomSheet`, `DiffPair`, `PlaceTree`, `ReschedulePicker`, 1271 lines); the reviewer caught a latent crash (focus return from `onDispose` throws in runtime 1.6.8) — fixed; census 0/0/18, coverage 152/152; the W3 compositions complete; 9 readings; Q-B6b-73..76 (a) |
| `B6b-8 ADM1-B16` | Sign in; Choose a garden; First sync | done 2026-11-23 — AndroidApp `12d1d48` | — | 3 rows needs-reverify (DV-A9A-a/j, DV-B6b-11, DV-B6b-32); the three gate pages on their phone contracts in one gate frame, the first-sync cause carried from the worker; work of 2026-10-15 closed by B6b-8-r2 (master guide v3 g3-10): the reviewer pass-with-findings (Next prompt moved, Sign in notices' live regions added, C-15-in-feature left for veto), audits re-run green; census 0/0/18, coverage 152/152; 12 readings; Q-B6b-77..84 (a) |
| `B6b-8 ADM1-B17` | Today; Plants; the plant | done 2026-11-23 — AndroidApp `07c6e4f` (AMEND-B17, B17-RUN) | — | 3 rows needs-reverify (DV-A9A-a/j, DV-B6b-08, DV-B6b-05, DV-B6b-33); Today's recent plants as list rows with per-section states; Plants' labelled search with Clear and the match count, two empty states; the plant page's identity block and three tabs on `?tab=`, open tasks with named checkboxes; AMEND-B17 adds `FormRow.kt`'s control slot and `StatusBadge.kt`'s state word; the contract's hint wording over the cell's; reviewer pass-with-findings (Retry cleared kept rows) fixed; census 0/0/18, coverage 152/152; 11 readings; Q-B6b-85/86 (a) |
| `B6b-8 ADM1-B18` | Add: the catalog search; details and saved | done 2026-11-23 — AndroidApp `c06565a` (AMEND-B18, B18-RUN) | — | 2 rows needs-reverify (DV-A9A-a/j, DV-B6b-08, DV-B6b-12, DV-B6b-34); one name field filtering the synced catalog as you type, matches as list rows with the "In your catalog" badge, the no-match state; the place select grouped by top-level place, the custom-name hint, Confirm the one primary with "Saving…" and a refused second save, the failed save and no-garden case with Retry keeping entries, the saved state; AMEND-B18 adds one call in `PlantLibraryNavGraph.kt`; reviewer pass-with-findings (same-named places merged) fixed; census 0/0/18, coverage 152/152; Q-B6b-87/88 (a) |
| `B6b-8 ADM1-B19` | Camera; Review photo | done 2026-11-23 — AndroidApp `3dab082` (B19-RUN) | — | 2 rows needs-reverify (DV-A9A-a/b/j, DV-B6b-12, DV-B6b-35); "Starting the camera…", one round shutter named "Capture photo" refusing a second press, "Open settings" on the permission notice, a failed capture with Retry deleting the half-written file; Review photo fitted with loading and error states, Retake and Use photo in the bottom bar, the missing-photo state, unused photos deleted on Retake and Back; README and comment on the current navigation; reviewer six findings — two fixed (a crash on Retry after a start failure; a stale missing-photo flash), the permission re-ask recorded as a deviation, three left for owners; census 0/0/18, coverage 152/152; Q-B6b-89/90 (a) |
| `B6b-8 ADM1-B20` | Tasks; More | done 2026-11-23 — AndroidApp `3cacc35` (AMEND-B20, B20-RUN) | — | 2 rows needs-reverify (DV-A9A-a/j, DV-B6b-08); Tasks: "{n} changes waiting" top line without the garden name, four real group headings with counts, "Nothing due" only when loaded and empty, loading skeleton and error with Retry above kept rows (AMEND-B20 adds `TasksViewModel.kt`); More: five regions, Sync and Settings rows with state, badge, chevron and the "Open" click label, read-only headed sections, "MVP build" gone; reviewer two findings fixed; census 0/0/18, coverage 152/152; Q-B6b-91/92 (a) |
| `B6b-8 ADM1-B21` | Sync; Resolve conflict; Settings | done 2026-11-23 — AndroidApp `e80a1ac` (AMEND-B21, B21-RUN) | — | 3 rows needs-reverify (DV-A9A-a/j, DV-B6b-08, DV-B6b-12); Sync one scroll (summary, Conflicts, Not saved, Waiting, Photos), waiting changes read-only, Discard re-checks rejection, no raw server data, per-section states; Resolve conflict: two equal outline buttons, resolves once with "Resolving…", loading and resolved-elsewhere states; Settings: five headed sections, labelled server URL with Save & restart's disabled reason; AMEND-B21 (nav graph, `ConflictListViewModel.kt` removed, `:core:auth` build line, SCOPE §2 line); reviewer five findings fixed or recorded; contract assertion 3 of Resolve conflict not met (the raw pending change kept until AN-V1-SYNC-02, Q-B6b-93); census 0/0/18, coverage 152/152; Q-B6b-93..95 (a) |
| `B6b-8 ADM1-B22` | Plants' place and status line (WRITE-01 left blocked) | done 2026-11-23 — AndroidApp `01b4836` (B22-RUN) | — | AN-DM1-PLANTS-02 needs-reverify (DV-A9A-a/j, DV-B6b-08): "{place} · {plant status}" with the eight Configuration words, the raw value never shown; AN-DM1-WRITE-01 still blocked on AN-V1-CARE-03 (Q-B6b-80 (a)) — the reviewer found a connectivity source exists (`SyncScheduler.observeNetworkAvailable` in `core/sync`, read by three view models), so its plan amendment may reuse it; no row left todo in Phase B (44 needs-reverify, 1 blocked); finding: Plant detail still shows the raw status (`PlantDetailScreen.kt:201`) |
| `B6b-8 ADM1 plan touch 2026-11-23` | plan: WRITE-01 re-decided; rows for Q-B6b-86/89/90 and the detail status | done 2026-11-23 — AndroidApp `280f53a` (AMEND-PT1, NOTES-PT1) | — | AN-DM1-WRITE-01 left blocked: the AUTH-03 reader exists (`SyncScheduler.observeNetworkAvailable`, read by AppRootViewModel; the one-shot by two others), but detailing on it would set CARE-03's source from this package, the shape of G-b-4 item 10's vetoed option (b) — missing piece AN-V1-CARE-03 done or the operator's Q-B6b-96; ADM1-B25 (after B22, before B23) with AN-DM1-COMP-12 (C-10 tabs in `:core:design` with the focus ring — Q-B6b-86's "C-14" read as C-10, for veto), -DETAIL-02 ("Status: {word}"), -COMP-13 (`PlantButton` accessible name), -CAMERA-03 ("Allow access" after a first refusal), todo and runnable; nine answers as dated notes; auditor fail (six wording/leg defects) fixed; guards green; Q-B6b-96 open (the operator's), Q-B6b-97 (a); DV-B6b-36; finding: About's raw upload state for AN-V1-MEDIA-01 |
| `B6b-8 ADM1-B25` | tabs in `:core:design`; the detail status; the button's own name; the camera ask-again | done 2026-11-23 — AndroidApp `5a0639e` (B25-RUN) | — | 4 rows needs-reverify (DV-A9A-a/f/j, DV-B6b-08, DV-B6b-35, DV-B6b-36); `PlantTabRow.kt` (C-10) with the focus ring, the private copy removed; About's "Status: {word}", no line for an unknown value; `PlantButton(accessibleName)` used by Use photo and Select; "Allow access" after a first refusal, "Open settings" after a permanent denial (Android also reports never-ask before the first request — a reading for veto, DV-B6b-35 observes it); reviewer one nit fixed; census 0/0/18, coverage 152/152; Q-B6b-98 (a) |
| `B6b-8 ADM1 plan touch 2026-11-30` | AN-DM1-WRITE-01 re-planned on SyncScheduler.observeNetworkAvailable (Q-B6b-96 (a)) | done 2026-11-30 — AndroidApp `6850d36` (AMEND-PT2) | — | WRITE-01 blocked→todo, moved ADM1-B22→new ADM1-B26 (after B25, before B23); six server acts disabled offline with "Needs a connection" (visible and as state description) across the view models and screens of feature/sync and feature/addplant; validation cell kept, Phase B grep checks in done-when, visual leg ADM1-B23 GATE-02; self-review inline (one row); no Gradle task, emulator or test; proposed Q-B6b-99 (placement), Q-B6b-100 (photo Retries stay with AN-V1-MEDIA-01), both (a), listed for veto; routed: AN-V1-CARE-03's V1 note (the second half of Q-B6b-96 (a)) to the V1 package; Q-B6b-98 (a)'s row owed to the next ADM1 plan touch |
