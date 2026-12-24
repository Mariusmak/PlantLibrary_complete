# scripts/orchestrator — the driver

`drive.py` runs the six suites' queues (`PlantLibrary_<Suite>/implementation/QUEUE.md`), one lane per suite: a headless
Claude Code session per line, its checks without a model, the pushes, the gitlink commits. Built at step `P-4` of
`rework/PROMPTS_continuation-runbook_2026-12-14.md` from section 6 of
`rework/PROPOSAL_process-and-layout-reconciliation_2026-12-14.md`. The commands are the head of `drive.py`; what a queue
line may say is the head of each `QUEUE.md`.

## What the operator does

| When | Command, from the superproject's folder |
|---|---|
| Before the first run | `python scripts/orchestrator/drive.py dry-run`, then push what it names under "not yet" |
| One step, to watch it | `run --lanes PyApp --max-steps 1`, or `run --only <ID>` |
| The night | `run`; it ends when nothing can start and says where each lane stands |
| Nobody is there to answer | `run --answer-recommended`: see "Questions the driver answers" |
| No nightly in between | `run --no-nightly` |
| Whenever | `status`: what runs, what waits for you, the costs |
| A lane waits with a question | `answer <ID> "<text>"`; the session goes on with it. The question is also a line of the open-questions page |
| An operator line is done | `ack <ID>` |
| A step failed | `status` says which check. `answer <ID> "<what to do>"` goes on in its session; `ack <ID>` starts it anew; `close <ID> --at <sha>` ends it after a repair by hand |
| Stop | `pause`, or Ctrl+C: running sessions go on, the next `run` takes them up |

## Questions the driver answers

With `--answer-recommended`, the operator's standing instruction of 2026-12-24, the driver answers a waiting question at the
same poll with its option (a), when that one is marked `recommended`; the session records it as a decision for review, and
`log.md` names it. These stay yours, and `log.md` says why:

- one with a mark in its first line: `[sign-off]`, `[data]`, `[money]`, `[publish]`, `[volume]` (`templates/unattended.txt`
  tells the session to set it, and to leave a row open with a decision file when only a sign-off is missing);
- one without the mark that sounds like it ("accept", "delete", "release", a password ...): too wide on purpose, it costs a wait;
- one whose option (a) is an act of yours ("you", "the operator"), or that has no recommended first option;
- the fourth of one step.

## The nightly

`python scripts/orchestrator/drive.py nightly` (`nightly.py`) runs every suite's gate with its real tier, one suite after
the other, at the commit each suite stands at when it begins, and says what changed since the night before. No push, and no
model but the one that looks at the pictures (below); nothing is written outside `.tmp/` and the evidence store. It holds all four locks. While it waits or runs, the driver starts no step; it waits
for the running steps and for held locks, four hours at most (`--wait`), then skips the night and says what it waited for.

| What | Where |
|---|---|
| The last night, 15 lines at most | `.tmp/orchestrator/nightly/summary.md`; its first line also in `status` |
| What was red at each step's first look | `baseline.json` beside it; what is red now and since when: `last.json` |
| One night whole: each gate's output and record, each red with its reason, the log of each red step | `nightly/<date>_<time>/` |
| Who owns a known red | `nightly_baseline.txt` here, kept by hand: a new red gets a line with its row, a green one loses it |

**The pictures** (`nightly_pictures.py`, its head is the contract). After the gates each client with a capture command
(`[capture]` in its `scripts/gate.toml`, or `npm run capture`) draws all its pages from generated or fixture data. What the
command finds wrong is a red of the step `capture`; then the agent `gui-reviewer` (Opus) looks at the set, forty pictures a
session, the clients side by side. Its new findings stand in the night's folder, `findings/<suite>.md`, each the `Findings:` block of a
batch's report; one that it saw on an earlier night keeps its id. A commit whose pictures were looked at is not drawn
again. One line of the summary, `Pictures:`, says how many were looked at; "NOT looked at" and "without a verdict" mean what
they say, and the next night tries again. The cost of each session is in `log.md`.

