# PlantLibrary — Phase C runbook: close the master rework, then validate and build V1 (stages `S0`…`S6`)

*Written 2026-12-03 (Opus 5.5 · high, an operator-requested session) from measured sources: the master runbook
(`PROMPTS_master-rework-runbook_2026-10-13.md` §1, §3b, §L, §H), the GUI runbook (`PROMPTS_gui-rework-runbook_2026-10-13.md`
§L), the question register, the deferred-validation register, every live package's `BATCH_PLAN.md`/`TASK_CHECKLIST.md`,
and the static package census at superproject `b817447`. It is the operator's entry point for the next weeks: what
stands, what runs next in which order, and what waits on you. It decides nothing: every choice is a `Q-…` row in the
register; it carries no proof: every batch's proof is its rows' `validation` cells under `run-batch`.*

## 0. What this is, and what it is not

| | |
|---|---|
| Scope | (1) The four acts owed before the master rework closes (`R-5`), scheduled as `S1-1`…`S1-4`; (2) Phase C: the re-verification of the GUI rework's ~220 `needs-reverify` rows, the deferred validations, and the V1 batch waves A–F of the master runbook §H.1/§H.2, plus the garden planner packages, in one schedule for the machine's single test slot; (3) everything that waits on the operator |
| Not here | Batch-package content and row status (the packages are truth: each `TASK_CHECKLIST.md` `status` cell); the per-batch dependency table (master runbook §H.1–§H.5 and Workspace `implementation/System_V1_Implementation/SUITE_HANDOFFS.md`, kept by the SY1 checkpoint rows); decision texts (`STATE.md`, `hygiene/HYGIENE_DECISIONS.md`); test commands (the suite guides and the packages' `validation` cells) |
| Relation to the master runbook | The master runbook stays the record of the rework program until `S1-4` closes it at `R-5`; its §L `R-5` row points here. From `R-5` on, this file is the open program's runbook (`S1-4` updates the superproject `CLAUDE.md` line that names it) |
| Ledger of record | §L here for the non-batch steps (`O-…`, `S1-…`, `S2-1…`); the packages' checklists for every batch |
| Questions | `REGISTER_operator-questions_2026-10-13.md` stays the register of record; this program's rows are `Q-C2-<nn>`; §Q here mirrors the rows that wait on the operator |
| Home | superproject `master`, `C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md`; every suite session reads it by this absolute path |

## 1. Where things stand — measured at `b817447` on 2026-12-03

| Fact | Measured |
|---|---|
| Superproject | re-measured at `S1-4` (2026-12-03): `master` at `ccab9e6` before the `S1-4` commit (`R-5`), tree clean, 3 commits ahead of `origin/master` (`S1-1`…`S1-3`), the `S1-4` commit the fourth, until the orchestrator's push; the master runbook §1 holds the final measurement at the close |
| Submodules | all six on `main`, clean, HEAD = gitlink = `origin/main`: Workspace `07f0075`, Server `5e23b9a`, SharedContracts `936abf3`, PyApp `18cd5d1`, AndroidApp `3c01f03`, Dashboard `e53143e` |
| Master rework | every step `done` except `R-5` (close); Phase A/B lanes B1–B5, B7–B9, C1 finished 2026-10-13/14; owed before `R-5`: §3 `S1-1`…`S1-3` and `O-2` |
| GUI lane (all three clients) | Phase B implemented and **held**: Dashboard WDM1 (45 rows `needs-reverify`, 5 done, 4 blocked: `WDM1-B18`/`-B20` skeletons wait Server rows), PyApp PYDM1 through `PYDM1-B44` (123 `needs-reverify`, 4 done, 16 deferred), AndroidApp ADM1 through `ADM1-B27` (51 `needs-reverify`, 2 done, 17 deferred). Nothing of it has been built, launched or tested (Phase B: linters, formatters, type checks and Kit static checks only) |
| Phase C already run (early, `Q-C1-31` (a)) | `SV1-B08` done (incl. the Server harness port, `SV-V1-HARNESS-01/-02`); `PY1-B09` rows DV-01/-02 done, DV-03 blocked; `AN1-B15` DV-01 done, DV-02/-03 gated |
| Live packages (census) | `batch-packages: pass — 0 errors in 14 counted packages (185 batches, 562 rows parsed clean)`; parser Conductor `d572f0d` |
| V1 packages, open | Server 7 batches (`SV1-B00` 3 rows open, then B01–B04, B06, B07); SharedContracts 4 (`SC1-B00`, `-B02`, `-B03`, `-B04`); Workspace 7 (`SY1-B01`…`B05`, `-B07`, `-B08`); PyApp 8 (`PY1-B00`, `-B01`, `-B02`, `-B05`, `-B08`, `-B09`, `-B10`, `-B11`); AndroidApp 13; Dashboard 9 (wave E's `WD1-B04`, `-B06` superseded, not run) |
| Garden planner (approved at G-gp-1, 2026-10-14) | packages planned, nothing run: SharedContracts `SCGP1-B01/B02`, Server `SVGP1-B01…B04`, Dashboard `WGP1-B01…B05`, PyApp `PYGP1-B01…B06`, Workspace `SY1-B08`; first batch requires `R-5` and `SC1-B02` |
| Deferred validations | 205 register rows: 43 planned into package rows, 3 done, 140 `deferred` (mostly the GUI lane's `DV-B6a/b/c-*`, pointing at the DM rows themselves), 14 `proposed` (planner), the rest gated/blocked |
| Questions | 0 open; **19 answered by the orchestrator and listed for your veto** (§Q.1); 3 new rows proposed here (§Q.2) |
| Design | Configuration 1.8.0 (SharedContracts `design/`); three clients pin Kit 1.13.0 (`v1.13.0`, `6b822b3`); ~45 answered rows route items to "the next Configuration step" (`S1-2`) |
| Machine | Docker Desktop not running; no Android AVD exists; the only APK (`app/build/outputs/apk/debug/app-debug.apk`) dates from 2026-07-15; Dashboard `node_modules` present, Node 24; PyApp `.venv` present; C: 130 GB free of 299 GB (43 %) |

## 2. Rules

1. **Binding rules live elsewhere.** The superproject `CLAUDE.md` session rules (models, one test slot, headless, commits, bytes, decision ids, subagents, read-only sources) and each suite guide bind every step. A prompt never overrides a skill: `plan-batch`, `run-batch` and `real-stack-testing` say how and what counts as proof.
2. **Before `R-5` nothing builds, launches or tests** (master rework kickoff rule 1, `Q-C1-61` (b)): stage `S1` is documents and packages only. From `R-5` the packages' `validation` cells govern, one closeout at a time on the machine.
3. **Flip protocol (minimal operator steps, `Q-G-03` standing word).** Each step session ends in this order: its suite commit as `run-batch`/`plan-batch` proposes it, on `main`; then, only if `git -C C:\Programmierung\SW_Development status --porcelain` prints nothing, one superproject commit carrying the gitlink bump, the §L flip of this file (non-batch steps only; a batch flips nothing here) and any register rows it proposes, after the superproject hygiene checker reads zero violations. If the superproject is dirty, it stops and reports the commit it would have written. Commit lines: `phase-c: <step or batch key> - <what> (<Suite> <sha>)`.
4. **Pushes** happen at each stage boundary (the last step of `S1`, then at least weekly): every moved suite's `main` first, the superproject last after `git -C <suite> branch -r --contains <sha>` shows each gitlink on its remote; plain `git push`, never forced.
5. **Questions never block.** A session that meets an unsettled choice proposes a `Q-C2-<nn>` row with (a) its recommendation, takes (a), records it in its report as "answered by the orchestrator under the operator's standing instruction (Q-G-03), listed for veto", and continues. The operator session (§O) confirms or vetoes.
6. **Routes.** Every step here is `session (paste)`: start a fresh Claude Code session in the step's working folder, set the model and effort from the step's line, paste the fenced block unchanged. The *Note* beside a block is for you and is never pasted.
7. **Models.** Opus 5.5 · high for every step; Opus 5.5 · xhigh for the design step `S1-2`. A batch's `**Model:**` pair and a row's `model` cell are `run-batch`'s recommendation for its rows, not the session model.

## 3. The plan

### 3.0 The next weeks at a glance

Targets, not commitments: one test slot on the machine and the usage cap pace everything; a stage may start while the previous one is still draining.

| Week | Dates | Focus | Steps (in the test slot unless marked) | You |
|---|---|---|---|---|
| 1 | Dec 3–6 | Close the master rework — no test | `S1-1` ‖ `S1-2` (different repositories, both no-slot), then `S1-3`, then `S1-4` (`R-5`, pushes) | `O-1` (≈ 15 min), `O-2` (≈ 5 min) |
| 2 | Dec 7–13 | Phase C opens: re-verification plans, first builds, contract path | `S2-1a/b/c` (plans, no slot, in parallel); then in the slot: `SV1-B00`, AndroidApp's first re-verify batch (first compile since anchoring), Dashboard's, PyApp's | veto anything `S2-1` lists |
| 3 | Dec 14–20 | Re-verify and contract wave 1 | re-verify batches round-robin; `SC1-B00` → `SY1-B01`; re-select `WD1-B09`, `AN1-B15`, `PY1-B09` | — |
| 4–5 | Dec 21 – Jan 3 | Holidays: attended work when you are at the screen; otherwise unattended re-verify | attended: `SC1-B04`, `WD1-B10`, `PY1-B10`, `AN1-B16` | `O-3` (at the screen) |
| 6–7 | Jan 4–17 | Visual gates; wave B foundations | attended: `PYDM1-B29`, `ADM1-B23`, the Dashboard's gate batch, `WD1-B00`, `PY1-B00`; unattended: `SV1-B07`, `SC1-B03`, `WD1-B08`, `AN1-B13`, `PY1-B08`, `PY1-B11`, then `PY1-B01` | `O-3` |
| 8+ | from Jan 18 | Wave C (Server V1 endpoints, contract wave 2), then waves D, the garden planner, F | `S4`, `S5`, `S6` below | `Q-C2-03` review; `O-4` when asked |

### 3.1 Stage `S0` — you (operator)

| Id | Act | When | Why it matters |
|---|---|---|---|
| `O-1` | Run the operator session (§O): confirm or veto the 19 listed answers (§Q.1) and answer `Q-C2-01`…`03` (§Q.2) | this week, before `S2-1` | `Q-C2-01` shapes how ~220 rows get re-verified; `Q-C2-02` decides whether `S1-1`'s new batches run before or after `R-5` |
| `O-2` | GitHub, in each of `PlantLibrary_Dashboard`, `PlantLibrary_PyApp`, `PlantLibrary_AndroidApp`: Settings → Secrets and variables → Actions → Variables: `DESIGN_KIT_REF` = `v1.13.0` (the pinned Kit tag in `design/conformance/CONSUMED_DESIGN.md`); Actions → `design-conformance` → enable it if it is disabled | before `S1-4` (`R-5`) | your 2026-11-29 answer: the workflow is on at `R-5` at the latest (`Q-B6a-44`); `DESIGN_KIT_TOKEN` is already set. No session can do it (no `gh` on this machine). The tag must follow every Kit upgrade until the Kit finding RC-B6-17 (read the tag from `CONSUMED_DESIGN.md`) lands |
| `O-3` | Be at the screen for the attended batches: `SC1-B04` (Gallery baselines), `WD1-B10`, `PY1-B10`, `AN1-B16`, the three visual-gate batches, `WD1-B00`, `PY1-B00`, later `PYGP1-B06`, `AN1-B10`, `SY1-B04` | as scheduled in §3.0 | they need your eyes on real screens; each takes one session |
| `O-4` | Release-path sign-off: the named sign-offs on `SV-V1-SEC-01`'s accepted or deferred `/security-review` findings (`Q-C1-24` (a)) | when that triage file exists (wave F) | gates `SY1-B07` → release. (`AN-V1-SEC-01` needs no sign-off: `Q-C1-23` (a) implements Keystore storage) |
| `O-5` | Backlog decisions with no deadline (`REGISTER_unplanned-backlog_2026-10-13.md`): `UB-04` enrichment in the creation flow (decide on `PROPOSAL_enrichment-v2`), `UB-05` the business/GTM proposal, `UB-07` name the build files excluded from git, `UB-08` the value audit, `UB-09` whether the two security rows suffice, `UB-10` the one interactive backup-script run | any time | nothing waits on them; each becomes work only through `plan-batch` |
| `O-6` | The next Conductor bind (`Q-C2-03`) | at the start of `S4` | decides whether Phase C's many batches keep running as pasted sessions |
| `O-7` | Your Kit session: RC-C2-01 and RC-K4-05 in one Kit release (`Q-C2-08` (a)); then tell the orchestrator the tag | before `S2-2` step 2 | without it the design-conformance workflow stays red on every push in the three clients (the CI scans planning markdown; the parity step reads the frozen `.codex` copies) |

### 3.2 Stage `S1` — close the master rework (week 1; no build, launch or test)

**`S1-1` — PYDM1 plan touch 7** · Opus 5.5 · high · cwd `C:\Programmierung\SW_Development\PlantLibrary_PyApp` (`main`) · writes the PyApp `implementation/Design_Migration_V1` package · precondition — · beside `S1-2`

```text
PlantLibrary_PyApp — PYDM1 plan touch 7 (Phase C runbook S1-1, C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md)
/plan-batch implementation/Design_Migration_V1 plan touch 7: place the answered register rows Q-B6c-164 … Q-B6c-173 of C:\Programmierung\SW_Development\rework\REGISTER_operator-questions_2026-10-13.md as each (a) reads — new rows, or dated cell amendments where the (a) says so (Q-B6c-169); for Q-B6c-166 and Q-B6c-171 only the client half (their Configuration half is step S1-2 in SharedContracts); and the layout-literal row Q-B6c-167 makes due. New batches go after PYDM1-B44 and before PYDM1-B29 in plan order; their rows wait on nothing from S1-2 except where a row adopts a Configuration change, which waits on the re-pin row S2-1 plans. Never widen, narrow or delete a validation cell. No build, app launch or test (the master rework is still in Phase B). End as the runbook's §2 rule 3 says; report the new batch keys and any proposed Q-B6c rows.
```

*Note:* `Q-C2-02` decides whether the batches this plans are implemented before `R-5` (Phase B style) or after it with their validation; the plan itself is the same either way.

**`S1-2` — the lane-B5 Configuration step** · Opus 5.5 · xhigh · cwd `C:\Programmierung\SW_Development\PlantLibrary_SharedContracts` (`main`) · writes SharedContracts `design/` · precondition — · beside `S1-1`

```text
PlantLibrary_SharedContracts — the Configuration step owed before R-5 (Phase C runbook S1-2, C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md)
Scope: the canonical Design Configuration under design/, at 1.8.0 (B5-11, 936abf3). Collect every answered row of C:\Programmierung\SW_Development\rework\REGISTER_operator-questions_2026-10-13.md whose (a) routes an item to "the next Configuration step", "a Configuration note", "lane B5" or stacks/*/mapping.md, and keep those no Configuration change since 1.8.0 carries (read design/DESIGN_VERSION.md and design/decisions/ to tell). The minimum set (the master runbook's R-5 row): Q-B6a-117, Q-B6a-125, Q-B6a-128 with the WDM1-B24 finding (Pattern_screen_anatomy.md § Accessibility calls every toast polite, against Pattern_write_surface.md and PageContract_Create_garden.md), Q-B6c-166, Q-B6c-171, and Q-B6b-97's copy key; then the rest of the collected list (copy keys, contract amendments, stack-mapping notes such as Q-B6c-161).
Constraints: follow design/CONFIGURATION.md and the Kit skills it names; one version step for the whole set as the Configuration's versioning rule says; never edit a client repository (each client's re-pin is a row S2-1 plans); never patch the Kit (a Kit defect is a finding); no build, app launch or test.
Done when: the version, its changelog/decision entry and every collected item are written or recorded as left with its reason; the Configuration passes the Kit's own static checks that CONFIGURATION.md names. Report the new version, the carried list (register id → file) and the left list. End as the runbook's §2 rule 3 says.
```

*Note:* the ≈ 45 routed rows include October ones that `B5-9`…`B5-11` may already have carried; the session tells them apart, so the list in the block is a floor, not a ceiling.

**`S1-3` — the owed small texts** · Opus 5.5 · high · cwd `C:\Programmierung\SW_Development` (`master`) · writes the Dashboard V1 proposal and the suite guides · precondition `S1-1` and `S1-2` done (they write PyApp and SharedContracts)

```text
PlantLibrary superproject — the owed small texts before R-5 (Phase C runbook S1-3, C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md)
1. Dashboard: write the dated "Amended" paragraph that Q-B6a-20 (a) owes and Q-B6a-118 (a) schedules into PlantLibrary_Dashboard\implementation\System_V1_Implementation\proposal\PROPOSAL_dashboard-v1_2026-07-10.md (integrating D-V1-13/-14 as Workspace f41d929 did); one commit in the Dashboard.
2. Suite guides: the "Live package" line of each suite CLAUDE.md names only System_V1_Implementation; add implementation/Design_Migration_V1 (Dashboard, PyApp, AndroidApp) and implementation/Garden_Planner_V1 (Dashboard, PyApp, Server, SharedContracts), one line each, nothing else; one commit per suite. AGENTS.md is frozen outside its installer blocks: do not touch it.
Constraints: one writer per repository (check each suite is clean and on main first); the hygiene checker of each touched repository at zero violations and the harness check scripts/harness/README.md names for a CLAUDE.md edit, before each commit; no build, launch or test. Then one superproject commit bumping the moved gitlinks with this runbook's §L flip.
Commit lines: "phase-c: S1-3 - Dashboard V1 proposal amended (Q-B6a-118)" in the Dashboard; "phase-c: S1-3 - live package line" in each suite; "phase-c: S1-3 - owed small texts (<Suite> <sha>, …)" in the superproject.
```

**`S1-4` — `R-5`: close the master rework** · Opus 5.5 · high · cwd `C:\Programmierung\SW_Development` (`master`) · writes the master runbook (§0, §1, §L), `rework/INDEX.md`, `handovers/`, the superproject `CLAUDE.md` · precondition `S1-1`, `S1-2`, `S1-3` done and `O-2` done (or its absence recorded as owed)

```text
PlantLibrary superproject — R-5, close the master rework (Phase C runbook S1-4, C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md)
Do the master runbook's R-5 block (rework\PROMPTS_master-rework-runbook_2026-10-13.md §3.9 "R-5 — close" and §2 rule 9): §0 gains "Closed <date>", §1 is rewritten final (measured at the closing sha), §L's R-5 row flips done with this commit, the rework/INDEX.md lines of the master and GUI runbooks are marked history, and handovers\HANDOVER_master-rework-close_<date>.md is written in the kit's continuation shape with its handovers\INDEX.md line; its continuation section names this Phase C runbook §3.3 as what runs next. Confirm from the register and the GitHub word of O-2 (ask the operator in text if present; otherwise record it as owed) that the design-conformance workflow is on with DESIGN_KIT_REF v1.13.0.
Then the superproject CLAUDE.md: the Workflow bullet "Programs" names the open program — change it to rework/PROMPTS_phase-c-runbook_2026-12-03.md; keep the register path in the Authority section. Flip this runbook's §L rows S1-4 (and §1's first row). Hygiene checker at zero violations and the harness check README.md names for a CLAUDE.md edit; one superproject commit "phase-c: S1-4 - R-5, master rework closed"; then push every moved suite's main and the superproject (runbook §2 rule 4).
```

### 3.3 Stage `S2` — Phase C opens: plan the re-verification, then build and re-verify (weeks 2–7)

**`S2-1a` / `S2-1b` / `S2-1c` — the re-verification plans** · Opus 5.5 · high · cwd `PlantLibrary_Dashboard` / `PlantLibrary_AndroidApp` / `PlantLibrary_PyApp` (`main`) · writes each client's `implementation/Design_Migration_V1` package · precondition `S1-4`; waits `Q-C2-01` (runs on (a) unless vetoed) · the three run in parallel (different repositories, no test slot)

```text
PlantLibrary_<Dashboard|AndroidApp|PyApp> — Phase C re-verification plan (Phase C runbook S2-1<a|b|c>, C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md)
/plan-batch implementation/Design_Migration_V1 Phase C re-verification as Q-C2-01 is answered in C:\Programmierung\SW_Development\rework\REGISTER_operator-questions_2026-10-13.md: (1) first, a re-pin batch to the Configuration version S1-2 produced (SharedContracts design/DESIGN_VERSION.md), with the rows that adopt its items for this client; (2) the Phase C re-verification batches that take over this package's needs-reverify rows in plan order, grouped by area, the rows keeping their ids, cells and validation unchanged; (3) this client's deferred-validation register rows (C:\Programmierung\SW_Development\rework\REGISTER_deferred-validations_2026-10-13.md, State "deferred", Repository this client) placed on the rows or batches that own them, or recorded as left with the reason; (4) the visual-gate and final-acceptance batch kept last (PyApp PYDM1-B29, AndroidApp ADM1-B23; the Dashboard has none yet — plan one if the gap map's gates need it). Check whether the V1 package's deferred-validation rows still gated or blocked on design-migration work (AN-V1-DV-02/-03, PY-V1-DV-03, WD-V1-DV-*) now meet their condition, and say so in the report; their flip belongs to the V1 package's next run-batch, not to this plan. Never widen, narrow or delete a validation cell. End as the runbook's §2 rule 3 says; report the new batch keys in run order.
```

**`S2-2` — the Phase C batch runs, in the test slot.** One fresh session per batch, from the suite folder, with the block below; order from §3.0, refined by `S2-1`'s reports:

1. `SV1-B00` (Server; the contract critical path starts; the harness port it waited on landed in `SV1-B08`).
2. The re-pin and first re-verify batch per client — AndroidApp first (never compiled since anchoring), then Dashboard, then PyApp; then the PyApp batches `S1-1` planned (if `Q-C2-02` (a)).
3. `SC1-B00` → `SY1-B01` (wave A, strictly in order, after `SV-OPENAPI-01` is `done`; `SV1-B00` may hand off early — master runbook §H.2 item 3).
4. The remaining re-verify batches, round-robin across the three clients; the unattended V1 deferred-validation batches re-selected by key: `WD1-B09`, `AN1-B15`, `PY1-B09`.
5. Attended (you at the screen, `O-3`): `SC1-B04`, `WD1-B10`, `PY1-B10`, `AN1-B16`; then the visual-gate batches.

```text
PlantLibrary_<Suite> — Phase C batch <KEY> (Phase C runbook S2-2, C:\Programmierung\SW_Development\rework\PROMPTS_phase-c-runbook_2026-12-03.md)
/run-batch implementation/<package> <KEY>
```

*Note (every run-batch launch):* before launch `git -C C:\Programmierung\SW_Development\PlantLibrary_<Suite> status --porcelain` prints nothing and `branch --show-current` prints `main`; nothing else holds the test slot. `<package>` is `System_V1_Implementation`, `Design_Migration_V1` or `Garden_Planner_V1`; always pass it (the Workspace holds several packages). Docker Desktop must be running for stack-backed batches (`verify-stack`); the emulator is `android-validation`'s; the desktop GUI is driven only under `gui-validation`. After the suite commit, the session writes the superproject gitlink commit (§2 rule 3); no §L flip for a batch.

### 3.4 Stage `S3` — wave B foundations (beside `S2`, in the same slot)

`SV1-B07`, `SC1-B03`, `WD1-B08`, `AN1-B13` (creates the Android test sources; GC-2006), `PY1-B08`, `PY1-B11` (added 2026-10-14), then `PY1-B01` after `PY1-B00`; attended `WD1-B00`, `PY1-B00`. Same block as `S2-2`. Dependencies: master runbook §H.1 wave B.

### 3.5 Stage `S4` — wave C, then wave D (from week 8)

Strictly in order: `SV1-B01` → `SV1-B02` → `SV1-B04` → `SV1-B11` → `SV1-B03` → `SC1-B02` → `SY1-B02`; `SV1-B12` (GBIF adapter) after `SV1-B03` and before `SV1-B06` (Server plan touch `5c99110`, 2026-12-03); `SV1-B13` (GBIF Plantae and ACCEPTED, from-candidate stamp, `failed_jobs`; Server plan touch `6d50f30`, `Q-C2-154`, `-159`, `-169`, `-170`) after `SV1-B12` and before `SV1-B06`; `SV1-B14` (`SV-V1-AUTH-02`, the Keycloak end-session route, `Q-C2-202`) before `SV1-B06` (master runbook §H.2 item 4; never `SV1-B02` and `-B04` in parallel). After `SC1-B02`: a plan touch per client details the skeletons that waited on it — `WDM1-B18` (needs `SV-V1-JOBS-01`, `SV-V1-REVIEW-01`), `WDM1-B20` (needs `WD-V1-QUERY-02`) — and wave D runs: Dashboard `WD1-B01` → `WD1-B02`; PyApp `PY1-B02` → `PY1-B03`; AndroidApp `AN1-B01` → `AN1-B07` (`AN1-B01`, `-B02`, `-B04`…`-B06` may start beside wave C). `O-6`/`Q-C2-03` is reviewed at this stage's start. **Reviewed 2026-12-03 by the operator: `S4` runs out of band, beside `S3` as the resources allow.**

### 3.6 Stage `S5` — the garden planner (after `SC1-B02`)

`SCGP1-B01` → `SVGP1-B01` → `SVGP1-B02` → `SVGP1-B03` → `SVGP1-B04` → `SCGP1-B02`; then the clients in parallel lanes of the slot: Dashboard `WGP1-B01` … `B05` (its `B02` also needs `WD-V1-TEST-02` and `SV-GP1-PERF-01`), PyApp `PYGP1-B01` … `B06` (`B06` attended); then Workspace `SY1-B08` (the cross-client walkthrough). Each batch's **Requires** line is authoritative; the planner's `proposed` deferred-validation rows are planned when their batch is next touched.

### 3.7 Stage `S6` — harden and release

`SV1-B06` (`SV-V1-SEC-01` last; your `O-4` sign-offs follow its triage), `WD1-B05`, `PY1-B05`, `AN1-B22` (Keystore storage, `Q-C1-23` (a), with `AN-V1-REL-01`/`-REL-02`, split off `AN1-B09` by `PLAN-AN-15` under `Q-C2-759` (a); the Gradle 9 and cleartext backlog items `UB-01`, `UB-03` nearest here), `AN1-B09` (`AN-V1-QA-01`, after `AN1-B03`, `B05`–`B07`) → `AN1-B10` jointly with `SY1-B04` (attended) → `SY1-B07` → `SY1-B05` (release readiness). Master runbook §H.2 item 8.

## Q. Operator questions — what waits on you

The register of record is `REGISTER_operator-questions_2026-10-13.md`; this mirror lists only what is not yet confirmed. Run §O to answer.

### Q.1 Answered (a) by the orchestrator, listed for your veto (19 rows, 2026-11-30)

**Confirmed by the operator 2026-12-03 13:19 UTC, session 3ac83bdc: "Q.1: All approved." — no veto; every row stays at (a).**

Each is already built or planned as shown; a veto takes the row's option (b) and a session re-plans it.

| ID | What (a) does |
|---|---|
| `Q-B6a-117` | Web Calendar: the arrow and page keys move the selected day (page contract Assertion 3), narrowing rule C-25 (focus and selection apart); a deviation with a Configuration note (`S1-2`) |
| `Q-B6a-118` | The owed "Amended" paragraph in the Dashboard V1 proposal is written by a small step (`S1-3`) |
| `Q-B6a-119` | Locations tree built to C-24 now, one level shown, nesting proven at the component, no move or drag until the Server exposes the parent field (`WD-V1-QUERY-02`) |
| `Q-B6a-120` | A later row deletes the orphaned `src/pages/PageStub.tsx` and its README line |
| `Q-B6a-121` | The create-garden form is stretched across its panel (later row or the `DV-B6a-11` fix-up), no literal |
| `Q-B6a-122` | Error toasts get an assertive screen-reader announcement on every page (later row in `Toast.tsx`) |
| `Q-B6a-123` | Previous/Today/Next month moves the selection to the same day of the shown month, clamped |
| `Q-B6a-124` | The V1 row `WD-V1-DV-04` updates the stale e2e selector before the next evidence run |
| `Q-B6a-125` | Configuration note: the Locations top-level counts sum placed plants only; the fact line counts every plant (`S1-2`) |
| `Q-B6a-126` | `src/README.md`'s `pages/` row is rewritten as "One folder per route.", not deleted |
| `Q-B6a-127` | A retried Undo moves focus like a first Undo, inside `WD-DM1-WRITE-10` (built) |
| `Q-B6a-128` | The shell's "one assertive region" means one for region errors; the toast stack's assertive region may sit beside it; Configuration note (`S1-2`) |
| `Q-B6a-129` | One in-flight guard per Complete hook instance, as built |
| `Q-B6b-99` | Android `AN-DM1-WRITE-01` lives in the new batch `ADM1-B26` (after `B25`, before `B23`) |
| `Q-B6b-100` | The photo Retry buttons stay with `AN-V1-MEDIA-01` |
| `Q-B6b-101` | An amendment row adds the Offline state to the Sync and More pages from the same connection source and corrects two KDocs |
| `Q-B6b-102` | Offline with nothing waiting: the online line stays, only the badge says Offline |
| `Q-B6b-103` | More's Sync row: "Offline — {n} changes waiting on this phone" replaces "Synced {relative}" |
| `Q-B6b-104` | The Sync page offline keeps the last-sync line beside the badge, as built |

### Q.1b Answered (a) by the orchestrator in Phase C, listed for your veto

**Confirmed by the operator 2026-12-03 ~21:00 UTC+1 (orchestrator chat): "no veto" — the first 56 rows below stand.**

**Confirmed by the operator 2026-12-04 15:34–15:43 UTC, operator guide session 8d2df0cc: every row below through `Q-C2-449`, and `Q-B9-36`…`Q-B9-40` (listed at the end of the table), stands — no veto (206 rows; the register carries each answer). Rows added after `Q-B9-40` are listed for veto anew.**

**Confirmed by the operator 2026-12-22 16:28–16:30 UTC, continuation runbook `A-2`, operator session 176d7c58: "all 72 confirmed, no veto" and "Q-C2-733 confirmed as recommended, all six suite sets confirmed, no veto" — every row below that was listed for veto, through `Q-C2-814`, stands (164 rows; the register carries each answer). Nothing is left for veto.**

Each row is in the register at its id with its full options; a veto takes the row's option (b) and a session re-plans it.

| ID | What (a) does | Raised by |
|---|---|---|
| `Q-B6c-174` | `PYDM1-B47` maps a layout literal to the nearest `size.shell.layout_*` step (tie: the larger; > 20 % off stays allow-listed) | `S1-1` |
| `Q-B6c-175` | A later row removes the unused `DataSource` import in `confidence_service.py` | `S1-1` |
| `Q-B6c-176` | The next PYDM1 plan touch maps or re-reasons the 78 other Q-B6c-61 allow-list records before 2027-04-30 | `S1-1` |
| `Q-C2-05` | A later Configuration step adds a notice-level icon for every C-12 level (First sync's warning mark) | `S1-2` |
| `Q-C2-06` | The next Configuration step brings the Gallery's `.switcher` and `.panel--modal` to C-11's edge | `S1-2` |
| `Q-C2-07` | Children run on the VS Code-bundled `claude.exe` (2.1.335); the npm CLI (2.1.201) cannot run Opus 5.5 | orchestrator |
| `Q-C2-08` | The red design-conformance CI is fixed in the Kit (RC-C2-01 CI scope, RC-K4-05 frozen-runtime parity; your session `O-7`), consumed by a re-pin row per client that `S2-1` plans; AndroidApp also re-syncs its `impeccable` mirrors and gains `audit_exclude.txt` | analysis 5aecfa74 |
| `Q-C2-09` | No Server default-tag catalogue in V1: PyApp uploads its seeded tags like user tags and adopts a pulled tag with the same label | `SV1-B00` |
| `Q-C2-10` | **A widened validation cell:** `SV-SYNC-REFDATA-01` also runs `alembic upgrade head` on the live stack; three rows' file(s) cells name the migration and export (package amendment, Server `STATE.md`) | `SV1-B00` |
| `Q-C2-11` | A re-verification batch runs only each row's open legs (build/lint as closeout, register legs with their skill, V1 attended legs read from V1 evidence) | `S2-1b` |
| `Q-C2-12` | AndroidApp's new chevron and plants icons live in `:app`; Sync's conflict rows take the chevron | `S2-1b` |
| `Q-C2-20` | Contract wave 1 is version 1.3.0 (1.2.0 was the design-token release) | `SC1-B00` |
| `Q-C2-13` | Dashboard re-verification runs current-tree legs at HEAD and cites past-act legs from Phase B evidence | `S2-1a` |
| `Q-C2-14` | A Dashboard V1 plan touch places the live deferred captures into `WD1-B10` before the DM gate batch | `S2-1a` |
| `Q-C2-15` | The Dashboard's Kit re-pin waits for a Kit tag without the `C-31` Gallery gap — **closed by the operator:** Kit `v1.13.1` backport (`O-7b`) | `S2-1a` |
| `Q-C2-16` | PyApp runs plan touch 7's `B45`…`B47` before the 1.9.0 re-pin and the re-verify batches | `S2-1c` |
| `Q-C2-17` | **Yours:** place a copy of a populated personal library at `PlantLibrary_PyApp/.tmp/pydm1/rtl-09/library.db` for `PY-DM-RTL-09`; that row stays open until then — **confirmed by the operator:** "I'll place the copy" | `S2-1c` |
| `Q-C2-25` | AndroidApp's toolchain (Kotlin 1.9.24, Hilt 2.51.1) is bumped by a plan amendment in `ADM1-B30` to read the Kotlin 2.2 generated client | `ADM1-B28` |
| `Q-C2-30` | **Stack image:** `minio/minio` is gone; the Server compose files (dev and prod) take the maintained fork `pgsty/silo`, pinned by digest (image line only), in a new batch `SV1-B09` ahead of `SV1-B07` | analysis 3c5e6281 |
| `Q-C2-31` | Server: `keep_mine` on a conflicting delete replays the soft delete (nullable `sync_conflict.action`, migration `0006`); `SV-SYNC-CONFLICT-02` in `SV1-B10` | `PLAN-SV1-B09` |
| `Q-C2-32` | The harness history-merge refusal is a Conductor finding (`RC-C2-02`), fixed upstream; 5a(i) creates `.tmp/chunks` first meanwhile | `PLAN-SV1-B09` |
| `Q-C2-37` | `PY-DM-GRID-05`/`-06` stay `needs-reverify` and re-run their pytest leg in `PYDM1-B58` | `PYDM1-B45` |
| `Q-C2-38` | PyApp DM classifies against System_V1's ledger; `SCOPE.md:101` corrected | `PYDM1-B45` |
| `Q-C2-39` | A batch rewrites `design/**` files that differ only in line endings to their index LF bytes before an audit leg (no tracked change) | `PYDM1-B45`, `WDM1-B26` |
| `Q-C2-40` | The Android `watered` fix and its on-device push re-check are AndroidApp rows (`AN-V1-SYNC-04`) | `SY1-B01` |
| `Q-C2-43` | Server D3a/D2 land on new Android rows: `AN-V1-SYNC-04` (`AN1-B17`), `AN-V1-ADD-05` (`AN1-B03`, blocked) | `PLAN-AN-1` |
| `Q-C2-47` | Server seeding uses the doc's `docker cp` route, seed before the auth leg | `SV1-B09` |
| `Q-C2-48` | A new Server row: the seeder's photo upload reaches the object store from inside the container | `SV1-B09` |
| `Q-C2-50` | AndroidApp: a Compose BOM bump row in `ADM1-B30` (lint reads Kotlin 2.2 metadata), no suppression | `ADM1-B30` |
| `Q-C2-51` | `ADM1-B30`'s re-selection holds `EMULATOR` + `STACK` and creates the headless AVD first | `ADM1-B30` |
| `Q-C2-59` | `SC-V1-DOC-01` is done on `CLAUDE.md` alone; the frozen `AGENTS.md` is not edited | `SC1-B03` |
| `Q-C2-62` | Server stack modules carry one stack-free guard test so a closeout chunk never collects empty | `SV1-B07` |
| `Q-C2-63` | No `tests/stack/__init__.py` (the harness map refuses it); namespace import | `SV1-B07` |
| `Q-C2-65` | `PY-DM-CTL-06`/`FIX-15` re-run in `PYDM1-B58`; the phase-nine delete test gets a row in `PYDM1-B53` | `PYDM1-B46` |
| `Q-C2-69` | If lint fails only on `:core:sync` permissions, `AUTH-03`'s fix moves into `ADM1-B30` (conditional) | `PLAN-AN-2` |
| `Q-C2-71` | `WD-DM1-TOK-14` runs the test file Kit `v1.13.1`'s release entry names | `PLAN-WD-1` |
| `Q-C2-74` | Server: `SV1-B10`'s migration becomes `0007` (plan touch before `SV1-B10`) | `SV1-B01` |
| `Q-C2-75` | Plant profiles are readable only through a live garden the user belongs to (analysis 976c98dc: keep, high) | `SV1-B01` |
| `Q-C2-76` | Pre-change session tokens without a `jti` are refused (one more sign-in) (analysis 976c98dc: keep, high) | `SV1-B01` |
| `Q-C2-83` | PyApp: `LIT-09`…`-11` re-run in `PYDM1-B58`; four ownerless red tests get rows in `B53`/`B54` | `PYDM1-B47` |
| `Q-C2-84` | `PYDM1-B49` runs now; two requirements cells reworded to "implemented" | `PYDM1-B47` |
| `Q-C2-86` | Manual plant profiles: `POST` takes `garden_id`, editor/owner only; shared through that garden | `SV1-B02` |
| `Q-C2-87` | `origin=manual` is the `manual` data source + user-confirmed sources (no column) | `SV1-B02` |
| `Q-C2-88` | `/search/external`: 200 partial, 502 all failed, 503 none configured, 422 bad input | `SV1-B02` |
| `Q-C2-89` | AndroidApp `CONFIGURATION.md` Kit lines move to 1.13.1 in a small ADM1 row | `ADM1-B29` |
| `Q-C2-92` | **Reads a validation cell:** a leg naming a path removed by a later row's done-when runs over the existing paths | `WDM1-B29` |
| `Q-C2-95` | Server create-from-candidate: re-resolved by the adapter, reuse by exact scientific name, manual profiles never matched unless readable | `PLAN-SV-2` |
| `Q-C2-96` | Plant creation (REST and sync) uses the catalog's visibility predicate; an unreadable profile is "not found" | `PLAN-SV-2` |
| `Q-C2-97` | First real search adapter: GBIF, opt-in via `SEARCH_PROVIDERS` | `PLAN-SV-2` |
| `Q-C2-98` | **Reads a validation cell:** Android logout's integration test is against Keycloak (refresh token refused) | `PLAN-AN-3` |
| `Q-C2-101` | Dashboard router tests stub `Request` per test file under Node 24 | `WDM1-B30` |
| `Q-C2-102` | The connection-lost banner clears on the browser's online report (fixed with `WRITE-05`) | `WDM1-B30` |
| `Q-C2-103` | **Reads a validation cell:** `PAT-02`'s leg excludes the busy control's reasonless `aria-disabled`; `grep` for `rg` | `WDM1-B30` |
| `Q-C2-104` | PyApp `TOK-06` re-emits the generated token files for the 1.9.0 version stamp (values unchanged) | `PYDM1-B49` |
| `Q-C2-105` | `BORDER-02`/`ADMIN-03` ran on `TOK-06`'s bracketed condition (pinned 1.9.0) | `PYDM1-B49` |
| `Q-C2-106` | PyApp ships a measured duration history so the 191 s GUI-shell test file gets its own closeout chunk | `PYDM1-B49` |
| `Q-C2-108` | Server plants-list tag facet matches a plant's own or its profile's tag | `SV1-B04` |
| `Q-C2-109` | Tags over REST: list/create and link assign/unassign; rename/delete stay on sync | `SV1-B04` |
| `Q-C2-111` | A Dashboard row held by another row's red is re-run and closed by the owner's batch | `WDM1-B31` |
| `Q-C2-114` | AndroidApp `BUILD-02` keeps `compileSdk 36`; `platforms;android-36` gets installed | `PLAN-AN-4` |
| `Q-C2-117` | **Widens a validation cell:** `SV-V1-VIS-01`'s pytest leg gains `tests/test_tags.py` (share step, no assertion change) | `SV1-B11` |
| `Q-C2-118` | **Reads a validation cell:** "`git diff -- app` empty" read as "the row adds no `app/` path" in a batch with `VIS-01` | `SV1-B11` |
| `Q-C2-124` | **Reads a validation cell:** AndroidApp's clean-tree leg is read by content while `design/**` shows stat-only changes | `ADM1-B38` |
| `Q-C2-126` | PyApp DM D-12/D-04 screen contracts: one narrow row in `PYDM1-B57` at the next plan touch | `PLAN-PY-3` |
| `Q-C2-130` | **Reads a validation cell:** `SC-V1-DS-02` greps for 1.9.1 alongside the literal 1.0.1 leg (row blocked on `Q-C2-131`) | `SC1-B04` |
| `Q-C2-135` | **Reads a validation cell:** `WD-DM1-TOK-09`'s scrim count read as moved by `WRITE-01` (`Q-C2-13` (a) rule) | `WDM1-B33` |
| `Q-C2-136` | `WD-DM1-TOK-12`: the toast key named in `TasksSection`'s doc comment (comment only) | `WDM1-B33` |
| `Q-C2-132` | Enrichment-job API shape (`completed`, REST only, editor/owner trigger) — under analysis `AN-SV1-B03` | `SV1-B03` |
| `Q-C2-133` | Provider status `ready`/`needs_key`/`disabled`, any signed-in user — under analysis `AN-SV1-B03` | `SV1-B03` |
| `Q-C2-134` | Admin-review `stale` (30 days) and `broken_images` rules — under analysis `AN-SV1-B03` | `SV1-B03` |
| `Q-C2-157` | **Reads a standing invariant:** no live compose check for the opt-in GBIF adapter (`SV1-B12`) | the orchestrator |
| `Q-C2-147` | SharedContracts `meta.design_version` 1.9.1 kept; clients move the `semantic-roles.json` digest pin at their next re-pin | `SC1-B04b` |
| `Q-C2-154` | GBIF suggest: Plantae only and ACCEPTED usages first, in a follow-up Server row | `SV1-B12` |
| `Q-C2-155` | GBIF adapter maps every transport error to `connection_failed` | `SV1-B12` |
| `Q-C2-158` | Analysis `AN-SV1-B03`: `Q-C2-132`…`134` kept; contract and client rows in five suites | analysis |
| `Q-C2-159` | Analysis `AN-SV1-B03` findings routed: Android pull tombstones, stuck `in_flight`, `gardenId` flip; Server P5 wording, `from-candidate` stamp, `failed_jobs` scoping | analysis |
| `Q-C2-151` | **Reads a validation cell:** Android dialog clause of `DV-B6b-18`/`-19` has no reachable dialog; `TOK-03`/`-04` done | `ADM1-B30` |
| `Q-C2-152` | `AN-DM1-LIT-01`'s four unreachable screens read from `ADM1-B34`…`B36` device evidence | `ADM1-B30` |
| `Q-C2-160` | **Reads a validation cell:** PyApp `run-all.mjs --paths a b` run as `a,b`; cells corrected by plan touch | `PYDM1-B49` |
| `Q-C2-161` | PyApp: the closeout's merged duration history is committed with every batch (skill wins) | `PYDM1-B49` |
| `Q-C2-166` | SharedContracts `SC-V1-PAGES-02` and `SC-V1-VER-02` new rows for the page-contract amendment | `PLAN-SC-2` |
| `Q-C2-167` | SharedContracts pull schema aligned to the Server's shape in `SC-V1-SYNC-02` | `PLAN-SC-2` |
| `Q-C2-168` | Design 1.10.0 for `SC1-B02`; `disabled` on `states.neutral_status.*` | `PLAN-SC-2` |
| `Q-C2-169` | Server `failed_jobs` scoped by profile sharing (latest failed job per type) | `PLAN-SV-3` |
| `Q-C2-170` | Server from-candidate import stamps `last_enriched_at` on create | `PLAN-SV-3` |
| `Q-C2-172` | Design 1.10.0 copy keys and the disabled placeholder provider kept | `SC1-B02` |
| `Q-C2-178` | **Widens a validation cell** later: `AN-V1-ADD-05` gains a `:core:sync` test at its release plan touch | `PLAN-AN-5` |
| `Q-C2-179` | Android sync-engine defects in a new batch `AN1-B18` | `PLAN-AN-5` |
| `Q-C2-181` | PyApp uploads follow `accepted_entity_types` (type and action) | `PLAN-PY-4` |
| `Q-C2-182` | **Reads a validation cell:** `PY-V1-REFDATA-01`'s prose cell run through its anchor's commands | `PLAN-PY-4` |
| `Q-C2-184` | Dashboard sign-out ends the Keycloak session (Server end-session route) — under analysis AN-AUTH-01 | `PLAN-WD-2` |
| `Q-C2-185` | Dashboard re-pin to design 1.10.0 in `Design_Migration_V1` | `PLAN-WD-2` |
| `Q-C2-187` | **Reads a standing invariant:** no live compose check for `SV1-B13` | `SV1-B13` |
| `Q-C2-190` | **Reads a validation cell:** "TalkBack reads each row once" read as one focus stop per row on the headless AVD | `ADM1-B28` |
| `Q-C2-196` | AndroidApp `AN-V1-ADD-01` moves from `gated` to `todo` at the AndroidApp's next plan touch | `SY1-B02` |
| `Q-C2-202` | Analysis `AN-AUTH-01`: sign-out ends the Keycloak session (`GET /auth/end-session`, `prompt=login`); rows in five suites | analysis |
| `Q-C2-203` | Analysis `AN-AUTH-01` findings: id-token `typ` check and logout CSRF to `SV-V1-SEC-01`; realm seed hygiene to `SV-OPS-INSTALL-01` | analysis |
| `Q-C2-193` | PyApp `B50`'s four rows: named pytest legs re-run after their owners (`B58`) | `PYDM1-B50` |
| `Q-C2-194` | PyApp ownerless stale tab-list assertion gets an owner row (`PY-DM-FIX-21`) | `PYDM1-B50` |
| `Q-C2-195` | PyApp Plant detail's two "Using {source} for {field}" sites join `PY-DM-DETAIL-06` | `PYDM1-B50` |
| `Q-C2-204` | Server prod compose requires `OIDC_POST_LOGOUT_REDIRECT_URI` | `PLAN-SV-4` |
| `Q-C2-207` | Web Admin review region R9 "Failed jobs" (design 1.11.0, `WD-DM1-PAGE-16`) | `PLAN-SC-3` |
| `Q-C2-208` | Server's `/auth/logout` docstring corrected in `SV-V1-AUTH-02`; SharedContracts imports it | `PLAN-SC-3` |
| `Q-C2-209` | One contract wave 3 batch `SC1-B05` (1.5.0 / design 1.11.0) after `SV1-B14` | `PLAN-SC-3` |
| `Q-C2-213` | Generated TypeScript TS2590 red: SharedContracts fixes by regeneration | `WDM1-B37` |
| `Q-C2-214` | Dashboard DM `SCOPE.md` pointer text for `WD-DM1-TOK-15` | `WDM1-B37` |
| `Q-C2-210` | **Reads a validation cell:** Android radio group's per-option TalkBack stops meet C-08 (platform pattern); `THEME-03` re-heard later | `ADM1-B31` |
| `Q-C2-211` | `DV-B6b-09` back-stack leg owned by `AN-V1-SHELL-01` | `ADM1-B31` |
| `Q-C2-212` | **Reads a validation cell:** `NAV-02` grep hits are not routes | `ADM1-B31` |
| `Q-C2-216` | No contract version step for the TypeScript generator fix (`SC1-B06`) | `SC-TSFIX` |
| `Q-C2-217` | TS2590 fixed by a pinned template override | `SC-TSFIX` |
| `Q-C2-219` | `SV1-B14` Requires line folded for the bind check | `SV1-B14` |
| `Q-C2-222` | PyApp token revocation on a daemon thread | `PLAN-PY-5` |
| `Q-C2-223` | PyApp `B48` requirements read as writer order | `PLAN-PY-5` |
| `Q-C2-224` | **Reads a validation cell:** only the named pytest legs of `COPY-05`/`-06` re-run in `B58` | `PLAN-PY-5` |
| `Q-C2-225` | Dashboard re-pin to design 1.11.0 after `SC1-B05` | `PLAN-WD-4` |
| `Q-C2-226` | Dashboard sign-out falls back to `/login` on a 503 end-session | `PLAN-WD-4` |
| `Q-C2-227` | Locations blocked-delete sentence key from SharedContracts later | `PLAN-WD-4` |
| `Q-C2-228` | **Reads a validation cell:** `SCGP1-B01` takes the next contract minor; `SC1-B05` follows it | the orchestrator |
| `Q-C2-229` | Garden planner catalogue follows the Configuration's symbol manifest | `SCGP1-B01` |
| `Q-C2-230` | Garden planner sync: client `sync_id` additive; REST 409 body keys | `SCGP1-B01` |
| `Q-C2-231` | Stream line default width 0.5 m | `SCGP1-B01` |
| `Q-C2-238` | **Reads a validation cell:** `AN-V1-SETTINGS-01`'s "UI tests" include the credentials-form check | `PLAN-AN-6` |
| `Q-C2-239` | `AN-V1-ADD-02` flips to `todo` at the next AndroidApp plan touch | `PLAN-AN-6` |
| `Q-C2-232` | Dashboard: `verified_by_user` shown as high confidence | `WD1-B01` |
| `Q-C2-233` | Dashboard: no per-field confidence (schema gap routed) | `WD1-B01` |
| `Q-C2-234` | Dashboard: Add plant external candidates join in `WD1-B02` | `WD1-B01` |
| `Q-C2-241` | Server GP: merged duration history committed (skill wins) | `SVGP1-B01` |
| `Q-C2-242` | **Cross-suite data effect:** Server rejects PyApp's integer location ids (contract kept, no shim); PyApp located-plant sync red until `PY-GP1-SYNC-01` | `SVGP1-B01` |
| `Q-C2-247` | **Reads a validation cell:** `AN-V1-DOC-01` closes on `CLAUDE.md` alone (Codex freeze) | `AN1-B13` |
| `Q-C2-248` | Android test-only Espresso 3.7.0 / androidx-junit 1.3.0 for API 36 | `AN1-B13` |
| `Q-C2-249` | **Reads a validation cell:** `AN1-B13` rows flip at the first green 14-module lint | `AN1-B13` |
| `Q-C2-250` | PyApp superseded legs rewritten by amendment before `B51`'s re-selection | `PYDM1-B51` |
| `Q-C2-251` | PyApp closeout: 101 untested paths direct-validation-only | `PYDM1-B51` |
| `Q-C2-252` | PyApp `TOK-05` pytest leg re-runs at `B51`'s re-selection | `PYDM1-B51` |
| `Q-C2-253` | Garden location `soil_ph` stays the category string; contract corrected in `SCGP1-B02` | `SVGP1-B02` |
| `Q-C2-254` | **Narrows a done-when:** `server_version`/`If-Match` on locations and plants now, others later | `SVGP1-B02` |
| `Q-C2-255` | Profile spread proven through pull and the detail read | `SVGP1-B02` |
| `Q-C2-265` | `plant_instance` `health_status` added, `health` deprecated, in `SCGP1-B02`'s minor | `PLAN-SC-4` |
| `Q-C2-266` | Per-field confidence closed in the page contract (design 1.12.0) | `PLAN-SC-4` |
| `Q-C2-256` | **Reads a validation cell:** Android unreached component states re-checked by the first page row that reaches them | `ADM1-B32` |
| `Q-C2-259` | Dashboard Add plant external candidates get their own row | `WD1-B02` |
| `Q-C2-260` | Three Dashboard strings routed to SharedContracts copy keys | `WD1-B02` |
| `Q-C2-261` | Dashboard jobs progress as text until C-19 exists | `WD1-B02` |
| `Q-C2-262` | PyApp `PY-DM-RTL-01` waits for the operator to dismiss a Windows Security dialog | `PYDM1-B52` |
| `Q-C2-263` | PyApp two `setFixedSize(0, 0)` allowlist records by plan touch | `PYDM1-B52` |
| `Q-C2-271` | Dashboard `ProtectedRoute.tsx` one-line touch outside `AUTH-01`'s cell accepted | the orchestrator |
| `Q-C2-272` | AndroidApp `:core:sync` lint fix proven by `ADM1-B34`'s closeout lint | `PLAN-AN-7` |
| `Q-C2-273` | AndroidApp `AN-V1-ADD-03` to `todo`; intra-batch order is row order | `PLAN-AN-7` |
| `Q-C2-275` | **Amends a validation cell (next touch):** PyApp `LIT-07` count leg follows `PY-DM-BORDER-02` | `PLAN-PY-6` |
| `Q-C2-278` | Dashboard external candidate imported before Review; Cancel keeps the species | `PLAN-WD-5` |
| `Q-C2-281` | Server 500 on `GET /gardens/{id}/plants` was uncommitted state; new readiness schema-skew row | analysis `AN-GP500` |
| `Q-C2-282` | A Server session that may edit `app/`, `deploy/` or migrations holds `STACK` from launch | analysis `AN-GP500` |
| `Q-C2-283` | **Widens a validation cell** (package amendment GP-DEC-14): Server `SV-GP1-PLAN-01` adds `tests/test_sync_merge.py` | `SVGP1-B03` |
| `Q-C2-286` | AndroidApp test-only `okhttp-mockwebserver` 5.1.0 | `AN1-B18` |
| `Q-C2-287` | AndroidApp one `manifestPlaceholders` line for the `:core:sync` test APK | `AN1-B18` |
| `Q-C2-288` | AndroidApp `SYNC-05`…`-08` stay `needs-reverify` until the `:core:sync` lint is green | `AN1-B18` |
| `Q-C2-289` | PyApp duration-history merge deferred to the next batch | `PYDM1-B62` |
| `Q-C2-295` | `verify-stack` `up` migrates before it waits on `/health/ready` (skill edit before Server `SV1-B15`) | `PLAN-SV-5` |
| `Q-C2-307` | **Reads a validation cell:** Android compositions without a caller pass on build legs; observed by the first caller row | `ADM1-B33` |
| `Q-C2-308` | **Reads a validation cell:** Android heading announcement read from `heading()` semantics until an attended run | `ADM1-B33` |
| `Q-C2-309` | AndroidApp scientific name re-sourced from the taxon under `AN-DM1-ROW-01` (plan touch) | `ADM1-B33` |
| `Q-C2-310` | Dashboard additive `sources` field on the external search answer for `WD-V1-QUERY-08` | `WD1-B12` |
| `Q-C2-301` | PyApp price typed in the user's locale in one test (owner row for `FIX-21`) | `PYDM1-B53` |
| `Q-C2-302` | PyApp owner row for the stale banner-wording test | `PYDM1-B53` |
| `Q-C2-303` | **Amends a validation cell (next touch):** PyApp `DLG-02` grep reads 0 after `DETAIL-01` | `PYDM1-B53` |
| `Q-C2-313` | SharedContracts `soil_ph`, `display_name`, `health_status` go to a new `SCGP1-B03` | `SCGP1-B02` |
| `Q-C2-314` | Server documents the plans 409 and the batch 422 in the export (new row) | `SCGP1-B02` |
| `Q-C2-315` | **Reads a done-when:** Kotlin signature changes from additive OpenAPI keep the step minor | `SCGP1-B02` |
| `Q-C2-316` | **Reads a validation cell:** Android diff legs except `ROW-01`'s four view models | `PLAN-AN-8` |
| `Q-C2-317` | AndroidApp Today header clip fixed under `HOME-01` in `ADM1-B34` (package deviation) | `PLAN-AN-8` |
| `Q-C2-322` | **Reads a validation cell:** Dashboard pin audit read without the Kit's census of a generated tokens.css; Kit finding | `WGP1-B01` |
| `Q-C2-323` | Dashboard planner builds `PlansApi` on the shared Configuration (bridge until `client.ts` opens) | `WGP1-B01` |
| `Q-C2-324` | Dashboard snap is vertex-then-grid only (contract wins) | `WGP1-B01` |
| `Q-C2-328` | SharedContracts copy keys ship as design patch 1.12.1 | `PLAN-SC-5` |
| `Q-C2-331` | Server text-422 mismatch kept a finding, not added to `SV-GP1-OPENAPI-02` | `PLAN-SV-6` |
| `Q-C2-319` | PyApp behaviour-neutral edits outside the GP rows' cells (migration test pin, ruff fixes) kept | `PYGP1-B01` |
| `Q-C2-320` | PyApp migration files named `m00NN_` so the harness can map them | `PYGP1-B01` |
| `Q-C2-321` | **Reads a closeout:** PyApp five pre-existing reds get owner rows; GP rows stay done | `PYGP1-B01` |
| `Q-C2-325` | AndroidApp Today header fixed on the Home TopAppBar (widened deviation) | `ADM1-B34` |
| `Q-C2-326` | AndroidApp empty-state clause left open; no AVD wipe | `ADM1-B34` |
| `Q-C2-327` | AndroidApp large-text fit failures routed to three component rows | `ADM1-B34` |
| `Q-C2-337` | PyApp `plan_repo.py` queries under `SVC-01`; second live plan gets its own row | `PYGP1-B02` |
| `Q-C2-338` | PyApp keep-server reference defect fixed in `SYNC-02` with an extra leg | `PYGP1-B02` |
| `Q-C2-339` | PyApp test that opens the personal app-data database gets a first-priority owner row | `PYGP1-B02` |
| `Q-C2-343` | Server 422 route tests match a body by required ⊆ keys ⊆ properties | `SVGP1-B05` |
| `Q-C2-346` | PyApp tests always run with `PLANT_LIBRARY_APP_DATA` under `.tmp`; a root `conftest.py` row follows | `PLAN-PY-7` |
| `Q-C2-347` | PyApp `LOC-04` product line after `PYDM1-B48` accepted | `PLAN-PY-7` |
| `Q-C2-348` | PyApp pulled second live plan: Server's plan wins, unacknowledged local plan merged into it | `PLAN-PY-7` |
| `Q-C2-349` | **Narrows a done-when:** Dashboard `AGENTS.md` half closed by the Codex freeze; fixture handlers kept | `WD1-B08` |
| `Q-C2-350` | **Reads a done-when:** Dashboard mocked tier proven by the leak check while another stack runs | `WD1-B08` |
| `Q-C2-351` | Dashboard live screenshots follow the SCOPE naming invariant | `WD1-B08` |
| `Q-C2-352` | AndroidApp tab row padding and 44 dp height to fit "Timeline" at 2.0 | `ADM1-B37` |
| `Q-C2-353` | **Reads a validation cell:** AndroidApp disabled-state description read from source until an attended run | `ADM1-B37` |
| `Q-C2-354` | AndroidApp Offline badge clause waits for `ADM1-B36` to resolve the conflict | `ADM1-B37` |
| `Q-C2-355` | SharedContracts aggregate prose `health` -> `health_status` at the next contract change | `SCGP1-B03` |
| `Q-C2-358` | PyApp five more tests without an engine get a first-priority owner row | `PYDM1-B63` |
| `Q-C2-364` | PyApp isolation conftest lives at `tests/conftest.py` | `PLAN-PY-8` |
| `Q-C2-365` | PyApp tests that relied on a leaked engine get owner rows; the conftest is never weakened | `PLAN-PY-8` |
| `Q-C2-361` | Dashboard test scaffolding outside the planner rows' cells | `WGP1-B02` |
| `Q-C2-362` | **Narrows a done-when:** Dashboard planner counts living plants by quantity; Server count alignment routed | `WGP1-B02` |
| `Q-C2-363` | **Reads a done-when:** Dashboard planner empty state offers no setup until `SET-01` exists | `WGP1-B02` |
| `Q-C2-370` | **Reads a validation cell:** AndroidApp status-facet clause observed by `AN-V1-PLANTS-01` | `ADM1-B36` |
| `Q-C2-371` | **Reads a validation cell:** AndroidApp single resolve request observed after a garden switch | `ADM1-B36` |
| `Q-C2-376` | Server location counts change meaning only (no new field) | `PLAN-SV-7` |
| `Q-C2-373` | PyApp drafted `tests/conftest.py` kept in evidence, not committed, until 42 leaking tests get owner rows | `PY1-B14` |
| `Q-C2-379` | AndroidApp Place double read fixed in `SelectField.kt` under `ADD-02` (deviation) | `ADM1-B35` |
| `Q-C2-380` | **Reads a done-when:** AndroidApp `ADD-01` not held on the scientific name (owned by `ROW-01`) | `ADM1-B35` |
| `Q-C2-381` | AndroidApp Add findings routed to `SHELL-01` and `MEDIA-01` | `ADM1-B35` |
| `Q-C2-382` | **Narrows a validation cell:** Dashboard planner nav live leg owner-only (no viewer on the stack) | the orchestrator |
| `Q-C2-389` | **Reads a validation cell:** AndroidApp device legs carried across `ADM1-B35`'s generation-3 profile-filter fix | the orchestrator |
| `Q-C2-386` | Dashboard planner setup confirm reads "Save" until `SidePanel` gets a label prop | `WGP1-B03` |
| `Q-C2-387` | Dashboard Undo/Redo as text buttons (no icon asset) | `WGP1-B03` |
| `Q-C2-388` | Dashboard plan outline drawn after create, patched into the boundary | `WGP1-B03` |
| `Q-C2-393` | **Reads a validation cell:** AndroidApp Back from a tab root returns to Today (per-tab stacks) | `AN1-B01` |
| `Q-C2-383` | PyApp planner pin stays at design 1.9.0; the 1.12.1 move belongs to the DM re-pin row | `PYGP1-B03` |
| `Q-C2-384` | **Reads a done-when:** PyApp planner list equality proved on an agreeing library; Locations count row routed | `PYGP1-B03` |
| `Q-C2-385` | PyApp three tests migrated for the Garden plan destination | `PYGP1-B03` |
| `Q-C2-394` | AndroidApp Home Undo only while the care log is still queued; info toast after sync (copy routed to SharedContracts) | `AN1-B01` |
| `Q-C2-396` | Dashboard planner plant panel stacked above the element library in the Library tab | `WGP1-B04` |
| `Q-C2-397` | Dashboard place panel confirms with the shared 'Save' until the component takes a label | `WGP1-B04` |
| `Q-C2-398` | **Amends a package scope:** Dashboard plant-library gate in `routes.ts` and its route test | `WGP1-B04` |
| `Q-C2-405` | **Reads a page contract:** Dashboard Locations tree shows living-amount counts, fact line counts records; contract wording to SharedContracts | `WD1-B01` |
| `Q-C2-399` | PyApp planner scene test migrated for label shapes | `PYGP1-B04` |
| `Q-C2-400` | PyApp 'Remove from plan' clears the whole placement unit; Undo restores it | `PYGP1-B04` |
| `Q-C2-401` | **Reads a done-when:** PyApp `UNDO-01` closed on shortcuts and buttons; Edit-menu entries routed | `PYGP1-B04` |
| `Q-C2-408` | **Reads a component contract:** Dashboard plan canvas ARIA kept as built (group + buttons); Configuration finding | `PLAN-WD-6` |
| `Q-C2-409` | Dashboard planner pans with Ctrl+arrow keys | `PLAN-WD-6` |
| `Q-C2-410` | Dashboard toasts move beside an open side panel (`WD-DM1-WRITE-14`) | `PLAN-WD-6` |
| `Q-C2-402` | AndroidApp plant data reads as out of date after one hour without sync | `AN1-B02` |
| `Q-C2-403` | AndroidApp Snooze writes status and `snoozed_until`, keeps `due_date`; wording to SharedContracts | `AN1-B02` |
| `Q-C2-404` | AndroidApp Plants badges under the list row until `ROW-01` adds the slot | `AN1-B02` |
| `Q-C2-411` | PyApp second-live-plan edge case with a held delete conflict routed to a new row | `PYGP1-B07` |
| `Q-C2-412` | PyApp outline clash on the pulled plan routed to a new row | `PYGP1-B07` |
| `Q-C2-423` | Tasks Snooze and reschedule write status and `snoozed_until`, keep `due_date` (as `Q-C2-403`) | `PLAN-SC-6` |
| `Q-C2-424` | **Amends a page contract** (new row): Locations tree counts living amounts, fact line counts records | `PLAN-SC-6` |
| `Q-C2-425` | Plan aggregate gains the location description (additive minor; Server, SharedContracts, Dashboard rows) | `PLAN-SC-6` |
| `Q-C2-426` | Configuration: the web shell reflows down to 640 CSS px; the 1024 token stays the desktop floor | `PLAN-SC-6` |
| `Q-C2-414` | Dashboard 200 % reflow: shared-shell row adopts the Configuration rule; `A11Y-01` blocked on it | `WGP1-B05` |
| `Q-C2-415` | **A bound missed:** Dashboard planner zoom 15 fps / drag 6 fps; `PERF-01` blocked, a performance row first, `<canvas>` fallback later | `WGP1-B05` |
| `Q-C2-416` | Dashboard planner drag defects on the bound garden get their own row | `WGP1-B05` |
| `Q-C2-417` | PyApp tool-name test migrated for the Area tool | `PYGP1-B05` |
| `Q-C2-418` | **Reads a closeout:** PyApp one-off native crash in a `PlantListView` test gets an owner row | `PYGP1-B05` |
| `Q-C2-419` | **Changes a done row's code:** PyApp geometry hang on rectangles fixed; SharedContracts case and Dashboard row routed | `PYGP1-B05` |
| `Q-C2-420` | AndroidApp Room version 2 by AutoMigration for the inbox | `AN1-B03` |
| `Q-C2-421` | AndroidApp inbox item without a note reads 'No note yet' | `AN1-B03` |
| `Q-C2-422` | AndroidApp stack tests run only with `-StackTests` | `AN1-B03` |
| `Q-C2-427` | SharedContracts C-27/C-28 name `aria-pressed` everywhere at design 1.13.0 | `SC1-B09` |
| `Q-C2-430` | Server: no reference-image download route until something stores one | `PLAN-SV-8` |
| `Q-C2-433` | SharedContracts two rewordings that follow their rows' done-whens kept (design 1.14.0) | `SC1-B10` |
| `Q-C2-436` | **Reads a proposal:** PyApp keeps cancelling a never-sent create on delete; §3.7 wording to its owner | `PLAN-PY-9` |
| `Q-C2-437` | PyApp pulled live plan applies a held delete as keep-server and moves local work (`SYNC-04`) | `PLAN-PY-9` |
| `Q-C2-438` | PyApp pulled area outline wins a location clash (`SYNC-05`) | `PLAN-PY-9` |
| `Q-C2-439` | **Reads a validation cell:** PyApp planner frame rate proved only in the attended walkthrough | `PLAN-PY-9` |
| `Q-C2-440` | Dashboard `PERF-01` unchanged; production-build measure in `PERF-02`; a dev-only miss comes back to you | `PLAN-WD-7` |
| `Q-C2-441` | **Amends a package scope:** Dashboard `e2e/smoke.spec.ts` for the shell reflow test | `PLAN-WD-7` |
| `Q-C2-449` | SharedContracts three consistency edits kept at design 1.15.0 | `SC1-B11` |
| `Q-B9-36` | Desktop planner: "Edit plan"/"Done" as an outline action | the analysis (master rework B9) |
| `Q-B9-37` | Desktop "Garden plan" view shortcut Ctrl+8 | the analysis (master rework B9) |
| `Q-B9-38` | Desktop edit-mode side panel: two tabs, Library \| Inspector | the analysis (master rework B9) |
| `Q-B9-39` | `color.highlight.drag_target` DARK variant | the analysis (master rework B9) |
| `Q-B9-40` | An area's Kind and the location's Type | the analysis (master rework B9) |
| `Q-C2-443` | PyApp held-delete rule also covers a push-rejection conflict on the plan; no schema change | `PYGP1-B08` |
| `Q-C2-456` | AndroidApp 'No note yet' fallback wherever an inbox item is named by its note | `PLAN-SC-7` |
| `Q-C2-457` | **Reads a contract versioning rule:** the geometry-case change rides the next contract step | `PLAN-SC-7` |
| `Q-C2-458` | **Answered by the operator (b):** PyApp `PY1-B10` and `PYDM1-B29` run unattended too | `PLAN-PY-10` |
| `Q-C2-459` | **Reads a validation cell:** PyApp planner names proved by Accessibility Insights / UI Automation; the Narrator listen stays open | `PLAN-PY-10` |
| `Q-C2-446` | Dashboard marker drag keeps its look; the C-28 act state gets a Design_Migration row | `WGP1-B06` |
| `Q-C2-447` | Dashboard garden-list reveal after release accepted; a list scroll container goes to Design_Migration | `WGP1-B06` |
| `Q-C2-448` | **A bound missed again:** Dashboard production build zoom 13 fps / drag 23 fps; a paint-layer row before the `<canvas>` fallback | `WGP1-B06` |
| `Q-C2-460` | **Reads a done-when:** AndroidApp CARE-03 built now, closed only after CARE-02 is done | `AN1-B04` |
| `Q-C2-461` | AndroidApp care copy without contract keys ships as written (as `Q-C2-402`) | `AN1-B04` |
| `Q-C2-462` | **Amends a package scope:** AndroidApp Harvest preset without quantity/unit/product (D-V1-10); no snackbar on snooze | `AN1-B04` |
| `Q-C2-467` | **Reads a validation cell:** Dashboard `WD-DM1-VGATE-01`'s review line is given on the gate report with the `WD-DM1-QA-01` sign-off | `PLAN-WD-8` |
| `Q-C2-468` | Dashboard garden-list scroll container is a Configuration finding for SharedContracts | `PLAN-WD-8` |
| `Q-C2-469` | **Amends a package scope:** Dashboard `WD-DM1-PAGE-22` after `WD-GP1-PAINT-01`, one live spec added to `SCOPE.md` §2 | `PLAN-WD-8` |
| `Q-C2-470` | **A bound missed:** PyApp planner real-window pan/zoom p95 47–74 ms against 33.3 ms; PERF-01 blocked, a canvas follow-up and an idle re-measure next | `PYGP1-B06` |
| `Q-C2-471` | PyApp planner walkthrough after PERF-01 is done, on an idle desktop | `PYGP1-B06` |
| `Q-C2-472` | PyApp frame-rate evidence records overlapping windows by process, never their titles | `PYGP1-B06` |
| `Q-C2-473` | **Reads a package scope:** PyApp paint and drag caching accepted as fixes inside `app/gui/garden_plan/**` | `PYGP1-B06` |
| `Q-C2-474` | **Amends a package scope:** Dashboard smoke test's nav list gains "Garden plan" under `WD-DM1-SHELL-10` | `WDM1-B40` |
| `Q-C2-475` | Dashboard design audit excludes the git-ignored `e2e-report/` by its own row next plan touch | `WDM1-B40` |
| `Q-C2-476` | Dashboard re-pin to the current Configuration (1.15.1) planned as `WD-DM1-TOK-18` | `WDM1-B40` |
| `Q-C2-477` | **Reads a done-when:** PyApp `PY-V1-DV-13` stays needs-reverify until an audio listen; `PYDM1-B29` waits with it | `PLAN-PY-11` |
| `Q-C2-478` | PyApp Shift+F10 proven offscreen in PLC-03, confirmed at the screen in WALK-01 | `PLAN-PY-11` |
| `Q-C2-480` | **Reads a done-when:** AndroidApp CARE-04 closed; notification bundle tap and "Turn on" permission go to a follow-up row | `AN1-B04` |
| `Q-C2-488` | **Amends a page contract:** the garden list scrolls on its own on both web and desktop planner pages | `PLAN-SC-8` |
| `Q-C2-489` | **Reads a contract versioning rule:** the garden-list step is design 1.16.0 (minor) | `PLAN-SC-8` |
| `Q-C2-482` | **A bound missed:** PyApp planner open time 1.07–1.16 s under machine load (same at base); TEST-01 re-runs on the idle desktop with PERF-01 | `PYGP1-B09` |
| `Q-C2-483` | PyApp hover card's button pops out as a window after Delete: a new planner row before the re-run | `PYGP1-B09` |
| `Q-C2-484` | PyApp hover card left behind after a canvas resize: same row as `Q-C2-483` | `PYGP1-B09` |
| `Q-C2-485` | **Reads a proposal:** Dashboard PERF-02 re-run uses the paint record (snap guide, wheel steps) before A-4 | `WGP1-B08` |
| `Q-C2-490` | AndroidApp reads an offset-less sync time as UTC until the Server sends offsets | `PLAN-AN-10` |
| `Q-C2-491` | AndroidApp star drawables allowlisted as asset literals until a Configuration star exists | `PLAN-AN-10` |
| `Q-C2-492` | **Amends a validation cell:** SharedContracts SC1-B14 probe reads the row height from the first visible row (checks unchanged) | `SC1-B14` |
| `Q-C2-493` | **Amends a validation cell:** SharedContracts SC1-B14 census names its three files instead of an ignored folder | `SC1-B14` |
| `Q-C2-494` | **Amends a page contract:** design 1.16.0 lets the setup pages' stage stretch to the list's three-row floor | `SC1-B14` |
| `Q-C2-501` | PyApp adopts design 1.16.0 in one re-pin row `PY-DM-TOK-07` (Design_Migration_V1) | `PLAN-PY-12` |
| `Q-C2-503` | Dashboard shows design 1.15.0's first-run and quantity-error copy by its own row after the re-pin | `PLAN-WD-9` |
| `Q-C2-504` | **Amends a package scope:** Dashboard list-scroll live proof in a new spec added to `SCOPE.md` §2 | `PLAN-WD-9` |
| `Q-C2-498` | **Reads a done-when:** AndroidApp select's label read from Compose's label child on the platform tree; `SelectField` unchanged | `AN1-B19` |
| `Q-C2-499` | **Reads a validation cell:** AndroidApp PLANTS-02's no-change leg read over `feature/plants` only | `AN1-B19` |
| `Q-C2-505` | PyApp quiet-desktop check ignores idle Gradle daemons and the Xbox app helper (both recorded) | `PYGP1-B06` |
| `Q-C2-509` | **Reads a validation cell:** Dashboard PERF-02 measured with Playwright's trace off (zoom 26 fps traced, 56 untraced; drag 53); plan amendment, then re-run | `WGP1-B06` |
| `Q-C2-510` | Dashboard build red on contract 1.8.0 until `WGP1-B07` adopts the field; PERF-02's build leg re-runs then | `WGP1-B06` |
| `Q-C2-512` | PyApp canvas proxy met offscreen (23/27 ms) but projects 41–43 ms real-window; re-measure first, the next lever only if it misses | `PYGP1-B10` |
| `Q-C2-513` | PyApp real-window frame-rate test gets an explicit opt-in; meanwhile every leg exports the offscreen platform | `PYGP1-B10` |
| `Q-C2-518` | Server old sync-log payloads normalized on read, not rewritten | `PLAN-SV-8` |
| `Q-C2-519` | Server keeps naive timestamp columns (stored UTC), sends offsets | `PLAN-SV-8` |
| `Q-C2-520` | **Amends a page contract:** the snooze sheet says "Snooze until" on Plant detail and Tasks | `PLAN-SC-9` |
| `Q-C2-521` | **Reads a contract versioning rule:** the snooze wording is design 1.17.0 (minor) | `PLAN-SC-9` |
| `Q-C2-522` | SharedContracts Gallery snooze notes reworded by a later design-step row | `SC1-B15` |
| `Q-C2-524` | **Amends a package scope:** AndroidApp Undo keeps an earlier merged write; two files added to SYNC-09 | `AN1-B20` |
| `Q-C2-525` | AndroidApp token refresh after a 401: network failure retried, refusal signs out | `AN1-B20` |
| `Q-C2-529` | Dashboard `WGP1-B05` keeps its order after the PERF-02 re-run; split only if it stays blocked | `PLAN-WD-10` |
| `Q-C2-531` | **Reads a contract versioning rule:** task `due_date`/`snoozed_until` become dates in the schema, contract 1.8.1 patch, no regeneration | `PLAN-SC-10` |
| `Q-C2-532` | **Amends a contract schema:** task `due_date` nullable, as the export has it | `PLAN-SC-10` |
| `Q-C2-527` | **Amends a package scope:** PyApp HOV-02 widened to `garden_list.py` (the stray window was the side panel's button) | `PYGP1-B11` |
| `Q-C2-528` | PyApp pointer tests' order dependency: duration history kept at HEAD, an isolation row next plan touch | `PYGP1-B11` |
| `Q-C2-538` | AndroidApp re-sync commits only the files it syncs; other line-ending-only paths untouched | `PLAN-AN-11` |
| `Q-C2-539` | **Amends a package scope:** AndroidApp "Snooze until" group name proven by a new instrumented test (SCOPE §2 exception) | `PLAN-AN-11` |
| `Q-C2-540` | PyApp PERF-01's next row measures through the paint event (render() proxy read half the cost), starting from the fill cost | `PYGP1-B06` |
| `Q-C2-541` | PyApp WALK-01 stays behind PERF-01 (requirement cell unchanged) | `PYGP1-B06` |
| `Q-C2-553` | **Amends a validation cell** and **a package scope:** PyApp CANVAS-04 proxy gate 28.3 ms; PERF-01's command names the real-window opt-in (Q-C2-513 a, GP-DEC-23); duration history committed from PYGP1-B12 on (SCOPE §2, Q-C2-528 a) | `PLAN-PY-13` |
| `Q-C2-550` | AndroidApp "Snooze until" label hidden by `hideFromAccessibility()` so the test reads the visible text | `ADM1-B39` |
| `Q-C2-562` | **Reads a validation cell:** Dashboard PAGE-23 measures edit mode at 1440 × 900 only (no edit mode below 1200 px) | `WDM1-B42` |
| `Q-C2-563` | Dashboard re-pin to design 1.17.x is a separate row in the next plan touch | `WDM1-B42` |
| `Q-C2-564` | Dashboard garden list scrolls in a `.gp-list__body` wrapper; drag-bound spec unchanged | `WDM1-B42` |
| `Q-C2-568` | **Amends a page contract:** the edit-mode side panel gets its own block-axis bound in the next design step; Dashboard PAGE-23 re-runs unchanged after its re-pin | `WDM1-B42` |
| `Q-C2-559` | PyApp test reset also clears the app style sheet a MainWindow leaves | `PYGP1-B12` |
| `Q-C2-560` | PyApp stale hover card after a page switch is a product defect: new owner row; TEST-03 blocked until then | `PYGP1-B12` |
| `Q-C2-561` | PyApp PYGP1-B13 keeps requiring TEST-03 | `PYGP1-B12` |
| `Q-C2-569` | **Reads a page contract:** design 1.18.0 adds no assertion for a tab switch; Assertion 15 stands | `PLAN-SC-11` |
| `Q-C2-572` | Dashboard drag: ring and handle move with the ghost | `WDM1-B41` |
| `Q-C2-573` | Dashboard PAINT-01 vitest case's late save: test fix routed to Garden_Planner_V1 | `WDM1-B41` |
| `Q-C2-574` | Dashboard drag offset after a selection in a scrolled page routed with Q-C2-568 (design 1.18.0) | `WDM1-B41` |
| `Q-C2-578` | PyApp TEST-03 re-run in its own batch PYGP1-B15 after the hover-card fix (requirements cell gains HOV-03) | `PLAN-PY-14` |
| `Q-C2-581` | **Reads a contract:** Server REST task read stays without snoozed_until (contract 1.8.1) | `PLAN-SV-9` |
| `Q-C2-586` | SharedContracts toolbar scroll-padding owned by a later design step | `PLAN-SC-12` |
| `Q-C2-595` | **Amends a package scope:** Dashboard Design_Migration_V1 SCOPE gains one live spec for TOK-20 | `PLAN-WD-11` |
| `Q-C2-596` | Dashboard side panel: `.gp__side` scrolls, title and tabs in a sticky head | `PLAN-WD-11` |
| `Q-C2-604` | **Reads a validation cell:** Dashboard TOK-20 live spec adds edit mode at 1440 × 600 (the cell's sizes unchanged) | `WDM1-B43` |
| `Q-C2-614` | **Reads a package scope:** Dashboard PAGE-23 keeps its sub-pixel reveal fix and one extra vitest case | `WDM1-B42` |
| `Q-C2-610` | **Amends a page contract:** PyApp canvas draws without antialiasing only while panning or zooming, one exact repaint on settle (C-26 § Motion amendment); flagged for the operator | `PYGP1-B13` |
| `Q-C2-620` | **Reads a contract versioning rule:** the C-26 motion step is design 1.19.0 (minor) | `PLAN-SC-13` |
| `Q-C2-621` | **Amends a page contract:** C-26's settled antialiased frame follows within 320 ms | `PLAN-SC-13` |
| `Q-C2-623` | **Amends a validation cell:** PyApp CANVAS-04 amended in place to the motion route (Q-C2-610 a) | `PLAN-PY-15` |
| `Q-C2-624` | PyApp re-pin to 1.19.0 is a new row PY-DM-TOK-08 (PYDM1-B69) after PYDM1-B68 | `PLAN-PY-15` |
| `Q-C2-625` | PyApp canvas settles after `motion.duration.fast` (120 ms) | `PLAN-PY-15` |
| `Q-C2-626` | **Answered by the operator 2026-12-22:** (a) — Dashboard DV-04/-11: a console error only the old version logs, shown gone today, is recorded and no longer holds the rows; DV-11 still owes its placeholder table; a Dashboard plan act writes it into the package, then DV-05/-07/-10 re-run | `WD1-B10` |
| `Q-C2-627` | **Reads a done-when:** Dashboard DV-09 legends checked against the page contracts | `WD1-B10` |
| `Q-C2-628` | **Reads a done-when:** Dashboard DV-10 toast: C-12 governs; stripe deviates, row blocked | `WD1-B10` |
| `Q-C2-629` | Dashboard migration base served by git archive into .tmp | `WD1-B10` |
| `Q-C2-633` | PyApp closeout g2 after moving the session's own stackdump scratch | `PYDM1-B68` |
| `Q-C2-636` | PyApp Inspector fields wider than the dock pane: a later Design_Migration_V1 row | `PYDM1-B69` |
| `Q-C2-639` | **Reads a validation cell:** Dashboard QUERY-04 provider-down and AUTH-01 503 clauses close on their HTTP-boundary vitest cases | `WD1-B02` |
| `Q-C2-640` | **Reads a done-when:** Dashboard QUERY-07 closes; the unknown-tag case becomes a new row | `WD1-B02` |
| `Q-C2-652` | **Reads a page contract:** Dashboard Search count agrees with its noun; `search.count` one/other forms routed to SharedContracts | `PLAN-WD-12` |
| `Q-C2-645` | **Reads a page contract:** PyApp's C-26 Motion reading (symbols, widgetless renders, fits and layout scrolls stay antialiased) | `PYGP1-B13` |
| `Q-C2-656` | SharedContracts takes `addplant.review.disagree` into design 1.20.0 | `PLAN-SC-14` |
| `Q-C2-657` | SharedContracts phone Add page counts wait for its next touch | `PLAN-SC-14` |
| `Q-C2-658` | **Reads a page contract:** two-count keys give each noun a one:/other: pair | `PLAN-SC-14` |
| `Q-C2-659` | PyApp drag misses the real-window bound in a dense place (pan and zoom now meet it): an order-independent drag test row and a drag paint-cost row | `PYGP1-B06` |
| `Q-C2-666` | PyApp frame-rate drag measured at a named densest place, the chip test unchanged | `PLAN-PY-16` |
| `Q-C2-667` | PyApp 1.20.0 re-pin proves the Search count's noun with a test instead of version only | `PLAN-PY-16` |
| `Q-C2-668` | PyApp drag paint row: a proxy already within 28.3 ms changes nothing and asks again | `PLAN-PY-16` |
| `Q-C2-675` | PyApp frame-rate drag place: the costliest reachable place (F-B06-9's), the five unreachable dense candidates dropped | `PYGP1-B16` |
| `Q-C2-684` | Dashboard takes design 1.20.0 through a new re-pin row at its next plan touch | `WDM1-B46` |
| `Q-C2-691` | Dashboard 1.20.0 re-pin row also updates the live Add plant spec's count pattern to Assertion 6 (reads a page contract) | `PLAN-WD-13` |
| `Q-C2-688` | PyApp keeps the pixel-identical drag backdrop (drag frame cost halved) while CANVAS-05 waits on `Q-C2-687` | `PYGP1-B17` |
| `Q-C2-687` | **Answered by the operator 2026-12-05:** PyApp CANVAS-05 gate basis = the offscreen proxy pinned to the performance cores (preflight and gate); a package amendment re-derives the proxy and re-reads the row; PYGP1-B06's real-window re-measure stays the proof | `PYGP1-B17` |
| `Q-C2-697` | PyApp Inspector: a 6 px label clip only with the offscreen box font and a scroll bar, accepted as built | `PYDM1-B70` |
| `Q-C2-698` | PyApp planned-plant Inspector action row too wide at 240 px: a follow-up Design_Migration_V1 row | `PYDM1-B70` |
| `Q-C2-700` | PyApp planned-plant Inspector test creates its plant in its own case; the shared harness unchanged | `PLAN-PY-17` |
| `Q-C2-701` | PyApp plant Inspector action row always stacked, as the area's | `PLAN-PY-17` |
| `Q-C2-709` | PyApp sync push loses its per-operation results (F-B06-11): a new System_V1 H sync row | `PYGP1-B06` |
| `Q-C2-710` | PyApp `PY-GP1-WALK-01` done with its reds filed (reads a done-when) | `PYGP1-B06` |
| `Q-C2-711` | PyApp 12 walkthrough observations triaged into rows at the next plan touch | `PYGP1-B06` |
| `Q-C2-713` | Workspace SY1-GP-02 convergence walkthrough runs unattended (as Q-C2-454 (b)) after the PyApp sync fix; requirements amended, validation unchanged | orchestrator |
| `Q-C2-716` | PyApp F-B06-10 stays with `PY-DM-SHELL-05` until its re-verify; a new row then if it is done (reads a validation cell) | `PLAN-PY-18` |
| `Q-C2-717` | PyApp three walkthrough observations get no row: designed behaviour | `PLAN-PY-18` |
| `Q-C2-718` | SharedContracts adds a desktop 'placed' toast key at its next design step; PyApp `PY-GP1-PLC-05` waits on it (a page contract amendment through SharedContracts) | `PLAN-PY-18` |
| `Q-C2-719` | Dashboard DV-05/-07/-10 stay blocked on DV-04 (Q-C2-626) as written; the DV-06/-09/-13 asymmetry recorded (reads a requirements cell) | `WD1-B10` |
| `Q-C2-722` | Workspace SY1-GP-01 accepted on 'adds no broken link'; the link checker's 996 pre-existing breaks go to a later row (reads a validation cell) | `SY1-B08` |
| `Q-C2-725` | PyApp sync fix keeps its guard that never marks a superseded outbox row sent | `PY1-B18` |
| `Q-C2-726` | PyApp: a fresh idempotency key for a superseded row after a transport error, a later sync row | `PY1-B18` |
| `Q-C2-728` | Dashboard conformance-matrix notes for C-11/12/13 wait for a row whose context names the matrix (reads package scope) | `WDM1-B39` |
| `Q-C2-731` | Workspace SY1-GP-02 seeds its own garden through the API (the reseed would truncate every garden) | `SY1-B08` |
| `Q-C2-732` | 'Desktop offline' = no sync until Sync now, network up | `SY1-B08` |
| `Q-C2-733` | Workspace SY1-GP-02 done with scenarios 1 and 3 failed and routed (F-GP2-3: a silent overwrite after a conflict); S5 closes on its checklists (reads a done-when; veto keeps it open until fixed and re-run) | `SY1-B08` |
| `Q-C2-734` | F-GP2-1, -3, -4, -5 to the PyApp, F-GP2-2 to the Dashboard, by plan touches | `SY1-B08` |
| `Q-C2-735` | PyApp closes the Server's conflict records with keep_server after its own resolution lands | `PLAN-PY-19` |
| `Q-C2-736` | PyApp: an edit during an open conflict waits for the resolution | `PLAN-PY-19` |
| `Q-C2-737` | PyApp: no rejected-rows notice until a contract key exists | `PLAN-PY-19` |
| `Q-C2-738` | SharedContracts web Locations counts plants by GP-LST-02 (amends a page contract; reverses Q-C2-424's record count) | `PLAN-WD-14` |
| `Q-C2-739` | SharedContracts web Garden plan treats a 422 'Entity not found' as a conflict (amends a page contract) | `PLAN-WD-14` |
| `Q-C2-741` | PyApp `schema_version` stays '12' after migration 0013 | `PY1-B19` |
| `Q-C2-742` | PyApp: a held Server delete gets a row so Keep server applies the tombstone | `PY1-B19` |
| `Q-C2-743` | PyApp PY1-B19 fixed two closeout-review gaps in-batch | `PY1-B19` |
| `Q-C2-744` | SharedContracts desktop Locations wording unchanged (reads a page contract) | `PLAN-SC-15` |
| `Q-C2-745` | SharedContracts Pattern_write_surface DM-13 not amended in 1.21.0 (reads a page contract) | `PLAN-SC-15` |
| `Q-C2-746` | SharedContracts web planner gets plan.conflict.deleted for a 422 (amends a page contract) | `PLAN-SC-15` |
| `Q-C2-750` | PyApp PY1-B20: two HTTP test doubles answer the new open-record call | `PY1-B20` |
| `Q-C2-751` | PyApp: conflicts record their garden and close per garden (next plan touch) | `PY1-B20` |
| `Q-C2-752` | PyApp: 4 open test conflict records on the dev stack stay as leftovers | `PY1-B20` |
| `Q-C2-756` | Dashboard: garden-plan test headroom row in Garden_Planner_V1; WD-V1-CI-01 blocked until then | `WD1-B05` |
| `Q-C2-759` | AndroidApp: plan touch narrows AN1-B09's release rows off the feature Requires (amends Requires, not a validation cell) | `AN1-B09` |
| `Q-C2-766` | PyApp per-garden conflict close: 404 stamps, 403 waits for the next push | `PLAN-PY-20` |
| `Q-C2-767` | PyApp held Server delete recorded as `sync_conflict.server_deleted` | `PLAN-PY-20` |
| `Q-C2-768` | PyApp 1.21.0 re-pin is a new PYDM1-B74 after PYDM1-B73 | `PLAN-PY-20` |
| `Q-C2-772` | AndroidApp release keystore: the operator creates it outside the repo; REL-01's signed leg waits (**operator act**) | `PLAN-AN-15` |
| `Q-C2-775` | PyApp: a sent-create row keeps later writes (F-B21-1), next plan touch | `PY1-B21` |
| `Q-C2-778` | Dashboard: PlantsPage test headroom row in System_V1 (F-WGP1-B11-01); WD-GP1-TEST-01 waits on it | `WGP1-B11` |
| `Q-C2-762` | Server CI: per-file E501 ignore for the kit checker, kit file untouched | `SV1-B06` |
| `Q-C2-763` | **Answered by the operator 2026-12-05 (O-4 sign-off):** SV-V1-SEC-01 F5 (media content type) deferred with a register entry | `SV1-B06` |
| `Q-C2-764` | **Answered by the operator 2026-12-05 (O-4 sign-off):** SV-V1-SEC-01 C1 (enrichment cooldown) deferred with a register entry; a later Server row routes the cooldown | `SV1-B06` |
| `Q-C2-765` | Server household install design accepted as built | `SV1-B06` |
| `Q-C2-781` | AndroidApp release signing reads a git-ignored keystore.properties | `AN1-B22` |
| `Q-C2-782` | AndroidApp: a plain-text token from an earlier install is rewritten encrypted | `AN1-B22` |
| `Q-C2-783` | AndroidApp CI builds against vars.SHAREDCONTRACTS_REF, else main | `AN1-B22` |
| `Q-C2-784` | PyApp: cross-garden re-push checked at the next plan touch | `PY1-B24` |
| `Q-C2-790` | PyApp PYGP1-B22 fixed the conflict Field cell's 'Entire record' in-row | `PYGP1-B22` |
| `Q-C2-791` | PyApp: three conflict-review naming gaps get one Garden_Planner_V1 row (next plan touch) | `PYGP1-B22` |
| `Q-C2-802` | PyApp: a sent create's follow-up write re-bases on its answer, next push | `PLAN-PY-21` |
| `Q-C2-803` | PyApp: each outbox row records its garden and pushes there | `PLAN-PY-21` |
| `Q-C2-804` | PyApp: Edit manually takes a reference by name, no new control | `PLAN-PY-21` |
| `Q-C2-805` | Server reaps orphan `queued` photo rows left by failed uploads (routed to the Server package) | `AN1-B05` |
| `Q-C2-806` | AndroidApp keeps an uploaded photo's local file 14 days from capture, never deletes an unconfirmed one | `AN1-B05` |
| `Q-C2-807` | AndroidApp: the upload client's log drops signed query strings; MockWebServer as an `app` androidTest dependency (both outside the rows' file cells) | `AN1-B05` |
| `Q-C2-808` | PyApp: a sent create's follow-up keeps its own base, only ever raised; a resolution's re-push queues behind the create (reads the row's anchor) | `PY1-B25` |
| `Q-C2-814` | Server: `duration_history.json` restored to HEAD, the merge left to the next Server batch (deviates from the suite guide) | `SV1-B06` |

**Operator answers 2026-12-03 ~20:40 UTC+1, orchestrator chat (session 7aea785c):** `Q-C2-46` — Python 3.14 is this machine's base interpreter and JDK 21 runs Gradle (guides follow); `Q-C2-107` — sessions may modify and remove containers (volumes and images still never); `Q-C2-68`/`-77` still wait on the SDK install.

**Operator answer 2026-12-03 ~20:50:** `Q-C2-77` — Android 16 (API 36) instead of 15: `compileSdk 36`, an API 36 emulator image; `targetSdk`/`minSdk` unchanged.

**Operator answers 2026-12-04, operator guide session 8d2df0cc:** `Q-C2-262` — the Windows Security dialog dismissed (12:18 UTC; `DESKTOP` free); `DESIGN_KIT_REF` = `v1.13.1` set on github.com in PlantLibrary_Dashboard and PlantLibrary_AndroidApp (12:23 UTC, `O-2b`); `Q-C2-455` — Kit findings kept as a list (`O-8`); B2 — no PyApp test run by hand until `PY1-B14` lands; `Q-C2-295` — the `verify-stack` reorder when quiet; `Q-C2-454` — the attended batches run unattended, the `WDM1-B36` sign-off stays his.

**Operator answer 2026-12-04 ~18:15 UTC+1, orchestrator chat (session 7aea785c):** `Q-C2-458` — "Yes, automate PY1-B10 and PYDM1-B29 too" (b).

### Q.2 New questions of this runbook (`Q-C2-…`, answered)

**Answered by the operator 2026-12-03 13:19 UTC, session 3ac83bdc: "Q.2: All recommended options." — `Q-C2-01`, `-02`, `-03` each resolve to (a).**

| ID | Question | (a) recommended | Other options | Waits |
|---|---|---|---|---|
| `Q-C2-01` | How are the GUI lane's ~220 `needs-reverify` rows re-verified in Phase C? | One `plan-batch` amendment per client (`S2-1`) adds a re-pin batch and a few Phase C re-verification batches that take over the rows by area in plan order, each row's validation cell unchanged and one scoped closeout per batch; the visual-gate batch stays last. About 15–20 sessions instead of ~75 | (b) re-select every Phase B batch by key, one session each (~75 sessions, no plan change); (c) your own reading | `S2-1a/b/c` |
| `Q-C2-02` | When are the batches `S1-1` plans (PYDM1 plan touch 7: Q-B6c-164…173) implemented? | After `R-5`, as ordinary Phase C batches with their own validation — they add no new `needs-reverify` debt | (b) before `R-5`, Phase B style (mechanical checks only), like `PYDM1-B41`…`B44` — delays `R-5` by a few sessions and adds rows to re-verify | `S1-4` (only under (b)) |
| `Q-C2-03` | Phase C has about 80–90 batches. Keep running them as pasted sessions, or bind the suites on a Conductor instance? | Stay out of band through `S2`/`S3` (one pasted session per batch from this runbook); decide the bind at the start of `S4` with the measured pace | (b) bind now (owed items 11, 15, 19 of the master runbook §3b come first); (c) never bind for V1 | `S4` review |

**`Q-C2-04` — the operator's directives for the orchestrated program (answered by the operator 2026-12-03, the orchestrator prompt prepared in session 3ac83bdc; register row `Q-C2-04`).** Verbatim:

1. Execution machine. Tests run on this machine; Conductor development runs on another machine. No other user or program runs tests here. For this program, CLAUDE.md rule 2 ("one test slot") is replaced by the resource locks of §3: independent validations may run at the same time.
2. Autonomy. You launch the child sessions yourself; nothing waits for me to paste a block. Queue and parallelize the complete remaining work of the superproject and all suites.
3. Tests. From R-5 on, a batch runs whatever its validation cells require (pytest, builds, the stack, the emulator, the GUI harness). Before R-5 nothing builds, launches or tests (runbook §2 rule 2 stands).
4. Decisions. A small deviation: take the recommended option yourself and list it for my veto. If you cannot answer it directly, launch an analysis session (§5). If that still leaves it open, ask me, and keep everything else running.
5. Pushes. You push at every stage boundary and at least once a day (CLAUDE.md rule 5: each moved suite's main first, the superproject last after the gitlinks are verified on the remotes; never forced).
6. Watchdog. A check every 30 minutes that everything still works and nothing hangs (§6).

Reading: for this program the superproject `CLAUDE.md` rule 2 (one test slot) is replaced by the resource locks `STACK`, `EMULATOR`, `DESKTOP`, `SCREEN` (one holder each); §2 rule 6 (paste routes) is carried out by the orchestrator, which launches each step's block itself.

**The twelve process decisions, answered by the operator 2026-12-22 16:34–16:36 UTC, continuation runbook `A-2`, operator session 176d7c58** (`PROPOSAL_process-and-layout-reconciliation_2026-12-14.md` § 9; words and options in the register). All twelve resolve to (a), `Q-C2-823` with other models. No rule text changes before `P-2`.

| ID | Decision | What was taken |
|---|---|---|
| `Q-C2-816` | 1 | Stage `P` runs before the next product batch |
| `Q-C2-817` | 2 | A session commits on a green gate; the driver pushes the suite, moves the gitlink and pushes the superproject |
| `Q-C2-818` | 3 | The driver script replaces the orchestrator session; unattended sessions run in `auto` |
| `Q-C2-819` | 4 | `validate-real-stack`, `real-stack-validator`, the closeout in generations and chunks, and hand-written evidence for machine-checked rows are removed |
| `Q-C2-820` | 5 | A strict quarantine list for known reds; one re-run alone for a red under load |
| `Q-C2-821` | 6 | Tests in parallel processes; the four locks are files the driver holds |
| `Q-C2-822` | 7 | A session takes in-scope questions itself, noted in the journal; the named kinds stop for the operator |
| `Q-C2-823` | 8 | A batch runs on the model its rows name, **with Opus 5.6 and Sonnet 5.6 instead of 5.5** |
| `Q-C2-824` | 9 | The new package layout |
| `Q-C2-825` | 10 | One design step per stage boundary; version-only re-pins by script |
| `Q-C2-826` | 11 | The nightly, once the gates exist |
| `Q-C2-827` | 12 | Tiers by seconds, worktrees, the owed-proof script and a Conductor bind stay out |

### Q.3 Later, not now

**Kit release from the findings list** (`Q-C2-455`, `O-8`): your own Kit session works through `handovers/FINDING_design-kit-findings-list_2026-12-04.md`; listed here until you close it.

`Q-C1-24`'s sign-offs (`O-4`) when the security triage exists; the backlog decisions (`O-5`); the gates the planner and GUI packages put when their batches reach them (each lands in the register and in §Q here).

## O. The operator session

Start a fresh session — **Opus 5.5 · high**, cwd `C:\Programmierung\SW_Development` — and paste:

```text
You are the operator session of the PlantLibrary Phase C runbook (cwd C:\Programmierung\SW_Development, branch master). Read rework\PROMPTS_phase-c-runbook_2026-12-03.md §Q and the register rework\REGISTER_operator-questions_2026-10-13.md: every row whose State is open, and every row whose Answer says "answered by the orchestrator" with no "confirmed by the operator" line. If none, say so in one screen and stop. Otherwise walk them: first the 19 listed rows of §Q.1 as one set (one line each: what was built or planned, what a veto would change), then each Q-C2 row (the fact check, (a) and why, the other options, which steps wait). Record the operator's words verbatim with the UTC time, "asked in <this session's name>" and the option it resolves to; for a confirmation add "confirmed by the operator <date>: <words>, no veto" to the row's Answer cell; mirror Q-B6* states in rework\PROMPTS_master-rework-runbook_2026-10-13.md §Q and Q-C2 states in the Phase C runbook §Q; flip the Phase C runbook §L row O-1. Never answer a question yourself; edit only the register, the two §Q sections and that §L row; no test of any kind; check git status --porcelain rework/ is empty before you write. Hygiene checker (python scripts/hygiene/repo_hygiene_check.py check) at zero violations, then commit by pathspec and push (git push).
Commit line: phase-c: operator - questions answered <date> (<ids>)
```

## L. Ledger — flip as you go

Status vocabulary: `todo` · `running` · `done <date> — <repo> <sha>` · `held (<why>)` · `retired (<Q-id>)`. Batches are not listed: their checklists are the ledger.

| Step | Title | Status | Note |
|---|---|---|---|
| `O-1` | Operator session: 19 vetoes, Q-C2-01…03 | done 2026-12-03 — superproject (this commit) | §O; no veto, Q-C2-01…03 (a); session 3ac83bdc |
| `O-2` | GitHub: `DESIGN_KIT_REF` = `v1.13.0`, design-conformance enabled (three clients) | done 2026-12-03 — operator (GitHub) | the operator's word in the orchestrator chat (session 7aea785c), ~14:25 UTC: "O-2 finished."; recorded at `S1-4` on `Q-B6a-44` |
| `O-7` | Your Kit session: RC-C2-01 + RC-K4-05 (`Q-C2-08`) | done 2026-12-03 — Kit `ddee8b5`, tag `v1.19.0` (master `fe212c2`, pushed) | run by the orchestrator on the operator's word "run O-7 yourself" (child session 2f53a381); `run-all --changed-paths-from`, `design/conformance/frozen_runtimes.txt`; each client's Kit re-pin row also adds `frozen_runtimes.txt` naming `.codex` | the three clients' re-pin rows (planned by `S2-1a/b/c`) wait on its tag |
| `O-7b` | Kit `v1.13.1`: RC-C2-01 + RC-K4-05 backported to 1.13.0 (`Q-C2-15`) | done 2026-12-03 — Kit `bd2e373`, tag `v1.13.1` (branch `kit/v1.13.1`; master note `5dacd2e`; pushed) | the operator's answer 2026-12-03 ~17:40 UTC+1, orchestrator chat (session 7aea785c): "Kit v1.13.1 backport" (v1.19.0's `C-31` is not in the Configuration 1.9.0 Gallery); run by the orchestrator (child session 4fd8c019); the clients' Kit re-pin rows take `v1.13.1` |
| `O-2b` | GitHub: `DESIGN_KIT_REF` = `v1.13.1` (Dashboard, AndroidApp) | done 2026-12-04 — operator (GitHub) | the operator's word in the operator guide session 8d2df0cc, 12:23 UTC (not checked by CLI: `gh` is not installed) |
| `O-8` | Your Kit session: a Kit release from the findings list (`Q-C2-455`) | todo | `handovers/FINDING_design-kit-findings-list_2026-12-04.md`; the Kit is read-only from here |
| `S1-1` | PYDM1 plan touch 7 | done 2026-12-03 — PyApp `3c86371` | PyApp; `PYDM1-B45`…`B47` (after `R-5`), `B48` gated on the `S2-1c` re-pin; Q-B6c-174…176 listed for veto |
| `S1-2` | Configuration step (lane B5) | done 2026-12-03 — SharedContracts `ab75033` | SharedContracts `design/` 1.9.0 (DR-1.9-01…11); left items in its decision record § L; Q-C2-05, -06 listed for veto |
| `S1-3` | Owed small texts: Dashboard V1 proposal; suite guides' live-package lines | done 2026-12-03 — Dashboard `8eec743`, PyApp `9f00ff4`, AndroidApp `29fc67e`, Server `4db88cd`, SharedContracts `4be9659` | Dashboard `867fd88`: the proposal's "Amended 2026-10-14" paragraph (D-V1-13, D-V1-14; `Q-B6a-20`, `Q-B6a-118` (a)) and its INDEX line; each suite guide's live-package lines (`Design_Migration_V1` ×3, `Garden_Planner_V1` ×4) |
| `S1-4` | `R-5`: master rework closed; `CLAUDE.md` names this runbook; pushes | done 2026-12-03 — superproject (this commit) | master runbook §0 Closed, §1 final, §L `R-5`; `HANDOVER_master-rework-close_2026-12-03.md`; `CLAUDE.md` rule 2 → `Q-C2-04`; pushes are the orchestrator's |
| `S2-1a` | Dashboard re-verification plan | done 2026-12-03 — Dashboard `ee3bcc2` (ids `cb1276d`) | DM-DEC-51: run order `WDM1-B26` (re-pin 1.9.0), `B27`, `B28` (Kit re-pin, blocked: Q-C2-15), `B29`…`B35` (45 rows by area), `B36` (gates, attended) last |
| `S2-1b` | AndroidApp re-verification plan | done 2026-12-03 — AndroidApp `ab27f5b` (ids `b9dd90d`) | `AMEND-PC1`: run order `ADM1-B28` (re-pin 1.9.0), `B30`…`B37` (51 rows by area), `B23` last; `ADM1-B29` (Kit re-pin) waits `O-7`'s tag; 27 register rows planned, `DV-B6b-05`/`-06`/`-15` left |
| `S2-1c` | PyApp re-verification plan | done 2026-12-03 — PyApp `8e610ec` | run order `PYDM1-B45`, `B46`, `B47`, `B49`, `B50` (re-pin 1.9.0), `B48`, `B51`…`B59` (123 rows by area), `B60` (Kit re-pin), `B29` (gates, attended) last |
| `S2`…`S6` | Batch stages | — | truth in each package's `TASK_CHECKLIST.md`; §1 is re-measured by the static census (`python -B scripts/harness/check_batch_packages.py`) whenever it is three days old |

## T. Trying the apps yourself

None of the clients has been built or launched since the GUI rework began (2026-10-13); expect rough edges until `S2` re-verifies them. The start commands are in each suite guide's command block (`PlantLibrary_<Suite>/CLAUDE.md`).

| Part | Ready today? |
|---|---|
| PyApp offline (desktop, no server) | yes — `.venv` present; the suite guide's offline launch line, with the `.venv` interpreter |
| Server stack (API, Keycloak, Postgres, MinIO, Redis) | after you start Docker Desktop; the `verify-stack` skill brings it up, migrates and seeds |
| Dashboard (web) | `node_modules` present, Node 24; the dev server needs the stack and Keycloak for sign-in |
| PyApp online | after the stack is up |
| AndroidApp | not yet: no AVD exists and the APK predates the rework; its first build is the first AndroidApp batch of `S2-2` |

## H. History

- 2026-12-03 — written at superproject `b817447` (Opus 5.5 · high) on the operator's request "update or create a new master runbook with the current state and the plan for the next weeks including all the open questions and tasks for me"; `Q-C2-01`…`03` added to the register in the same commit; the master runbook's §0, §Q and its §L `R-5` row point here.
- 2026-12-14 — paused by the operator since 2026-12-05 22:22 ("Pause now", orchestrator chat, session 7aea785c); three finished batches wait for integration. The state after the pause is `SNAPSHOT_phase-c-status_2026-12-14.md`, the reconciliation of the three process kits is `PROPOSAL_process-and-layout-reconciliation_2026-12-14.md`, and the steps from here are `PROMPTS_continuation-runbook_2026-12-14.md`; this file stays the runbook of record until that runbook's step `A-2`.
