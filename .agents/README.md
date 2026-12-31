# Agent Skill Bridge — PlantLibrary superproject

This repository keeps its Claude skill sources under `../.claude/skills` and
agent definitions under `../.claude/agents`; the Codex runtime copies under
`../.codex/` are frozen. This file is PlantLibrary's own bridge record:
what is frozen, what is Claude-only and why, and where each skill comes from.
Rewritten at step `B1-1` of the master rework program
(`docs/archive/2026-10_master-rework/2026-10-13_PROMPTS_master-rework-runbook.md` §3.3) on 2026-10-13.

**Codex is frozen since 2026-10-13** (`D-2026-10-13-03`, step `B7-2`, on
`Q-G-09` (a)): `.codex/**` and `AGENTS.md` outside its installer-owned marker
blocks are kept, never deleted, and are not edited or mirrored. A skill or
agent changed or added since then lives under `.claude/` only. The freeze is
block-aware: the `repo-hygiene` block (and, from `B5`, the `design-kit`
block) of `AGENTS.md` stays live, written by its installer, and the hygiene
checker keeps it equal to `CLAUDE.md`'s; the four Kit skill folders under
`.codex/skills/` are the Design Template Kit's and exempt. Each suite is
frozen by its own decision entry (`D-2026-10-13-02` in PyApp, AndroidApp,
Dashboard and Server; `D-2026-10-13-03` in Workspace and SharedContracts).

**To unfreeze** codex in a repository: a later decision entry there;
re-mirror `.claude/**` (and `CLAUDE.md`'s text outside the blocks into
`AGENTS.md`) for every change since its freeze commit; remove the
`AGENTS.md` banner; flip the `frozen` statuses below back to `mirrored`; set
the repository's `FROZEN_AT` row in `scripts/harness/check_harness_parity.py`
to `None` and drop its pins; for the superproject, make
`--with-codex-compare` the default again.

Run `python -B scripts/harness/check_harness_parity.py` after any edit to a
skill, an agent definition, this file, `.codex/**` or `AGENTS.md`; the
`harness-upkeep` skill names which check follows which edit. It checks the
Codex freeze in all seven repositories, that every `.claude/skills/*` folder
of this repository is a frozen row of the bridge table or a row of the
Claude-only table below, that no suite holds a copy of a skill or agent of
this repository, and the commit rule of `run-batch`. Exits nonzero on any
drift; nothing runs it automatically.

**One home.** Since step `SUP-2` of the master runbook (2026-12-24, audit
SK-09, FO-04) the skills and agents live here only. A session in a suite is
started with `--add-dir` on this repository: the driver does it, by hand it is
`claude --add-dir ..` from the suite's folder. Retired ones are in
`../docs/archive/skills/`, mapped in `../docs/archive/RENAMED.md`.

## Codex bridge (frozen)