**`run` starts it by itself** when the last whole night is older than 26 hours, no lane is busy and no lock is held; not in a
run limited by `--lanes`, `--only` or `--max-steps`, not with `--no-nightly`, and not beside another project's gate (the
machine's lock, else a `gate.py` in the process list): then the lanes go on, and it is tried at the next idle moment. A run that
is never idle starts none; the scheduled task is for that. What it prints: `nightly/started_by_run.txt`.

Exit code 0: all ran, nothing newly red. 1: something is newly red. 2: it was skipped, or a part did not run.

**The scheduled task** is the operator's to register, once, in PowerShell: `drive.py nightly --task` prints the command (02:30
each night; change the hour there). It runs only while you are signed in, since the real-window test needs your desktop.
Docker Desktop stays running; without it the steps on the stack are "not run" and the rest goes on. The nightly starts the
stack's containers, restarts the API and the worker so that they run the Server's commit, and upgrades the database; it
builds no image, replaces no container (a changed compose file is brought up by hand), touches no volume
and never seeds. Not registered by any session.

You need the desktop for yourself: write a line of your own into `.tmp/orchestrator/locks/DESKTOP` (or `SCREEN`, `STACK`,
`EMULATOR`). No step that names the lock starts until you delete the file.

## Locks, gates and the machine

- **The four locks** belong to a session. When it has ended and its tree and files are in order, the driver gives them back and
  only then runs the gate; `STACK` of a Server step stays until the step is done. A red check takes them again before the session
  goes on, and no new step gets one it waits for.
- **One complete gate a step, the driver's.** The session runs `gate.py --quick <KEY>` and commits (`run-batch` §6). A red
  complete gate goes back into the same session with its output (`templates/gate.txt`), at most twice, and the second time
  only after a new commit. A green one's record becomes `validation/<KEY>_gate.json` in the commit that marks the queue line;
  a record the session committed (a real-tier step, or a text from before 2026-12-24) is kept in it as `session_record`.
- **Two gate slots:** the PyApp's, and one for all other suites. The gate gets `--base`, the commit the step began at: a gate step
  with `skip_if_only` is light when the step changed package files only (head of `scripts/gate/gate.py`). The nightly runs `--full`.
- **The machine's lock** (`machine_lock.py`, its head is the format): the PyApp's gate, and in the nightly also a gate with an
  emulator, waits up to 45 minutes for another project's heavy run, says so, and then goes on without it. Folder:
  `G:/Programmierung/_machine/locks/`, or `MACHINE_LOCK_DIR`. Not covered: a gate that a session runs itself, and a whole
  `EMULATOR` session, which would hold the machine for hours.
- **Before a `STACK` step** the driver asks the API's `/api/v1/health/ready`. No answer: it starts the containers as the nightly
  does, unless the Server's tree has changes. That fails: the step is not started, the lane tries again every five minutes, and
  after three times it no longer keeps the driver up. Its output: `runs/<ID>.stack.txt`. It does not start Docker Desktop.
- **An error in one lane** (git, a file) is said once and tried again at each poll; the other lanes go on. After ten polls it no
  longer keeps the driver up. A message in `inbox/` that cannot be read becomes `.bad`.

## The evidence store

`evidence.py`, its head is the form. Every session, gate and nightly gets `PLANTLIBRARY_EVIDENCE`: the folder the variable already
names, else `G:/Programmierung/_evidence/PlantLibrary`, made when missing. It lies outside every repository: one inside is
refused, and then the variable is not set and a capture command keeps its pictures in scratch and says so. Git holds a
set's sheets, manifest and verdict; the store holds the files, under `<suite>/<row>-<yyyymmdd>-<nn>/`. Nothing clears it and it
is one copy; the pictures of a capture command can be drawn again, those of a walkthrough cannot.

