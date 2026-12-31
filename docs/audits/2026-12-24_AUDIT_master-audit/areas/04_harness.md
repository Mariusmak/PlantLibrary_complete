# Area 4 — Harnesses and tests

Lead's summary, one measurement of its own and the decisions first; the reviewer's full findings (`HA-01` to `HA-25`,
the gate table, the date-first mechanics, the queue grammar) follow unchanged below the line. Read at superproject
`eea2994`. Verified by the lead at the source line: `HA-01` (`scripts/orchestrator/drive.py:146`), `HA-02`
(`.claude/settings.json`: 28 git patterns and nothing else), the PyApp gate's step list (`scripts/gate.toml`) and the
duration record (`.tmp/gate/pytest_durations.json`).

## HA-GPU The test emulator can use the graphics card: one third of the CPU, twice the frame rate (measured)

- place: `PlantLibrary_AndroidApp/scripts/run_headless_tests.ps1:119` and `start_gui_emulator.ps1:51`
  (`"-gpu", "swiftshader_indirect"`); `.claude/skills/android-validation/SKILL.md:84`.
- measured 2026-12-24 14:49 to 14:53 on this machine (i7-12700K, RTX 5070 Ti), AVD `plantlibrary_test_noGUI` (4 cores,
  2 GB), a read-only instance on port 5560, headless, the installed PlantLibrary app scrolled 48 times; script
  `.tmp/audit-2026-12-24/lead/emu_measure.sh`, logs and two screenshots per mode under `.tmp/audit-2026-12-24/lead/emu/`:

  | | `-gpu host` | `-gpu swiftshader_indirect` |
  |---|---|---|
  | renderer the emulator chose | NVIDIA GeForce RTX 5070 Ti (`gles_mode_selected:host`) | swiftshader |
  | boot to `sys.boot_completed` | 22 s | not recorded (the line was cut) |
  | CPU while idle | 0.56 cores | 0.68 cores |
  | CPU while scrolling the app | **1.43 cores** | **3.97 cores** (all four of the AVD) |
  | frame time, median / 90th percentile | 20 ms / 34 ms | 42 ms / 117 ms |
  | janky frames | 21 % | 55 % |

- effect: with the software renderer every animation and every scroll of a capture run takes all the AVD's cores; that
  is the load that turns the other project's timing tests red, and it is why a turn on the device is slow (area 1,
  `PR-08`). `-gpu host` works without a window on this machine.