| Skill | Claude source | Codex runtime path | Status |
| --- | --- | --- | --- |
| `plan-batch` | `../.claude/skills/plan-batch` | `../.codex/skills/plan-batch` | frozen (2026-10-13, D-2026-10-13-03) at 1.4.0; the Claude copy is 2.0.0-pl since P-2 (2026-12-22) |
| `run-batch` | `../.claude/skills/run-batch` | `../.codex/skills/run-batch` | frozen (2026-10-13, D-2026-10-13-03); the Claude copy is 2.0.0-pl since P-2 (2026-12-22) |
| `real-stack-testing` | `../.claude/skills/real-stack-testing` | `../.codex/skills/real-stack-testing` | frozen (2026-10-13, D-2026-10-13-03); the Claude copy's item 7 changed at B1-1 and P-2, its handoff section went at P-2 |
| `validate-real-stack` | retired: `../docs/archive/skills/validate-real-stack` | `../.codex/skills/validate-real-stack` | frozen (2026-10-13, D-2026-10-13-03); not used since P-2 (Q-C2-819 (a)), archived at SUP-2 |
| `test-driven-development` | `../.claude/skills/test-driven-development` | `../.codex/skills/test-driven-development` | frozen (2026-10-13, D-2026-10-13-03); the Claude copy was re-based on the Conductor's OP-SK-A text at B1-1 |
| `systematic-debugging` | `../.claude/skills/systematic-debugging` | `../.codex/skills/systematic-debugging` | frozen (2026-10-13, D-2026-10-13-03); the Claude copy was re-based on the Conductor's OP-SK-A text at B1-1 |
| `android-validation` | `../.claude/skills/android-validation` | `../.codex/skills/android-validation` | frozen (2026-10-13, D-2026-10-13-03) |
| `design-adoption` | retired: `../docs/archive/skills/design-adoption` | `../.codex/skills/design-adoption` | frozen (2026-10-13, D-2026-10-13-03); retired 2026-10-13 at `B5-7` for `design-gate` (Q-G-07 (a)), its pointer archived at SUP-2; the Codex copy keeps the frozen text |
| `gui-validation` | `../.claude/skills/gui-validation` | `../.codex/skills/gui-validation` | frozen (2026-10-13, D-2026-10-13-03) |
| `sync-contracts` | `../.claude/skills/sync-contracts` | `../.codex/skills/sync-contracts` | frozen (2026-10-13, D-2026-10-13-03) |
| `ui-ux-pro-max` | `../.claude/skills/ui-ux-pro-max` | `../.codex/skills/ui-ux-pro-max` | frozen (2026-10-13, D-2026-10-13-03); superproject only (the Kit wizard's fallback root, RC-A1-24) |
| `verify-stack` | `../.claude/skills/verify-stack` | `../.codex/skills/verify-stack` | frozen (2026-10-13, D-2026-10-13-03) |
| `webapp-testing` | `../.claude/skills/webapp-testing` | `../.codex/skills/webapp-testing` | frozen (2026-10-13, D-2026-10-13-03) |

## Agent roster

| Agent | Claude definition | Codex definition | Model (Claude / Codex) |
| --- | --- | --- | --- |
| `batch-closeout-reviewer` | `../.claude/agents/batch-closeout-reviewer.md` | `../.codex/agents/batch-closeout-reviewer.toml` | `opus` high, maxTurns 30 / `gpt-5.6-terra` high (frozen) |
| `batch-plan-auditor` | `../.claude/agents/batch-plan-auditor.md` | `../.codex/agents/batch-plan-auditor.toml` | `sonnet` high, maxTurns 24 / `gpt-5.6-terra` medium (frozen) |
| `real-stack-validator` | retired: `../docs/archive/skills/real-stack-validator.md` | `../.codex/agents/real-stack-validator.toml` | `sonnet` low, maxTurns 16 / `gpt-5.6-terra` low (frozen) |
| `gui-reviewer` | `../.claude/agents/gui-reviewer.md` | none (added after the freeze) | `opus` high, maxTurns 150 / none |

`gui-reviewer` is this repository's own, added at `SUP-5` (2026-12-24, audit
SK-24): it looks at capture sets, for `run-batch` §6 and for the nightly. The
three others are the Conductor's (`Orchestrator_System` @
`2e7adb3`, RC-A1-04…06), adopted at B1-1. Since step `P-2` (2026-12-22) the
reviewer runs once, before the gate, for a product-source diff only; the
validator, not used since then (`Q-C2-819` (a)), was archived at `SUP-2`. The
two of them in use preload `real-stack-testing` (both) and `plan-batch` (the auditor), so those
skills and the agents change in one commit. A session's foreground commands
may take up to 3,600,000 ms; `../.claude/settings.json` sets
`BASH_MAX_TIMEOUT_MS` to match. The Conductor's `v5-section-reader` is not
taken: it reads the Conductor's v5 proposal, and no PlantLibrary package has
a Section-Mapped authority document (RC-A1-07).

## In the suites

No suite holds a copy of anything above: `scripts/layout/skills_home.py`
removed the byte-equal ones at step `SUP-2`, each against the blob this
repository had held, and the parity check fails on a new one. A suite's own
skills stay in its `.claude/skills/`: the Design Kit's four (`design-gate`,
`design-audit`, `gallery-governance`, `impeccable`) in the three clients and
`scratch-gate` in PyApp and Server. The clients' `.agents/skills/` and
`.github/skills/` copies went with them (no tool in use reads them); both
names are in each client's `design/conformance/frozen_runtimes.txt`, so the
Kit neither compares nor writes them again.