| | From a suite's folder |
|---|---|
| File pictures taken by hand | `python ../scripts/orchestrator/evidence.py file --row ROW --from .tmp/capture/ROW --out implementation/PACKAGE/validation/evidence --data seeded` |
| Hold a set to its form and to the store | `python ../scripts/orchestrator/evidence.py check implementation/PACKAGE/validation/evidence/RUN` |
| Where is it | `python ../scripts/orchestrator/evidence.py where` |

## What a session may not do

Each session gets `templates/settings.driver.json` with this machine's paths filled in (`.tmp/orchestrator/settings.driver.json`): the
deny list of `.claude/settings.json` and more (`git push`, `--amend`, `git clean`, docker volumes and images), and the hook
`hooks/guard_delete.py`. The hook refuses a delete of a tree (`rm -r`, `find ... -delete`, `Remove-Item -Recurse`, `rmdir /s`) unless
each target is a literal path below a `.tmp/` of the superproject, a suite or a worktree of theirs, and says what to write
instead. The driver tries the hook before each session and starts none behind one that does not work. It is for accidents: a
script file or `python -c` is not read. Interactive sessions have `.claude/settings.json` only and keep plain `git push`.

Each session is started with `--add-dir` on the superproject: its `.claude/skills` and `.claude/agents` are the only home of the
shared ones, and no suite holds a copy (`scripts/harness/check_harness_parity.py`). Two switches in the settings file,
`disableBundledSkills` and `syncClaudeAiSkills: false`, keep Claude's own and the account's skills out of a session.

## What it keeps, all under `.tmp/orchestrator/`

`state.json` (the step each lane stands at), `log.md`, `costs.tsv` (one line per run; a resumed session reports its cost so
far, so a session's cost is its highest line),
`gates.tsv` (the driver's own gate runs), `runs/` (each session's prompt and result; each gate run's output as
`<ID>_<time>.gate.txt`, beside it a red one's record as `.gate.json`, a green one's as `.record.json`), `questions/`, `locks/`, `limits.log`. A step's status
in `QUEUE.md` is `todo`, `done <sha>` or `skip`; that it runs, waits or failed stands in `state.json` only, so a step makes
one commit in its suite, not three.

## Readings taken when it was built

- **A row that is not done** ends a batch only when a decision file of the same step names it, or when it was `gated` or
  `deferred` before and still is.
- **Findings:** a batch's report may end with `Findings:` lines (`run-batch` §6). A line without the form is a failed check;
  a report without the block is not. They are read, not yet collected anywhere (`SUP-4`).
- **`requires`:** the id of a queue line is met when the line is `done`, whatever rows it left open. Where one row matters,
  the line requires the row. A repeat is a line of its own: `PY1-B10` does not wait for `PY1-B10.2`.
- **A circle:** `dry-run` ends with the lines that no order of steps can start; a plan act that adds one fails its check.
- **`STACK`** is kept by a Server step that waits or failed: the stack runs from the Server's working tree.
- **`master` is pushed** only while every commit it is ahead by is the driver's. Somebody else's commit there holds the push,
  with a line, until it is pushed; the suites' pushes and the gitlink commits go on.
- **A re-pin line** is refused, before anything is written, when the design step changes a core file, a component, a
  pattern, an asset, the Gallery, the client's stack mapping or a page of the client's own platform. That is a batch.
- **The settings** are given to each session with `--settings`: a suite has none of its own.

## Its tests

`python -m unittest discover -s scripts/orchestrator`: scratch repositories with bare remotes, the real gate, stand-ins for
the `claude` executable (`claude_double.py`) and for `docker`, a local HTTP server in place of the stack; no model, no network.
About seven minutes one after the other; the tests can run side by side, eight at a time in two. The guard was also read over
the 50,399 shell commands of the sessions up to 2026-12-24, and its hook seen to refuse in Claude Code 2.1.357. The re-pin was
replayed on a clone of the AndroidApp from design `1.20.0` to `1.21.0`: every synced and generated file came out byte for byte
as in the session's commit `ad8863b`; the pin's wording differs.