- change: `-gpu host` as the default in both scripts and in the skill, with a parameter `-Gpu swiftshader_indirect` as
  the fallback; the capture rows record the renderer in their evidence header. One caution, to be checked in the step
  itself: recapture three pages in both modes and compare them (anti-aliasing may differ by a pixel; the design
  migration's measured captures must not move). If they differ, captures keep the software renderer and everything
  else takes the card.
- size: S      priority: P1      confidence: high (CPU and frames measured once; the picture comparison not done)
- covered by: nothing found

## What matters, with the lead's decisions

| # | Findings | Decision | Where it runs |
|---|---|---|---|
| 1 | Driver safety: `HA-01` (a deleted empty file passes), `HA-02` (no guard against a destructive cleanup), `HA-03` (one git error stops all lanes), `HA-04` (red gate output overwritten), `HA-15` (git calls without a time limit) | all taken | `QUICK_WINS.md` A-1 to A-4 |
| 2 | Driver speed: `HA-05` (two gates per step), `HA-06` (package-only steps run all tests), `HA-07` (locks held while queuing for the gate slot), `HA-24` (waiting not logged, no reservation) | `HA-06`, `HA-07` as quick wins A-5, A-6. `HA-05`: the lead prefers "the session runs a quick gate, the driver the full one" over "the driver trusts the session's record" (area 1, `PR-02`): the independent check stays. `HA-24` with the shared stack lock (`PR-01`) | `QUICK_WINS.md`; runbook `SUP-3` (one gate), `SUP-4` (the shared lock) |
| 3 | What no gate sees: `HA-08` (a SharedContracts change is pushed without any consumer's gate; nothing compares the Server's OpenAPI file with SharedContracts' copy), `HA-10` (offline start), `HA-16` (`mypy` is switched off for `app.*`), `HA-17` (no proof on a clean checkout; CI is read by nobody), `HA-21` (no visual, accessibility or right-to-left check in a machine tier), `HA-22` (the Server's machine tier never meets PostgreSQL or a migration of a filled database), `HA-23` (no release build of the AndroidApp) | `HA-10` now (C-1). `HA-08` and `HA-22` before the feature work of area 7 starts, because that work is contract and Server changes. The rest in the nightly: clean-checkout build, `assembleRelease`, axe on the mocked pages | `SV1-B19` (PostgreSQL leg); runbook `SUP-6` |
| 4 | The nightly has run once (`HA-11`); the superproject's own guards run for nobody (`HA-19`); design 1.22.0 is not taken by PyApp and AndroidApp and no gate says so (`HA-18`) | the driver starts a nightly itself when none is younger than 26 h (A-8); the guards and the "n design versions behind" line go into the nightly | `QUICK_WINS.md` A-8; `SUP-6` |
| 5 | Date-first file names (`HA-09`): the pattern is hard-coded in the Kit's checker; changing only the regex silently switches the prompt scan off in six suites. 78 files and 5 set folders to rename, 2,095 references in 389 files, 14 rule blocks, 51 `INDEX.md` | Kit `0.4.0` first (a root pattern `date-first`, the prompt scan for both forms), then one script with a dry run and a mapping table, each repository flipped in one commit, superproject last, the driver stopped. The Kit is shared with the other project: one Kit release serves both | area 3; runbook `KIT-1`, `SUP-7`, `SUP-8` |
| 6 | Dead tooling (`HA-20`): `scripts/harness/` of PyApp and Server (two files of 199 and 197 KB), the test that pins them, their ruff exception blocks | archive by `git mv` to each suite's `archive/tooling/`, keep `reclaim_scratch.py` | queue lines `PY1-P11`, `SV1-P04` |
| 7 | No lane for the superproject (`HA-25`); two steps of one suite at once are not possible (size L) | a seventh lane `Super` with its own `gate.toml` (guards, hygiene, the driver's and gate's own tests): then the steps of this runbook that change the driver become queue lines instead of hand-started sessions. Parallel steps inside a suite: not taken, the gains of #2 are larger and cheaper | runbook `SUP-4` |

## What the tests do not see (short form of the reviewer's table)

| Suite | Machine tier | Not noticed today |
|---|---|---|
| PyApp | lint, format, hygiene, design audit, 1,717 tests offscreen | the app's start, types (`mypy` off), the packaged build, a real window, live sync, a migration of an old library on disk, visual regressions |
| Server | lint, format, hygiene, OpenAPI export, tests on SQLite | PostgreSQL, migrations of a filled database, two writers at once, the object store, OIDC |
| Dashboard | eslint, prettier, tsc, design audit, vitest, Playwright on mocks | the production build, real login and API, accessibility, bundle size |
| AndroidApp | design audit, lint, unit tests, debug build | device tests, the release build, database upgrades on a device, pictures |
| SharedContracts | contract checks, client drift, design, tests | its consumers, the Server's current export; **the schemas against what the Server really sends** (`SC-01`: seven of seven payload types fail their schema) |
| Workspace | hygiene, packages, links | the superproject's own files |

---

# 04 harness — raw findings (2026-12-24, reader `harness`)

## Read

Superproject at `eea2994`, PyApp `fea9084`, the other suites at the commits their gitlinks named that day.

- **In full:** `scripts/orchestrator/drive.py`, `nightly.py`, `repin.py`, `suites.py`, README, templates, `nightly_baseline.txt`; `scripts/gate/gate.py`, `gate_pytest.py`; the six `scripts/gate.toml`; `scripts/hygiene/repo_hygiene_check.py`; the seven `CONSUMED_HYGIENE.md`; `.claude/settings.json`; AndroidApp's two emulator scripts; Dashboard's `vite.config.ts` and `playwright.config.ts`; the Server and SharedContracts gate helpers.
- **In part:** `scripts/harness/README.md`, superproject `HYGIENE_DECISIONS.md` (first 140 lines), `tests/conftest.py` of PyApp and Server, each `QUEUE.md` (head, open lines), the CI workflows, PyApp `CLAUDE.md`, batch PY1-B29.
- **Results:** `gates.tsv` (96 runs), `costs.tsv`, `log.md`, `state.json`, the last gate output per suite, `nightly/summary.md`, PyApp `green_alone.jsonl`, the design-audit reports, six session results.
- **Run by me:** the hygiene check in the superproject (0 violations, 3 held); the three static guards of `scripts/harness/` (all pass, each under 0.5 s); a name/reference census; one scratch repository for HA-01. Scripts: `.tmp/audit-2026-12-24/harness/`.

**Not read or not done**
- The driver's and gate's own unit tests, `claude_double.py`, `scripts/layout/` beyond the docstrings, `run-all.mjs`, SharedContracts' and AndroidApp's test bodies, the suites' `HYGIENE_DECISIONS.md` text, `tests/test_repo_hygiene.py`, `scripts/startup_loop.py`, `commit_all.*`, Dashboard `live.log`.
- `drive.py dry-run` and `status` were **not run**. The code writes nothing itself, but `changed_paths` calls plain `git diff`, without `--no-optional-locks`, in trees where a session works. I read `state.json` and the queues instead.
- GitHub CI results: `gh` is not installed here.
- "covered by" was searched by keyword in the V1 checklists and all batch files for: pyinstaller, mypy, migration, vite build, assembleRelease, screenshot, accessibility, keystore, quarantine, clean checkout. Elsewhere it says "not searched".

## Findings

### HA-01 The driver does not see a deleted or added empty file
- place: scripts/orchestrator/drive.py:146 `paths = [e[2] for e in entries if len(e) == 3 and e[:2] != ["0", "0"]]`
- effect: the filter meant for line-ending phantoms also drops an empty file's deletion or staged addition (`git diff --numstat` gives `0 0`). An uncommitted deletion of an `__init__.py` passes check c, and the gate then judges a tree that is not the commit. Confirmed in a scratch repository: `git status` shows ` D empty.py`, `changed_paths` returns `[]`. 50 empty tracked files are exposed: PyApp 17, Workspace 13, AndroidApp 11, Server 9. The nightly uses the same function.
- change: add the paths of `git diff --name-only --diff-filter=ADT -z HEAD`; keep the filter for status M only. Add a test.
- size: S      priority: P1      confidence: high
- covered by: not searched

### HA-02 Nothing stops a destructive cleanup command
- place: .claude/settings.json `permissions.deny` (28 entries: 14 git patterns, each for Bash and PowerShell)
- effect: PYGP1-B18 ran `find -name "*.db*" -delete` with an unset variable: one tracked fixture and 15,489 ignored files gone (`.tmp/orchestrator/questions/PYGP1-B18.md`). Only the tracked, non-empty file was noticed. PYDM1-O01 asks the operator to put a copy of the real library at `.tmp/pydm1/rtl-09/library.db`: the same command would match it. Not denied today: `rm -rf`, `find … -delete`, `Remove-Item -Recurse`, `docker volume rm`, `compose down -v`, `docker system prune`, `git clean -xdf` and `-df` (the pattern is `-f*`), `git checkout .`, `git -C <x> reset --hard`, `git commit --amend`, plain `git push` (forbidden in prose only, `templates/unattended.txt`).
- change: (a) a PreToolUse hook in the settings the driver passes, refusing recursive deletes whose target is not a literal path under `.tmp/<slug>`, and any with an unset variable; (b) the missing patterns in a driver-only settings file, so that interactive sessions keep `git push`; (c) in `verify_files`, list tracked files deleted in `base..HEAD` outside `implementation/` in the log; today only `implementation` is diffed (drive.py:937).
- size: M      priority: P1      confidence: high
- covered by: not searched

### HA-03 One git error in the main loop ends the whole driver
- place: drive.py:650 `problems = self.lane_problems(suite)`, called from `run` (601); drive.py:1266-1275 catches `KeyboardInterrupt` only
- effect: `work()` guards a lane's thread, but `lane_problems`, `new_step`, `view()` and `take_inbox` run on the main thread. A momentary git failure in one suite, or a broken inbox file (`json.loads`, 1186), leaves `run`; `main` prints STOP and exits. Running sessions may go on, but nothing checks, pushes or starts until somebody runs `run` again. By reading; not provoked.
- change: catch per lane in `dispatch` and per file in `take_inbox`, log once, go on; stop only after the same error at N polls.
- size: S      priority: P1      confidence: high
- covered by: not searched

### HA-04 The output of a red driver gate is overwritten by the next green one
- place: drive.py:995 `path = self.cfg.scratch / "runs" / f"{name}.gate.txt"`
- effect: `gates.tsv` has 4 red runs; no `*.gate.txt` contains `GATE RED`. The causes survive only in log lines and session reports, and the log line gives a count, not the test.
- change: name the file with a time stamp, like the session's files; on red also copy `.tmp/gate/record.json`; put the red node ids into the log line.
- size: S      priority: P1      confidence: high
- covered by: not searched

### HA-05 Every gate runs twice; the second run found only flakes
- place: drive.py:925 `code, last = self.gate(suite, step["id"])` after the session's own green gate
- effect: 96 driver gates took 22,929 s (6.4 h) in about 30 h, PyApp 19,657 s of it. Four were red, all PyApp: PYGP1-B21, PYGP1-B19 and PYDM1-B51 on the 100 ms save test, PYDM1-B74 on the Qt teardown. Each cost a resumed session and at least one more gate; none was reported as a product fault.
- change: let `gate.py` record a content hash of the tested tree (sorted path + blob id, line endings normalized, `implementation/` hashed apart). When a green record's product hash equals HEAD's, the driver runs all steps except the long test step. A missing or different record: the full gate. The nightly stays the backstop. Today's record cannot be used: it names the parent `head` and `changed_paths` as a count (gate.py:698-699).
- size: M      priority: P1      confidence: high (numbers), medium (design)
- covered by: not searched

### HA-06 Steps that change only package files run the whole PyApp test set
- place: PlantLibrary_PyApp/scripts/gate.toml, step `pytest`, `paths = ["tests"]`; gate.py has no selection by path
- effect: the plan acts PY1-P01, -P02 and -P03 cost 548 + 619 + 417 s in the driver's gate alone. PYDM1-B51 changed package files only and still met flaky reds in several gates and two questions to the operator.
- change: an optional key per step, e.g. `skip_if_only = ["implementation/**"]`, with a small step that keeps `tests/test_batch_package_contract.py` and the hygiene tests. This is not the old `regression_scope.py`: one fixed rule, no import graph.
- size: S      priority: P1      confidence: high
- covered by: not searched

### HA-07 A step keeps STACK and EMULATOR while it queues for the driver's single gate slot
- place: drive.py:501 `self.gates = threading.Lock()`; 981; locks released only in `work()`'s `finally` (764)
- effect: a 30 to 70 s gate waits behind PyApp's 8 to 15 minute one with its locks held. Session end to step done: AN1-B16 12.7 min (its gate: 26 s), WD1-B18 11.9 min (70 s), ADM1-B45 9.7 min (28 s), WD1-B17.2 9.5 min (74 s). STACK was held 23.3 h of about 30 h, so this delays the other lanes.
- change: let short suites' gates run beside PyApp's (two slots, PyApp never twice), and release the locks when the session has ended green, except the Server's STACK (`KEEPS`). A resume after a red check must take them again.
- size: S      priority: P1      confidence: high
- covered by: not searched

### HA-08 A SharedContracts change is pushed without any consumer's gate
- place: PlantLibrary_Dashboard/vite.config.ts `allow: [… "../PlantLibrary_SharedContracts/generated/typescript"]`; PlantLibrary_AndroidApp/settings.gradle.kts `includeBuild("../PlantLibrary_SharedContracts/generated/kotlin")`; PyApp `app/services/plan_catalogue.py:22`
- effect: the clients read the sibling's working tree, not a pinned version. A contract step turns green on its own gate, and a break shows at each client's next step, where it looks like that step's fault. No gate step compares the Server's `openapi/plantlibrary.openapi.yaml` with SharedContracts' copy: the Server compares with its own app, SharedContracts its clients with its own snapshot. `check_contract_version_drift.py` in the Workspace is report-only and reads prose. I did not compare the two YAML files.
- change: a SharedContracts gate step that compares the two YAML files, known differences listed; after a SharedContracts step that touches `generated/` or `sync-contracts/`, the driver runs Dashboard `tsc` + `vitest`, AndroidApp `unit-tests` and PyApp's client tests.
- size: M      priority: P1      confidence: high
- covered by: not searched

### HA-09 Date-first names need a kit release; changing only the pattern switches a check off
- place: scripts/hygiene/repo_hygiene_check.py:93-114 (hard-coded, with an assertion), :695 `if not (basename.startswith("PROMPT_") or basename.startswith("PROMPTS_"))`
- effect: with `2026-…_PROMPT_x.md` the proof-surface scan finds no prompt file. In the six suites the pin's floor is 0, so it would pass silently; only the superproject (floor 1) would turn red.
- change: kit 0.4.0 with a third root pattern `date-first`; see "The date-first rule" below.
- size: M      priority: P1      confidence: high
- covered by: not searched

### HA-10 The offline startup smoke is required of every batch and run by no gate step
- place: PlantLibrary_PyApp/CLAUDE.md, Batch packages: "No gate step runs it."
- effect: it depends on the session's word. In PYDM1-B74 its first run crashed (access violation, exit 139) under a green gate.
- change: a command step: offscreen, own app data, `main.py --offline`, ends itself, exit 0. `scripts/startup_loop.py` may already do most of it (not read).
- size: S      priority: P1      confidence: high
- covered by: not searched

### HA-11 The nightly has run once; every real-tier claim rests on that night
- place: .tmp/orchestrator/nightly/ (one folder, `2026-12-23_002218`)
- effect: no log line and no summary for the night of the 24th, not even SKIPPED. Not proven regularly: real Postgres, migrations, device tests, the stack legs, and the production web build. The Dashboard's `live-build` step was not among the steps of that night. `nightly_baseline.txt` still lists three reds under WGP1-P02, done since 2026-12-23.
- change: the operator registers the task (`drive.py nightly --task`); until then the driver starts a nightly itself when none ended in 24 h. Then clean the baseline list.
- size: S      priority: P1      confidence: high
- covered by: known operator act (memory: "registers the nightly task"); the driver-side fallback: not searched

### HA-12 After PY1-B29 a new flake: many tests over 60 s at the same moment
- place: PlantLibrary_PyApp/.tmp/gate/green_alone.jsonl; gate.toml `test_timeout = 60`, `processes = 8`
- effect: PY1-B29 worked for its two causes. Before it, 88 green-alone entries: 61 Qt teardown, 17 save test, 5 native crash, 4 time limit, 1 other. After it, 11, all "over its time limit 0:01:00", in two runs (10:27 and 11:00 local on 2026-12-24; the first is the driver's 689 s gate for PYDM1-B66). Unrelated tests stopping together points to a stall of machine or disk. Cause not established.
- change: when more than three files pass the limit at once, log CPU, disk queue and the other gate's processes; raise the limit to 180 s for tests beside others and keep 60 s for the rerun alone.
- size: S      priority: P2      confidence: medium
- covered by: not searched

### HA-13 A running session did not survive the driver, against the README
- place: scripts/orchestrator/README.md "running sessions go on"; drive.py:832; log 2026-12-24 14:25:15 `PY1-B28 was cut off`
- effect: PY1-B28 started 13:45; at the driver's restart its process was gone, its result file empty, its cost cell blank. Up to 40 minutes of a session were cut. Cause unknown (reboot, closed parent, kill). One candidate: the process is started without `CREATE_BREAKAWAY_FROM_JOB`, so a job around the driver would take it down. Also, between `Popen` (824) and `save` (837) a crash leaves a session no state names, and recovery would resume the same session beside it.
- change: look at the event log for 14:25; add the breakaway flag with a fallback; write "launching" with the run name to the state before `Popen`, and on recovery look for a live `claude` with that session id.
- size: S      priority: P2      confidence: medium (the cut is recorded; its cause is a guess)
- covered by: not searched

### HA-14 `ack` on a failed step that has commits does not start it anew
- place: drive.py:1200-1204 with 709-710 `push them first`
- effect: `ack` drops the step; the next start finds commits that are not on the remote and `unpushed` is not HEAD, so the lane stands until somebody pushes unchecked work by hand. The README promises "starts it anew".
- change: on `ack` keep the failed step's `base` and carry it into the new step; treat those commits as the lane's own.
- size: S      priority: P2      confidence: high (by reading)
- covered by: not searched

### HA-15 Git network calls have no time limit and can open a sign-in window
- place: drive.py:108-118 `git_run` (no `timeout`, no `GCM_INTERACTIVE`/`GIT_TERMINAL_PROMPT`); called on the main thread at 702
- effect: an expired credential or a hanging connection blocks the loop for all lanes at night, without a log line. A lane with a standing problem is also fetched again at each 20 s poll.
- change: `timeout=120` for fetch and push, `GIT_TERMINAL_PROMPT=0`, `GCM_INTERACTIVE=never`; a fetch at most every five minutes per lane.
- size: S      priority: P2      confidence: medium (not provoked)
- covered by: not searched

### HA-16 `mypy` cannot report anything for the PyApp's code
- place: PlantLibrary_PyApp/pyproject.toml:77-79 `module = "app.*"` / `ignore_errors = true`
- effect: `CLAUDE.md` says "`mypy .` must not add new errors" and CI runs `mypy app/`; both are empty for `app/`. Sessions report "mypy: pass" as proof.
- change: remove the override and put mypy into the gate with `finding`/`known` (the file mentions 344 old errors): a list that can only shrink.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### HA-17 No proof runs on a clean checkout, and nobody reads CI
- place: gate.py `gate(Path.cwd(), …)`; drive.py:141-148 (ignored files are not listed)
- effect: a needed file that git ignores passes session gate, driver gate and nightly, all in the same tree, and is missing for everyone else. GitHub CI would notice, but the driver never asks for its result. PyApp's CI uses Python 3.12, the gate 3.14. PYDM1-B51's session reported ruff 0.17.6 in `.venv` against 0.15.20 in the gate.
- change: once a night, build and test from `git archive` or a throwaway clone of each pinned commit, siblings beside it; pin ruff in `pyproject.toml`; add the CI state per suite to `status`.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### HA-18 Design 1.22.0 has no re-pin or batch for PyApp and AndroidApp
- place: SharedContracts `QUEUE.md` SC1-B23 (1.22.0, done); design-audit reports: Dashboard 1.22.0, PyApp and AndroidApp 1.21.0, all "green"
- effect: the pin check looks at the client's own pin, so a lag is invisible to every gate. No open line in the two queues names it. A `-R` line would be refused if the step changes component files, as its text says (C-06 to C-08).
- change: a nightly line "client X is n design versions behind"; plan acts for the two clients.
- size: S      priority: P2      confidence: medium (I read the queues, not the packages)
- covered by: not searched beyond the queues

### HA-19 The superproject's static guards are run by nobody automatically
- place: scripts/harness/README.md "Which check after which edit"; no caller in gate, driver or nightly except the Workspace's `gate_packages.py`, for its own packages
- effect: skill mirrors, the Codex freeze and the superproject's own hygiene check depend on somebody remembering. All pass today.
- change: run the three guards and the superproject's hygiene check at the start of `nightly` and before `commit_gitlink`; together about one second.
- size: S      priority: P2      confidence: high
- covered by: not searched

### HA-20 Dead and duplicate tooling
- place: PyApp and Server `scripts/harness/`: `regression_scope.py` (199 and 197 KB), `run_chunks.py`, `run_validation.py`, `scope_cap.py`, `duration_history.json`
- effect: read and searched by sessions; `tests/acceptance/test_harness_port.py` still pins the dead files; two long blocks of ruff exceptions exist for them.
- change: one row per suite: remove these files, that test and the `pyproject.toml` blocks; keep `reclaim_scratch.py` (the `scratch-gate` skill runs it). Also to archive: `scripts/harness/migrate_checklist_schema.py` (closed); the `move` half of `scripts/layout/` once no old `STATE.md` is left (`views` is in use). To judge: Workspace `commit_all.*`, `update_shared_contracts.*`, `bootstrap_all.*` (documentation still names them; not read), and `check-token-drift.mjs` / `check_token_drift.py`, which seem to overlap with the design audit's drift check (not compared). I found no `run_next_batch.py` in the scripts folders.
- size: M      priority: P2      confidence: high for the first group, low for the "to judge" group
- covered by: not found as an open row in PyApp's queue; both suites' texts say "until a row retires it"

### HA-21 Visual, accessibility and right-to-left regressions reach no machine gate
- place: Dashboard `e2e/live/dv-a11y.spec.ts`, `garden-plan-a11y.spec.ts` (stack only); a search for screenshot baselines and accessibility libraries in the four suites
- effect: Dashboard has axe checks in the live tier only; for PyApp and AndroidApp the search found none. No screenshot baselines found in Dashboard or AndroidApp; PyApp has pixel assertions in single tests. No right-to-left test found. No size or speed budget in Dashboard's machine tier.
- change: first the cheap one: axe on the mocked smoke pages in `e2e-mocked`. Baselines only after the design migration has closed.
- size: M      priority: P2      confidence: medium (keyword search)
- covered by: manual walkthrough rows exist (PY-V1-DV-06, -13; AN-V1-QA-01 done); no automated check found

### HA-22 The Server's machine tier never meets Postgres or a migration
- place: PlantLibrary_Server/tests/conftest.py `create_engine("sqlite://", …)`, `Base.metadata.create_all(engine)`
- effect: a broken migration or a Postgres-only fault passes the gate and the push. The real step `migration-drift` compares migrations from empty with the models; an upgrade of a filled older database is in no step.
- change: name `migration-drift` for each batch that touches `app/db/`; add a stack test that upgrades a filled database from the previous release's revision.
- size: M      priority: P2      confidence: high
- covered by: nothing found

### HA-23 AndroidApp and the Vitest steps: debug build only, no rerun, no quarantine
- place: PlantLibrary_AndroidApp/scripts/gate.toml (`lintDebug`, `testDebugUnitTest`, `:app:assembleDebug`); gate.py runs reruns and quarantine for `kind = "pytest"` only
- effect: a fault in the release build shows only at the release. One flaky Vitest or Gradle test turns the whole step red with no way to list it. No driver gate of these suites has been red yet (0 of 50).
- change: `:app:assembleRelease` in the nightly (the build file says it works unsigned). Leave rerun and quarantine until a flake appears.
- size: S      priority: P2      confidence: high
- covered by: nothing found for assembleRelease

### HA-24 Waiting for locks is not recorded, and a many-lock step gets no reservation
- place: drive.py:641-643 logs only a resumed step; 647-653 a new step waits silently; 564-575 `take` is all or nothing
- effect: no starvation so far. Logged waits: SY1-B09 15 min (three locks), ADM1-B23 24 min. The longest gap before a STACK step was 102 min (WD1-B20). Gaps before STACK steps add up to about 6.5 h for Dashboard and 4.5 h for AndroidApp; this is an upper bound, since it is computed from idle time. SY1-B04 needs all four locks at one moment and can be overtaken without end while other lanes have work.
- change: log the first refusal and the wait in minutes; after 60 min of waiting give the oldest waiting line a reservation, so that no other line takes its locks.
- size: S      priority: P2      confidence: medium
- covered by: not searched

### HA-25 The superproject has no lane
- place: drive.py:249-252 `suites()` reads `.gitmodules`; suites.py:116
- effect: superproject work becomes an operator line (WD1-O01, AN1-O01), and any commit there that does not begin with `drive: ` stops the push of `master` (1118-1122).
- change: a seventh lane with its own `gate.toml` (guards, hygiene, tooling tests) and queue, without a gitlink act.
- size: M      priority: P3      confidence: high
- covered by: not searched

## Gate steps and what they miss

Seconds are the driver's own runs in `gates.tsv` (min / median / max, count) and the last green output.

| Suite | Seconds | Longest step | Machine tier | Real tier | Not noticed by the machine tier |
|---|---|---|---|---|---|
| PyApp | 298 / 538 / 936 (36) | pytest 455 of 457 | ruff-check, ruff-format (162 known), hygiene, design-audit, pytest | stack, real-window | offline start, types, packaged build (PY-V1-REL-01), real window, live sync |
| Server | 28 / 33 / 38 (2) | pytest 34 of 38 | ruff-check, ruff-format (15 known), hygiene, openapi, pytest | stack, compose, migration-drift | Postgres, migrations, OIDC, MinIO |
| Dashboard | 66 / 73 / 167 (26) | vitest 30, e2e-mocked 30 of 74 | eslint, prettier (68 known), tsc, design-audit, hygiene, vitest, e2e-mocked | live, live-build, data-live | production build, real login and API, accessibility, bundle size |
| AndroidApp | 23 / 30 / 96 (24) | unit-tests 11 of 27 | design-audit, hygiene, lint, unit-tests, assemble | instrumented, stack | device tests, release build, database upgrades on a device |
| SharedContracts | 18 / 25 / 37 (4) | client-drift 13 of 18 | contracts, client-drift, design, hygiene, pytest | none | consumers, the Server's current export, Gallery pictures |
| Workspace | 2 / 3 / 5 (4) | links 1.6 of 2.3 | hygiene, packages, links (15 known) | none | the superproject's own files |

PyApp, Server, Dashboard and SharedContracts pin themselves to the 16 performance threads. PyApp's settings record 351 s at 8 processes on 2026-12-22; the median is now 538 s with more tests, reruns and other work on the machine.

**Quarantine:** four PyApp lines today, not 24: `tests/test_phase13_enriched_wizard.py` three (owners PY-DM-ADD-03, PY-DM-ADD-01 twice) and `tests/gui/test_other_views.py::test_ov09_…` one (PY-DM-SWEEP-01). The list dates from `b9a4c9e` (2026-12-22); it stood at 9 during most of 2026-12-23. Server and SharedContracts: empty.

## The date-first rule

**What the checker enforces today**
- Standard root: `^(PROPOSAL|PROMPT|PROMPTS|PLAN|EVIDENCE|AUDIT|REGISTER|MATRIX|SNAPSHOT|HANDOVER|FINDING)_.+_\d{4}-\d{2}-\d{2}\.md$`, enum extended by `enum-add`. Root with `date-anywhere`: `^(HANDOVER|FINDING)_.*\d{4}-\d{2}-\d{2}.*\.md$`. Set folder: the standard form without `.md`.
- Only direct children of the roots in `CONSUMED_HYGIENE.md` are judged. `INDEX.md`, `README.md`, exempt names, exempt trees and held names are left out. Each file name must occur somewhere in its root's `INDEX.md`. The "Renamed" table is a convention; no code reads it. The date is not compared with git.
- The per-root pattern is configurable, but only between these two values. All eight copies I compared (kit 0.3.0 and the seven repositories) are byte-identical.

**Files affected** (tracked files; references in tracked text files)

| Repository | Files to rename | Set folders | Files with references | References | Held |
|---|---|---|---|---|---|
| superproject | 52 | 0 | 62 | 1102 | 3 |
| PyApp | 4 | 0 | 61 | 173 | 0 in roots |
| Server | 5 | 0 | 32 | 141 | 0 |
| SharedContracts | 1 | 0 | 44 | 116 | 0 |
| Dashboard | 7 | 0 | 77 | 211 | 0 |
| AndroidApp | 1 | 0 | 46 | 125 | 0 in roots |
| Workspace | 8 (one outside the roots) | 5 (81 files) | 67 | 227 | 15, several in roots |
| **Sum** | **78** | **5** | **389** | **2095** | |

All 83 names are distinct, so one global table is safe. Another 275 references already point to names that no longer exist: leave them.

**What changes together**
1. **Kit 0.4.0**, in the kit's own repository (read-only from here): root pattern `date-first` = `^\d{4}-\d{2}-\d{2}_(TYPE)_.+\.md$`, also for handovers and set folders; line 695 finds prompts in both forms; line 94's assertion, `_pattern_hint`, the self-test's planted names (1021-1049), `KIT_SPEC.md`, the rule block, templates and tests.
2. Per repository, by the installer: the checker, the pin, the rule block in `CLAUDE.md` and `AGENTS.md` (14 files). The block is outside the Codex freeze.
3. The rule text in 51 `INDEX.md` files; three `Design_Migration_V1/README.md`, Dashboard's `CONTEXT_INDEX.md`, Workspace's `13d_…AMENDMENT.md`.
4. `scripts/orchestrator/drive.py:57` `QUESTIONS_PAGE`, in the superproject's rename commit, with no driver running.
5. Workspace `scripts/check_markdown_links_baseline.txt` (strict: a moved target or line is red).

**Leave alone:** `.codex/**` (frozen); PyApp's `regression_scope.py` (digest pinned); the `design/` copies of `manifest.json`, `gallery/index.html` and `planner.css` (synced from SharedContracts: a change there is a design version); `HYGIENE_DECISIONS.md` (append-only); exempt trees; journals, decisions, validation evidence and closed registers. Old names there resolve through the "Renamed" tables.

**One script, `rename_date_first.py`**
- Inputs: the superproject's path; the checker's own `load_pin` and `load_record`; a list of files not to edit. Default is a dry run; `--write --repo <name>` changes one repository.
- Output of the dry run: `mapping.tsv` (repository, old path, new path, class: rename / held / outside), `references.tsv` (file, line, old, new, class: edit / leave), a count per repository. It stops on a name collision, a dirty tree or a running driver.
- Write: `git mv`, references replaced by exact name over the **global** mapping with each file's own line endings, `INDEX.md` lines, a "Renamed" table, the pattern cell `date-first`, one decision entry. Then the hygiene check; a red leaves the commit undone.
- Held names stay as they are: the checker skips the pattern for them. Each moves later by its own `release`.
- Order: `drive.py pause` and all lanes idle → kit 0.4.0 → in each repository a commit "re-pin to 0.4.0", which changes no verdict because its roots still say `standard` → the rename commit, suites first (SharedContracts, Server, clients, Workspace), superproject last with the gitlinks → driver on. So no checker has to accept both forms in one root: each repository flips in one commit.
- References across repositories are stale between the first and the last commit; no gate but the Workspace's link check notices.

## Queue grammar

`implementation/QUEUE.md`; every line starting with `|` is parsed, so any other table in the file breaks the lane.

    | status | id | kind | model | effort | locks | requires | note |

- **status** `todo` · `done <sha>` (exactly two words, the driver's) · `skip`. A line that requires a skipped line can never start.
- **id** `^([A-Z][A-Z0-9]*)-([BPRO])(\d+[a-z]?)(\.\d+)?$` (suites.py:36). Letter by kind: batch B, plan P, repin R, operator O. `.2` runs the same batch again. Unique over all queues.
- **prefix** must be a key of the suite's `gate.toml [records]`: PyApp PY1 PYDM1 PYGP1 · Server SV1 SVGP1 · SharedContracts SC1 SCGP1 · Dashboard WD1 WDM1 WGP1 · AndroidApp AN1 ADM1 · Workspace SY1 SDA.
- **model, effort** batch and plan: `opus|sonnet|fable` and `high|xhigh|max`; repin and operator: `-` and `-`.
- **locks** `-` or names of `STACK EMULATOR DESKTOP SCREEN`, separated by comma or blank.
- **requires** `-` or ids of any suite: a queue line (met when done), a batch without a line (all its rows done), or a row id (done).
- **note** no `|`; required for plan, repin and operator. A plan's note is its prompt. A repin's note begins with the design version.

Examples:

    | todo | PY1-P04 | plan | opus | high | - | - | Amend System_V1_Implementation: … |
    | todo | WD1-B24 | batch | opus | high | STACK | WD1-P02, SC1-B24 | |
    | todo | AN1-O03 | operator | - | - | - | AN1-B10 | what the operator does, then ack |
    | todo | WDM1-R01 | repin | - | - | - | - | 1.23.0 the reason |

- **A batch line starts only** if its batch exists (`batches/<KEY>.md` or `## Batch <KEY>` in `BATCH_PLAN.md`), not all rows are done, and not all open rows are gated or deferred.
- **A plan act** must leave a parsing queue and a line for each new batch file, in the same step; the batch file must have the readable form (`batch_file_problems`); and it may add no line of its suite that can never start (`dead_ends`).
- **dry-run** reads the queues, packages and state, shows per lane what would start, why others wait, branch/tree/ahead/behind without a fetch, and the lines that can never start.
- **Superproject step:** no lane (HA-25). Today: an operator line, or a Workspace line whose session also commits in the superproject; that commit then holds the push of `master` until somebody pushes it.
- **Two steps of one suite at once:** not possible. The state holds one `step` per suite, the push and gitlink logic knows one `main`, the gate locks per folder, and the suites find each other as `../PlantLibrary_SharedContracts`. It would take a full worktree set per step, a merge act with a second gate, and per-worktree state: size L. HA-05 to HA-07 gain more for less.

## Quick wins

| Finding | Files | Done when |
|---|---|---|
| HA-01 | drive.py `changed_paths`, test_drive.py | a deleted empty file is listed; a CRLF phantom is not |
| HA-04 | drive.py `gate` | a red run followed by a green one leaves two files; the log names the red test |
| HA-03 | drive.py `dispatch`, `take_inbox` | a failing git in one suite leaves the other lanes running |
| HA-07 | drive.py `gate`, `work` | a Dashboard gate runs beside PyApp's; STACK is free once the session is green |
| HA-06 | gate.py, PyApp gate.toml | a commit touching only `implementation/` gates in under a minute |
| HA-10 | PyApp gate.toml, one script | the gate is red when `main.py --offline` crashes |
| HA-11 | operator, or nightly.py | a summary younger than 24 h exists each morning |

## Notes for the lead

- `drive.py` edits need the driver stopped: a running one keeps its old code, and the next `run` takes the new one.
- State at 14:32: PY1-B28 runs again and holds STACK; ADM1-B23.2 is answered and waits for EMULATOR and STACK.
- What `regression_scope.py` cost when it was dropped is not measured anywhere I read.
- Session costs are cumulative per session, as the README says (PYGP1-B21: 6.66, 7.30, 8.20, 8.59 USD); a cut run writes an empty cost cell.
- `state.json` is replaced atomically but not flushed to disk; after a power cut an empty file would stop the driver at start. Low probability, one-line fix.
- The gate is sound where I read it closely: a process per test file, strict quarantine, job objects against orphans, a check that the tree did not change, one gate per suite.
