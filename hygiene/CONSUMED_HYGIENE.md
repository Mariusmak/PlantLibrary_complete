# Consumed hygiene — PlantLibrary

The pin (`KIT_SPEC.md` §7.2): which kit this repository is anchored to and what it declares. Written by
the kit's installer, last, and re-written only by `--force` — a re-pin is its own task and a decision
entry in `HYGIENE_DECISIONS.md`. A root, module, wrapper, launcher or floor change is a decision entry
with the table below edited in the same commit; the checker reads roots from this table only. A root's
pattern is `standard` (`<TYPE>_<topic>_<YYYY-MM-DD>.md`), `date-anywhere` (handovers) or `date-first`
(`<YYYY-MM-DD>_<TYPE>_<topic>.md`); a switch renames the root's files in the same commit (§1.10). The prompt
file floor is an integer ≥ 0 (`KIT_SPEC.md` §4); a 0 is legal only when a decision entry records it.

| Field | Value |
|---|---|
| Kit version | `0.4.0` |
| Kit path | `../Repo_Hygiene_Template_Kit` |
| SOURCE harness | `fc5a14c` |
| Pinned on | 2026-12-31 |
| Modules | root-allowlist |
| Pytest wrapper | no |
| Rule block | on |
| Sanctioned launcher |  |
| Prompt file floor | 1 |

## Deliverable roots

| Root | Kind | Pattern |
|---|---|---|
| `repo-hygiene` | general | standard |
| `onboarding` | general | standard |
| `handovers` | handovers | date-anywhere |
| `rework` | general | standard |
| `reviews` | general | standard |
