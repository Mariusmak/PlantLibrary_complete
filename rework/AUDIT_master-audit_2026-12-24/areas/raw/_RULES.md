# Rules for every subagent of the PlantLibrary master audit (2026-12-24)

You work for the lead of a read-only audit of `G:\Programmierung\PlantLibrary` (a git superproject; the six suites
`PlantLibrary_PyApp`, `_Server`, `_SharedContracts`, `_Dashboard`, `_AndroidApp`, `_Workspace` are their own git
repositories inside it). The operator is away; nobody answers questions. Decide yourself and note the choice.

## Hard rules

1. **Change no tracked file. Commit nothing, push nothing, stash nothing, check out nothing.** The project's driver
   runs headless sessions in the same tree right now and fails a step whose tree is dirty. Two suites show changes
   that are NOT yours (PyApp, AndroidApp: a running session and line-ending phantoms): leave them alone.
2. **Write only** (a) the one output file your brief names, under
   `G:\Programmierung\_orchestrator_cr\audit\PlantLibrary\`, and (b) scratch under
   `G:\Programmierung\PlantLibrary\.tmp\audit-2026-12-24\<your-name>\` (git-ignored). Nothing else, anywhere.
3. Read git only with `git --no-optional-locks ...` (log, show, ls-files, grep, blame). Never `git status` without it.
4. Never run `scripts/orchestrator/drive.py` with `run`, `answer`, `ack`, `pause`, `close` or `nightly`. Reading
   `.tmp/orchestrator/` (state, logs, costs, run folders) is fine.
5. The machine is shared with two drivers and their test gates. **Run no full test suite, no gate, no Gradle build, no
   `npm install`, no Docker command that changes anything** (no up/down/rm/prune/build). A single test or a small
   script to confirm a finding is fine; keep any command under ten minutes. Read recorded results instead
   (`.tmp/orchestrator/runs/*.gate.txt`, `.tmp/orchestrator/nightly/`, each suite's `.tmp/gate/`).
6. Never open `D:\libraries` (an old copy). Never read, open or screenshot the operator's own data: no real plant
   library, no photos, no browser profile, no credential or `.env` values (key names only).
7. `C:\Programmierung\...` in any file means `G:\Programmierung\...` on this machine.
8. Windows 11. Use the Read/Grep/Glob tools for reading; Git Bash or PowerShell for the rest.

## What a finding is

Only what somebody would act on. No filler, no style nits, no restating of a row that an open plan already covers
(check the suite's `implementation/*/batches/`, `TASK_CHECKLIST.md`, `STATE.md` and
`rework/REGISTER_open-questions_2026-12-22.md` for the keyword before you report a gap as new; if a planned row
covers it, say "covered by <row id>" in one line and move on, unless the row should come earlier or be dropped).

Each finding, in this exact shape:

```
### <AREA>-<nn> <one-line title>
- place: <repo-relative path>:<line> (quote the decisive line or two)
- effect: <what the user or the work loses>
- change: <the concrete change you propose>
- size: S | M | L      priority: P0 | P1 | P2 | P3      confidence: high | medium | low
- covered by: <row id or "nothing found">
```

P0 = broken or data at risk. P1 = clearly worth doing now. P2 = later. P3 = idea.
**Verify before you write**: open the line, read the callers. A guess is marked `confidence: low` and says what
would confirm it. Mark anything you could confirm by running something.

## Your output file

Sections in this order: `## Read` (what you read, with commit ids; and **what you did not read**), `## Findings`
(most severe first), `## Quick wins` (P0/P1 that are small: files, change, done-when), `## Notes for the lead`.
Write the file early and extend it, so that a crash loses little.

## Your return message

At most 40 lines: counts per priority, the ten most important findings as one line each with place, and the path of
your file. No prose beyond that.
