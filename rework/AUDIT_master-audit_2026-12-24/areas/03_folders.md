# Area 3 — Folders, file names, archive

Read at superproject `47eeb12`, Workspace `7acd725`, SharedContracts `7480e95`, Server `aa22445`, PyApp `fea9084`,
Dashboard `9e42a4f`, AndroidApp `ece9c0e`. Every tracked file (10,416) has a line or belongs to a group line in
`areas/03_dispositions.csv` (2,412 lines: `path,action,new_path,reason`; actions `keep`, `move`, `archive`,
`remove-copy`, `check`). The census agent's full report is `areas/raw/03_census.md`; its script is
`G:\Programmierung\PlantLibrary\.tmp\audit-2026-12-24\census\census.py`. The lead read five of its claims at the
source (the checker's pattern, the driver's constant, the parity check, the PyApp test, the tracked databases) and
changed five lines of the CSV (one target folder for each old `archive/`).

Not read: most documents themselves. A disposition comes from where a file lies, what its package's state says and
who cites it, not from its text. Evidence folders, binaries, databases, generated clients and the design canon were
not opened. Relative links inside moved files were not counted; the script of section 4 finds them.

## 1. Today, in numbers

| Repository | tracked files | documents | top-level entries today → target | keep | move | archive | remove copy |
|---|---|---|---|---|---|---|---|
| superproject | 236 | 65 | 16 → 11 | 173 | 7 | 56 | 0 |
| Workspace | 1,177 | 464 | 19 → 12 | 460 | 179 | 534 | 4 |
| SharedContracts | 1,502 | 117 | 22 → 23 | 1,489 | 0 | 10 | 3 |
| Server | 321 | 134 | 17 → 17 | 297 | 11 | 10 | 3 |
| PyApp | 1,997 | 604 | 32 → 26 | 1,586 | 15 | 192 | 201 |
| Dashboard | 2,489 | 406 | 33 → 31 | 2,274 | 4 | 10 | 201 |
| AndroidApp | 2,694 | 370 | 27 → 26 | 2,203 | 12 | 278 | 201 |
| **all** | **10,416** | **2,160** | | 8,482 | 228 | 1,090 | 613 |

- 706 documents get a new path (207 moved, 499 archived). 628 live files cite one of them, 231 records (journals,
  validations, decision records: not edited) and 442 history files.
- 83 dated files and set folders carry the type first today: 65 move anyway and get the new name on the way, 18 lie
  in live packages.
- By weight: 391 MB tracked, of which evidence 264 MB, design canon copies 56 MB, agent files 25 MB, product source
  with tests and scripts 16 MB (`areas/07_features.md` section 7).

## 2. The target: the same seven places in every repository

```
NOW.md                 what runs, what waits for the operator, what was decided for review   (written by the driver)
CLAUDE.md  README.md   the guide of the repository
docs/
  plans/               proposals, plans, runbooks, open registers          <YYYY-MM-DD>_<TYPE>_<topic>.md
  audits/              audits and reviews, findings lists                  <YYYY-MM-DD>_AUDIT_<topic>.md or a set folder
  journal/             handovers and dated notes that belong to no package
  evidence/            evidence of no package (a package's evidence stays in the package)
  guide/               standing how-to texts of the suite; Workspace: docs/system/ for the system description
  archive/             INDEX.md, RENAMED.md, packages/<Package>/, <yyyy-mm>_<track>/, skills/
implementation/        QUEUE.md, README.md and the live packages only
hygiene/  scripts/  .claude/                      and the product's own folders, unchanged
```