## Claude-only skills

Skills added under `.claude/skills/` after the 2026-10-13 freeze; no Codex
copy. The bridged skills whose Claude copy changed after the freeze are
marked in the bridge table above; their Codex copies keep the frozen text.

| Skill | Claude source | Source @ pin, licence | Added at |
| --- | --- | --- | --- |
| `harness-upkeep` | `../.claude/skills/harness-upkeep` | the Conductor's operator skill `harness-upkeep` 0.1.0 (`Orchestrator_System` @ `2e7adb3`), rewritten for this repository's checks as 0.1.0-pl (RC-A1-12); original, no third-party licence | B1-1 |
| `code-quality-review` | `../.claude/skills/code-quality-review` | the Conductor's (`Orchestrator_System` @ `2e7adb3`, OP-SK-A); its reference adapted from wshobson/agents @ `156b7a5`; MIT (`LICENSE`). Adapted (RC-A1-15): Python suites only, deliverable root parameterised to `hygiene/CONSUMED_HYGIENE.md`, Conductor settings, dependency and loop terms dropped; operator session only; local edit 2026-10-14: default root `docs/audits/` (B3-6.1, Q-B3-11 (a)) | B1-3 |
| `security-audit` | `../.claude/skills/security-audit` | the Conductor's (`Orchestrator_System` @ `2e7adb3`, OP-SK-A); `references/` adapted from trailofbits/skills @ `82fe822`; CC-BY-SA-4.0 (`NOTICE`, the PlantLibrary changes listed there); `SKILL.md` original. Adapted (RC-A1-15): deliverable root parameterised, scratch outside the tree, no executable PoC, Kotlin/TS via the generic references; operator session only; local edit 2026-10-14: default root `docs/audits/` (B3-6.1, Q-B3-11 (a)) | B1-3 |
| `pathfinder` | `../.claude/skills/pathfinder` | the Conductor's (`Orchestrator_System` @ `2e7adb3`, OP-SK-A), adapted from thedotmack/claude-mem @ `039c616`; Apache-2.0 (`LICENSE`, `NOTICE`, the PlantLibrary modifications listed there). Adapted (RC-A1-15): read exclusions and deliverable root are this repository's; operator session only; local edit 2026-10-14: default root `docs/audits/` (B3-6.1, Q-B3-11 (a)) | B1-3 |
| `scratch-gate` | `PlantLibrary_PyApp/.claude/skills/scratch-gate`, `PlantLibrary_Server/.claude/skills/scratch-gate` (suite copies; none in this repository, which has no reclaim script and no `.tmp/` ignore) | the Conductor's operator skill `scratch-gate` 0.1.0 (`Orchestrator_System` @ `2e7adb3`), adapted as 0.1.0-pl (RC-A1-13, RC-A2-24): PyApp's `7ad02b1` `reclaim_scratch.py` port (no sweep, no lock); Server's copy stops at its step 0 until the Server harness port (`Q-A2-01` (a)); original, no third-party licence; operator session only | B7-3 |