- **Decisions** stay where their rule lives (a package's `decisions/<yyyy-mm>/`, `hygiene/HYGIENE_DECISIONS.md`):
  that rule is good. The obvious place to *find* them is one generated page per repository, `docs/DECISIONS.md`, made
  by the generator that already writes a package's `views/DECISIONS.md` (`scripts/layout/`), and listed from `NOW.md`.
- **Journals** of a package stay in the package (`journal/`); `docs/journal/` is for what belongs to none.
- **Live packages**: `System_V1_Implementation` everywhere; `Design_Migration_V1` in the three clients;
  `Garden_Planner_V1` in PyApp, Server, SharedContracts, Dashboard; later `Garden_Planner_V2`. Closed packages
  (`MVP` in five suites, PyApp `Archive_PreMVP`, Workspace `System_Integration_MVP`, `System_Design_Architecture`,
  `System_Tooling`, `Server_VM_Setup`) go to `docs/archive/packages/` by `git mv`.
- The superproject's `rework/`, `reviews/`, `handovers/`, `repo-hygiene/`, `onboarding/`, `archive/` dissolve into
  `docs/`. The Workspace's `strategy/`, `methodology/`, `prompts/`, `MVP_Reconciliation/`, `system_description/`,
  `archive/`, `REPOSITORY_MAP.md` likewise.
- `AGENTS.md` and `.codex/**` stay where they are (frozen, `Q-G-09 (a)`).

## 3. Findings

### FO-01 Dated files sort by type, and the checker forbids the form the operator wants
- place: `scripts/hygiene/repo_hygiene_check.py:93-104` (`STANDARD_PATTERN_SOURCE`, `standard_pattern`,
  `set_folder_pattern`: type first, date last); the same file in each suite; the rule text in 14 instruction blocks
  (the superproject `CLAUDE.md` section "Repository hygiene", each suite's, the frozen `AGENTS.md` marker blocks).
- effect: `rework/` lists 16 `AUDIT_…`, then `EVIDENCE_…`, then `PROMPTS_…`: the newest document is somewhere in the
  middle. A file named `2026-12-24_AUDIT_x.md` in a declared root is a violation today, so no session can start the
  new form by itself.
- change: the checker comes from the Repo Hygiene Kit, which is shared with the other project and read-only from
  here. **Kit `0.4.0`** (one session in the Kit's own checkout, step `KIT-1` of the runbook): a pin key
  `name-form` with the values `type-first` (default, so nothing changes for a consumer that does not flip) and
  `date-first`; the standard pattern, the set-folder pattern, the prompt scan and the prompt floor read the form
  from the pin; the installed rule block prints the pinned form; `HANDOVER`/`FINDING` keep their looser date rule.
  Then each repository flips in one commit by the script of section 4. One form per repository afterwards: the 18
  dated files in live packages are renamed too (decision of the lead: two forms side by side are worse than 18
  renames; their old names resolve through the "Renamed" table).
- size: M (Kit S, flip M)      priority: P1      confidence: high
- covered by: nothing found (`areas/04_harness.md` HA-09 is the same finding from the harness side)

### FO-02 Six places for "what is going on now", none complete
- place: superproject top level (16 entries): `rework/` (the open runbook, four registers, 30 files of closed
  tracks), `handovers/`, `reviews/` (an index and no file), `repo-hygiene/`, `onboarding/`, `archive/`; the driver's
  `.tmp/orchestrator/` (state, log, questions); each suite's `QUEUE.md` and `STATE.md`; the orchestrator's own
  `STATUS.md` outside the repository.
- effect: the operator cannot open one file and see what runs, what waits for them and what was decided in their
  name (`areas/01_process.md` PR-06). A new session reads `rework/INDEX.md` with 35 lines of which four are live.
- change: the tree of section 2; `NOW.md` written by the driver (runbook step `SUP-4`); the closed tracks go to
  `docs/archive/<yyyy-mm>_<track>/` (`2026-09_repo-hygiene`, `2026-09_conductor-onboarding`, `2026-10_master-rework`,
  `2026-12_phase-c-and-process`).
- size: M      priority: P1      confidence: high
- covered by: nothing found

### FO-03 Closed packages stand beside live ones
- place: `implementation/MVP` in five suites (AndroidApp 278 files, 20.5 MB), PyApp `implementation/Archive_PreMVP`
  (64), Workspace `System_Integration_MVP` (284), `System_Design_Architecture` (18), `System_Tooling` (14),
  `Server_VM_Setup` (3). Every `STATE.md` among them says "MVP-archive (frozen 2026-07-10)".
- effect: the superproject guide needs a paragraph to say which packages are requirements and which are history
  ("Every other package … is history: read for context, never for requirements"); guards carry lists of frozen
  packages (`scripts/harness/check_batch_packages.py:63-75`, `check_package_newlines.py:62-70`); the Workspace's gate
  table still names prefix `SDA`.
- change: `git mv` to `docs/archive/packages/<Package>/`; the paragraph in the guide becomes "everything under
  `implementation/` is live"; the guards' lists shrink to one path rule; `SDA` leaves the Workspace's
  `scripts/gate.toml` (no open line uses it).
- size: M      priority: P1      confidence: high
- covered by: nothing found

### FO-04 613 tracked files are byte-equal copies that nothing reads
- place: PyApp, Dashboard, AndroidApp `.agents/skills/**` and `.github/skills/**` (four Kit skills twice in each
  client: 594 files, 13 MB); the retired `validate-real-stack`, `real-stack-validator`, `design-adoption` in the
  suites (19 files). Checked by git blob id.
- effect: weight in every clone and every search; a skill edit by the Kit's installer rewrites three copies.
- change: remove the copies; in the same commit add `.agents` and `.github` to
  `design/conformance/frozen_runtimes.txt` of each client (the parity check
  `scripts/design/check-parity.mjs:33` compares all four runtimes unless a line there freezes one; today only
  `.codex` is listed) and remove `.github/hooks/impeccable.json`, which starts a script inside the removed copy. The
  PyApp's frozen `.codex/hooks.json` then points at a file that is gone: Codex is not run, the decision entry says
  so. The origins of the three retired items move to `docs/archive/skills/` in the superproject. Runs in runbook
  step `SUP-2` together with "skills from one place" (`areas/02_skills.md`), which removes the other 130 copies.
- size: S      priority: P1      confidence: high
- covered by: nothing found

### FO-05 Two thirds of the tracked bytes are screenshots, and every capture row adds 30 to 60 more
- place: 3,904 evidence files, 264 MB (`validation/`, `evidence/`, `current_state/`); Dashboard 112 MB and AndroidApp
  126 MB kept in live packages; four AndroidApp PNGs over 1.3 MB each; 289 groups of the same screenshot in several
  run folders (15.7 MB of repeats). `.git`: PyApp 148 MB, Dashboard 113 MB.
- effect: slow clones and searches, pushes of tens of megabytes per capture batch, and nobody looks at the 40th
  picture of a set. The proof a reader uses is the contact sheet and the reviewer's verdict.
- change: from now on a capture set in git is **one contact sheet (JPEG, about 200 KB), a manifest with each file's
  name, size and SHA-256, and the text verdict**. The full-size PNG, UI dumps and logcat go to an evidence store
  outside the repositories: `G:\Programmierung\_evidence\PlantLibrary\<suite>\<row>-<run>\`, kept (not scratch), its
  path in one environment variable that the capture scripts and the gate read. What is tracked today stays (it is
  history and a rewrite of history is not proposed). The store is one copy on one disk: the pictures can be made
  again by the capture scripts in minutes; a second copy is the operator's choice (section 6).
- size: M (capture scripts and `run-batch` text: runbook step `SUP-5`; the capture commands: queue lines `PYDM1-P03`, `WDM1-P03`, `ADM1-P03`)      priority: P1      confidence: high
- covered by: nothing found (since 2026-12-22 the gate's record already replaces evidence files for what a machine
  checks; pictures were left out of that rule)

### FO-06 Run-state databases of a July validation are tracked in the Workspace
- place: `PlantLibrary_Workspace/implementation/System_Integration_MVP/validation/evidence/MVP-VALIDATION-20260708-01/`
  `pyapp_validation_appdata_20260709-1655/plant_library.db` with `-wal`, `-shm`; `…_20260713-1420/plant_library.db`
  with `-wal`, `-shm`, a `backups/plant_library_2026-07-13_14-09-03.zip` and a provider cache. **Not opened.**
- effect: if that validation run used real plants or a real account, they are in the pushed history of a remote
  repository. If it used test data, nothing.
- change: none by a session. The files are archived with their package like everything else. Whether they may stay
  in the history is the operator's (section 6).
- size: S      priority: P1 (to know)      confidence: low (content unknown by design)

### FO-07 Two registers say "open" for work that is done
- place: `rework/REGISTER_deferred-validations_2026-10-13.md`: of 132 lines "planned", 57 have all their rows done,
  54 have open rows, 21 name no row that exists; of 52 "deferred", 31 are done and 20 name no row.
  `rework/REGISTER_unplanned-backlog_2026-10-13.md`: `UB-01` (plain HTTP at home) and `UB-03` (Gradle 9) have no row.
- effect: a planning session that trusts the register plans work twice or skips work that has no owner.
- change: the register is closed by script in the restructure step: a line with done rows is struck with the rows'
  commit; a line with open rows is dropped (the row owns it); the 41 lines without a row are listed once in
  `NOW.md` under "no owner" and planned or closed by the next plan act of their suite. Then the register goes to
  the archive. `UB-01` is answered in `areas/07_features.md` F6 (the phone stays strict, the guide changes);
  `UB-03` gets its row by queue line `AN1-P04`.
- size: S      priority: P1      confidence: medium (the cross-check is the census script's, 21 lines unresolved)
- covered by: nothing found

### FO-08 The PyApp carries four dead trees that code still names
- place: `backend/` (28 files: a FastAPI stub from before the Server suite) with `Dockerfile`, `docker-compose.yml`,
  `tests/test_p0_config.py:10` (imports `backend.config`), `pyproject.toml:37,57` (`backend*` is packaged);
  `Documentation/` (48 files, two over 1 MB; not opened by the app since `eef6219`, still on the allowlist of
  `tests/test_repo_hygiene.py:71,100` and cited at `CLAUDE.md:195`); `GUI/` (50 files, of which `CLAUDE.md:76-80,349`
  binds two); `.docpipeline/` with `run_docs_pipeline.sh`; `.vscode/DRIVER_*.ps1` and a `tasks.json` that points at
  a deleted file; `scripts/harness/` (two files of 199 and 197 KB, `areas/04_harness.md` HA-20).
- effect: a release build packages a server stub; a new session reads a guide that says the backend "will live
  alongside `app/`"; 130 files in searches.
- change: not by the mechanical script, because tests, packaging and the guide must change with it: one plan line
  in the PyApp lane (`PY1-P11` in the runbook): archive the four trees by `git mv` to `docs/archive/`, move the two
  bound GUI files to `docs/guide/gui/`, drop `backend*` from the package, move or retire the one test, correct the
  guide. The Server's `scripts/harness/` goes with queue line `SV1-P04`.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### FO-09 Local and IDE state is tracked
- place: PyApp `.claude/settings.local.json` (a hook on every edit, `SK-19`), PyApp `.vscode/` (5), AndroidApp
  `.idea/` (18, with a device selector).
- change: untrack (`git rm --cached`, the files stay on disk) and ignore; in `PY1-P11` and the AndroidApp's P2 line `AN2-P05`. size: S, priority: P2.

### FO-10 Notes beside the source: one of three read was wrong
- place: 19 `app/**/*.md` in the PyApp; `main_window.md` calls `Actions` an inner class (it is `app/gui/actions.py:11`).
  The guide's rule: "module docs live next to the source file" (`CLAUDE.md:252`).
- effect: a wrong note misleads more than none. 16 were not read.
- change: no archive by guess. The rule becomes "a module note is checked by the batch that changes the module, or
  deleted by it"; the closeout reviewer agent gets that line. size: S, priority: P3.

### FO-11 Held names, frozen citers
- place: seven files and eleven folders that move are cited by `AGENTS.md` or `.codex/**`, which are never edited;
  27 names are held in a hygiene record; 16 exempt trees must exist where their exemption names them
  (`areas/raw/03_census.md`, "Held names").
- effect: a `git mv` alone turns the hygiene check red in every repository (`root-missing`, a held name gone, an
  exempt tree gone).
- change: the script writes, per repository, one decision entry that releases every hold whose only citers are
  frozen or history files and names `docs/archive/RENAMED.md` as the table through which old names resolve; it
  rewrites the roots table and the exemptions in `hygiene/CONSUMED_HYGIENE.md` in the same commit. The entry's id is
  minted by the session after the search that session rule 7 asks for.
- size: part of the script      priority: P1      confidence: high

### FO-12 Smaller ones
- The Workspace's `README.md` and `REPOSITORY_MAP.md` name old `D:` paths; the map is replaced by the layout table
  of the guide. P2, S.
- `docs/PlantLibrary_System_Artefact/` in the Workspace is a saved web page with spaces and a long dash in its file
  names: archive. Eight zero-byte PNGs and twelve zero-byte outputs in MVP evidence: archive with their package.
- SharedContracts `generated/**/docs/**`: 274 Markdown files written by the client generator, read by no one but
  the drift compare. Keep; idea (P3): generate without the docs.
- 51 `INDEX.md` are kept by hand. After the flip an index is a sorted listing: the script writes it
  (`restructure.py index`), a session no longer adds lines. P2, S.

## 4. How the move and the new names happen: one script, one stop

Both changes rewrite the same references (2,095 name references in 389 files for the names alone; 628 live files
for the paths), so they are **one act per repository**, not two.

1. **`KIT-1`** Kit `0.4.0` (FO-01). Nothing in a consumer changes until it flips.
2. **`SUP-7` build and rehearse** (driver may run; nothing tracked moves): `scripts/layout/restructure.py` in the
   superproject, input `03_dispositions.csv` (group lines expanded from `git ls-files`). Verbs:
   - `plan` (the dry run): per repository the moves, the references to rewrite by class (live: rewritten; record
     and history: left, resolved by the table), the holds to release, the roots and exemptions to redeclare, the
     code lines that must follow (the list is in `areas/raw/03_census.md`, "Moves that code or tools must follow":
     `scripts/orchestrator/drive.py:21,57`, `nightly.py:62`, three guards, five skills, the bridge table, each
     suite's link baseline), and the relative links that break. It writes the mapping table
     (`old path → new path`) for all seven repositories.
   - `apply --repo <name>`: `git mv`, rewrite live references to the new paths of **all** repositories, append
     the mapping to `docs/archive/RENAMED.md`, write the `INDEX.md` files, update the hygiene pin, stage. It ends
     with the hygiene check and the link check and leaves the tree staged and uncommitted when either is red.
   - `verify`: no old name left in live text; every old name in a record or history file resolves through a table.
   The rehearsal applies it to throw-away clones under `.tmp/` and runs each clone's hygiene and link check.
3. **`SUP-8` the flip** (driver stopped, every tree clean): Workspace first (713 of the 1,318 moves, no product
   code), SharedContracts, Server, Dashboard, AndroidApp, PyApp (after `PY1-P11`), the superproject last with the
   driver's constant, the guards and the guide. One commit per repository, each suite's gate once, then the
   gitlinks. FO-07 (registers) and the guide texts (`areas/02_skills.md` #4) are in the same step.

Nothing is deleted. The only removals are byte-equal copies whose origin stays (FO-04) and index lines.

## 5. Where the census rules did not fit, and what the lead decided

| Misfit | Decision |
|---|---|
| Date-first names fail the check in a declared root | Kit `0.4.0` first (FO-01); no root is left undeclared to get round it |
| 18 dated files in live packages | renamed with their repository (FO-01) |
| PyApp `GUI/` is partly bound by the guide | the two bound files move to `docs/guide/gui/`, the rest is archived (FO-08) |
| PyApp `Documentation/` is on a test's allowlist | archived by `PY1-P11`, the test follows |
| `backend/` takes `Dockerfile` and `docker-compose.yml` along | yes: both serve only the stub (FO-08) |
| Dashboard `references/` is cited by the live design package | keep where it is |
| The GUI methodology is cited by live packages and by the Design Kit | archive; live citers are rewritten by the script; the Kit's stale path is a finding for the Kit |
| Skill copies cannot just be removed | with `frozen_runtimes.txt` in the same commit (FO-04) |
| The open-questions register is written by the driver | moves with `drive.py:57` in the superproject's commit; from `SUP-4` on its content is a section of `NOW.md` |
| Module notes | no move (FO-10) |

## 6. For the operator

- **FO-06**: say whether the July validation run used real plants or a real account. If yes, the two database
  folders should leave the remote history; that is a history rewrite and yours to order. No session opened them.
- **FO-05**: the evidence store is one copy on `G:`. Name a second place if you want one; without it the pictures
  are re-made by script when lost.
- **FO-04**: the copies under `.github/skills` serve GitHub Copilot. Nothing in the project uses it. If you do, say
  so and the copies come back by the Kit's installer.