Declined at B1-3: `dependency-audit` (the Conductor's, Trail of Bits-derived, CC-BY-SA-4.0) is not installed - deferred until Gradle coverage is decided (`Q-A1-02` (a), RC-A1-16): it cannot read PlantLibrary_AndroidApp's Gradle dependencies, and its GitHub route sends the `gh` token to `api.github.com`.

## Provenance of the bridged skills

| Skill | Claude source | Source @ pin, licence |
| --- | --- | --- |
| `plan-batch` | `../.claude/skills/plan-batch` | the Conductor's 1.5.1 (`Orchestrator_System` @ `2e7adb3`) until P-2; since then 2.0.0-pl, rewritten from this repository's text after PhotoViewer's 2.0.0-pv (`Q-C2-816` … `-825`); original |
| `run-batch` | `../.claude/skills/run-batch` | the Conductor's text before its one-command closeout (`e21e7f0`) until P-2; since then 2.0.0-pl, ported from PhotoViewer's 2.0.0-pv (`Q-C2-817`, `-819`, `-820`, `-822` … `-825`); original |
| `real-stack-testing` | `../.claude/skills/real-stack-testing` | the Conductor's, item 7 adapted (RC-A1-03, P-2); original |
| `validate-real-stack` | `../docs/archive/skills/validate-real-stack` | the Conductor's (RC-A1-27), with a history line since P-2; original |
| `test-driven-development` | `../.claude/skills/test-driven-development` | obra/superpowers `8ca22db`, edited by the Conductor (OP-SK-A) and at B1-1 (stack-neutral commands, RC-A1-08); MIT (`LICENSE`) |
| `systematic-debugging` | `../.claude/skills/systematic-debugging` | obra/superpowers `8ca22db`, edited by the Conductor (OP-SK-A) and at B1-1 (stack-neutral commands; keeps `condition-based-waiting-example.ts` and `find-polluter.sh`, RC-A1-09); MIT (`LICENSE`) |
| `webapp-testing` | `../.claude/skills/webapp-testing` | third-party; upstream not named in the copy (`SKILL.md` front matter: `license: Complete terms in LICENSE.txt`); Apache-2.0, `LICENSE.txt` "Copyright 2026 Anthropic, PBC."; no upstream pin in the copy; added here at `bdcb8f4` (2026-07-17) with a PlantLibrary_Dashboard section (`Q-B1-01` (a), B1-3) |
| `ui-ux-pro-max` | `../.claude/skills/ui-ux-pro-max` | third-party; no licence file in the copy; origin per `SKILL.md` (front matter `name: ui-ux-pro-max`, "UI/UX Pro Max - Design Intelligence"; no upstream URL, author, version or pin); added here at `0b3a0c0` (2026-07-14) (`Q-B1-01` (a), B1-3) |
| `android-validation`, `gui-validation`, `sync-contracts`, `verify-stack`; `design-adoption` (archived) | `../.claude/skills/<name>` | PlantLibrary originals |

## Not installed here

- `runbook` (the Conductor's draft 0.1.0, its open `OP-RB` act): not
  installed in any PlantLibrary repository; record only (`Q-A5-01` (a),
  RC-A5-19). `OP-RB`'s copy into `PlantLibrary_Workspace` stays held until
  lane `B1` closes and decides the skill for all seven repositories.
- `instance-sync`: not taken; it syncs a deployed Conductor instance
  (RC-A1-14).
- `dependency-audit` (third-party-derived): declined at `B1-3`, deferred
  until Gradle coverage is decided (`Q-A1-02` (a), RC-A1-16); see the line
  under the Claude-only table. `code-quality-review`, `security-audit` and
  `pathfinder` were installed at `B1-3` (Claude-only table).
- `design-gate`, `design-audit`, `gallery-governance`, `impeccable`:
  installed by the Design Template Kit into the client suites at `B5`, never
  by hand, and not into this repository (RC-A1-10, RC-A1-11).
- `scratch-gate`: not in this repository (no reclaim script, no `.tmp/`
  ignore); its PyApp and Server copies are in the Claude-only table
  (RC-A1-13, RC-A2-24, `B7-3`).

## Maintenance notes

- `../.claude/settings.json` is tracked (`Q-A1-03` (a)): the git-safety deny
  list, 14 Bash entries each with its PowerShell twin, and
  `BASH_MAX_TIMEOUT_MS` 3600000. Operator-personal allows stay in the
  untracked `settings.local.json`.
- Every skill file is written back as bytes with its own line endings; every
  parity compare normalizes CRLF to LF first.
- Keep `SKILL.md` front matter trigger text aligned when a skill is added or
  renamed; a new skill gets its row here in the same commit.
- Do not mirror `__pycache__` files; they are interpreter artifacts, not
  skill source.
- Codex cannot spawn subagents, so the shared skills reference agents only
  behind "if this invocation can spawn agents" wording with a mandatory
  inline fallback.
