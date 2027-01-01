# scripts/orchestrator — the driver

`drive.py` runs seven queues, one lane each: the six suites' (`PlantLibrary_<Suite>/implementation/QUEUE.md`) and the
superproject's own (`implementation/QUEUE.md`, lane `Super`): a headless Claude Code session per line, its checks without a
model, the pushes, the gitlink commits. Built at step `P-4` of `docs/archive/2026-12_phase-c-and-process/2026-12-14_PROMPTS_continuation-runbook.md` from
section 6 of `docs/archive/2026-12_phase-c-and-process/2026-12-14_PROPOSAL_process-and-layout-reconciliation.md`, and made to run without a supervisor at step
`SUP-4` of `docs/plans/2026-12-24_PROMPTS_master-runbook.md`. The commands are the head of `drive.py`; what a queue line may say is
the head of each `QUEUE.md`.

**`NOW.md` at the top of the superproject is where to look**: what runs, what waits for you with its command, what was decided in
your name, last night's reds. The driver writes it after every step; `drive.py now` writes and prints it at any time.

## What the operator does

| When | Command, from the superproject's folder |
|---|---|
| Before the first run | `python scripts/orchestrator/drive.py dry-run`, then push what it names under "not yet" |
| One step, to watch it | `run --lanes PyApp --max-steps 1`, or `run --only <ID>` |
| The night | `run`; it ends when nothing can start and says where each lane stands |
| Nobody is there to answer | `run --answer-recommended`: see "Questions the driver answers" |
| No nightly in between | `run --no-nightly` |
| Whenever | `NOW.md`; `status` has the queues in numbers and the costs |
| You have read what was decided in your name | `reviewed`: it prints the list once more and `NOW.md` begins a new one |
| A lane waits with a question | `answer <ID> "<text>"`; the session goes on with it. The question is also a line of the open-questions page |
| An operator line is done | `ack <ID>`; for a sign-off that means "accepted", and what is not right goes into the decision file first |
| A step failed | `status` says which check. `answer <ID> "<what to do>"` goes on in its session; `ack <ID>` starts it anew; `close <ID> --at <sha>` ends it after a repair by hand |
| Stop | `pause`, or Ctrl+C: running sessions go on, the next `run` takes them up |

## Questions the driver answers

With `--answer-recommended`, the operator's standing instruction of 2026-12-24, the driver answers a waiting question at the
same poll with its option (a), when that one is marked `recommended`; the session records it as a decision for review, and
`log.md` names it. These stay yours, and `log.md` says why:

- one with a mark in its first line: `[data]`, `[money]`, `[publish]`, `[volume]` (`templates/unattended.txt` tells the session
  to set it), and `[sign-off]` of a plan act or a task, or beside another mark;
- one without the mark that sounds like it ("accept", "delete", "release", a password ...): too wide on purpose, it costs a wait;
- one whose option (a) is an act of yours ("you", "the operator"), or that has no recommended first option;
- the fourth of one step.

## What holds no batch

**An act of the operator** (master audit PR-13, decision R-1). The first run of a batch does not wait for an operator line that
it requires: its prompt names the act, it does the rest and leaves the row open. A repeat (`.2`), a plan act and a task do wait.

**A sign-off.** A batch that asks a question marked `[sign-off]`, and nothing else, gets no answer: the driver sends the session back
to leave the row open with a decision file that carries the mark (`templates/sign_off.txt`), once; a second such question waits.
This needs no `--answer-recommended`. When a step ends with a row that such a file names, the driver writes two lines behind it,
in the commit that closes the step: the operator's (`-O51` and up) and the batch's next run, which waits for it. When the batch
required an operator line that is still open, that one is taken and no second is written. `NOW.md` shows each act with what it
unlocks.

**A finding** (PR-05). The lines of a report's `Findings:` block go to `implementation/FINDINGS.md` of the suite that has to act
(`findings.py`): the suite's own with the commit that closes the step, another's while that lane is idle, in a commit
of its own; until then they are safe in `state.json`. A plan act's findings go the same way (`F-PY1-P53-01`); `plan-batch` names
no form for them, so a line without it holds nothing up: `log.md` has it, and somebody writes it onto its page. The second run of a batch counts from 01 again, so its ids get the
number of the run. A page with five lines, or one of P0 or P1, gets a plan line (`-P51` and up) behind the step, or before the first
open line, unless one is open already. That plan act fails its check while a line that it found is still on the page. The
superproject has a page and no plan acts: `NOW.md` says when it holds enough for a task.

## The superproject's lane

A line of kind `task` names its prompt by file and heading; the first fenced block there is the prompt, `templates/task.txt` is
added. The session works in this folder on `master`; a session has twice the time of a batch. The gate is `scripts/gate.toml`:
paths that the driver commits beside it (`beside`) are no change of the tree. A task's commits are pushed only after its gate;
until then they hold the push of `master`, not the lanes. `ALONE`: the task starts when no other lane has a step, a waiting or a
failed one included. From the moment its `requires` are met and no lane stands at such a one, no lane starts anything new, so
that they run empty for it. It may commit in the suites: each one that it
moved is checked, gated against the commit it stood at, and pushed before `master`. An `ALONE` task that waits or failed keeps the lock:
it may have left every repository half changed. A task that changes the driver or the gate is in force after a restart, and
`NOW.md` says so.

## The runbook's lines

`runbook_lines.py` reads the queue lines of the open program's runbook (`docs/plans/2026-12-30_PROMPTS_master-runbook.md`) with the
driver's own parser and view. It reads and never writes: whoever places a line writes it into its queue, or step `SUP-10` does.

- `check`: every line of the runbook, new or carried: eight cells, no `|` in the note, an id that no other line has, a
  `requires` that names a line of a queue or of the runbook, no new line that requires a new line of a later wave. Then the
  driver's view over the seven queues, with the lines that no queue has yet appended in memory and the lines held on 2026-12-30
  taken as open: a line of the runbook that no order of steps could start is a finding. So is one that can start only when a
  held line is set back, which `dry-run` calls never: it requires `<plan id>*` of the act that takes the held line up.
- `emit <ID> ...`: a line as it goes into its queue. A carried line is put together from the row of its source, the `requires`
  that the runbook gives it and the sentences that its row names.
- `placed`: which lines stand in a queue already, and which differ there from the runbook.

Exit 0 pass, 1 findings, 2 could not run. What it takes from a runbook's text is the head of the script.

## The nightly

`python scripts/orchestrator/drive.py nightly` (`nightly.py`) runs every suite's gate with its real tier, one suite after
the other, at the commit each suite stands at when it begins, and says what changed since the night before. No push, and no
model but the one that looks at the pictures (below); nothing is written outside `.tmp/` and the evidence store. It holds all four locks. While it waits or runs, the driver starts no step; it waits
for the running steps and for held locks, four hours at most (`--wait`), then skips the night and says what it waited for.

| What | Where |
|---|---|
| The last night: 15 lines at most on the gates, then nine on what no gate sees | `.tmp/orchestrator/nightly/summary.md`; its first line also in `status` |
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

**What no gate sees** (`nightly_watch.py`, its head is the list): each suite's gate in a fresh clone, the AndroidApp's release
build, axe on the Dashboard's mocked pages (`axe/`), the superproject's guards and the fake guard, the Server's OpenAPI export against SharedContracts' copy,
the design versions each client lies behind, the tests red beside others and green alone, the PyApp's type errors, and since 2026-12-31 the sources of
plant data: the PyApp's own providers ask each for one common plant (`sources/ask.py`; about twenty requests a night, no key, no address
of yours, no library), so a source that moved or answers in another form is a `WORSE` the next morning. One line each
with its number and its baseline, `nightly_watch.toml`, kept by hand: `WORSE` names what is more than there, `better` says that the
number may go down. The night's folder has the reasons (`watch.json`), its numbers in the baseline's form (`watch.toml`) and each log. These lines
report: no gate, no push and no exit code depends on them. They add about eleven minutes.

**`run` starts it by itself** when the last whole night is older than 26 hours, no lane is busy and no lock is held; not in a
run limited by `--lanes`, `--only` or `--max-steps`, not with `--no-nightly`, and not beside another project's gate (the
machine's lock, else a `gate.py` in the process list): then the lanes go on, and it is tried at the next idle moment. A run that
is never idle starts none; the scheduled task is for that. What it prints: `nightly/started_by_run.txt`.

Exit code 0: all ran, nothing newly red. 1: something is newly red. 2: it was skipped, or a part did not run.

**The scheduled task** is the operator's to register, once, in PowerShell: `drive.py nightly --task` prints the command (02:30
each night; change the hour there). It runs only while you are signed in, since the real-window test needs your desktop.
Docker Desktop stays running; without it the steps on the stack are "not run" and the rest goes on. The nightly starts the
stack's containers, restarts the API, the worker and, once the Server's compose file has it, the scheduler, so that they run the Server's commit, and upgrades the database; it
builds no image, replaces no container (a changed compose file is brought up by hand), touches no volume
and never seeds. Not registered by any session.

You need the desktop for yourself: write a line of your own into `.tmp/orchestrator/locks/DESKTOP` (or `SCREEN`, `STACK`,
`EMULATOR`). No step that names the lock starts until you delete the file.

## Locks, gates and the machine

- **The stack has shares.** `STACK-R` instead of `STACK`: any number of steps at once, each with its own file
  `locks/STACK-R.<ID>`; `STACK` waits for all of them and keeps all out. Only for a batch whose specs make a garden of their own
  and which restarts, migrates and seeds nothing. On 2026-12-24 no open line did (`share_stack.py` lists each with its
  reason): the specs of the PyApp, the Dashboard and the AndroidApp work in the seeded garden.
- **Whose turn it is.** A line that lacks nothing but its locks stands in line from the moment the driver sees it, over a restart
  too; `log.md` names what it waits for, and how long it did. After an hour its locks are kept for it, the longest waiting
  first, so that one that needs two is not passed for ever by lines that need one.
- **The locks** belong to a session. When it has ended and its tree and files are in order, the driver gives them back and
  only then runs the gate; `STACK` of a Server step stays until the step is done. A red check takes them again before the session
  goes on, and no new step gets one it waits for.
- **One complete gate a step, the driver's.** The session runs `gate.py --quick <KEY>` and commits (`run-batch` §6). A red
  complete gate goes back into the same session with its output (`templates/gate.txt`), at most twice, and the second time
  only after a new commit. A green one's record becomes `validation/<KEY>_gate.json` in the commit that marks the queue line;
  a record the session committed (a real-tier step, or a text from before 2026-12-24) is kept in it as `session_record`.
- **Two gate slots** (2026-12-31): one for a gate that takes the machine's lock and for the try of contracts, one for a gate
  that needs no lock. A gate asks for its slot when it can run (`gate.py --slot`): one that waits for the machine, behind PhotoViewer for
  instance, holds no slot, and the gate of SharedContracts or of the Server goes past it. The seconds in `gates.tsv`
  count from the slot on, without the waiting. The gate gets `--base`, the commit the step began at: a gate step
  with `skip_if_only` is light when the step changed package files only (head of `scripts/gate/gate.py`). The nightly runs `--full`.
- **Test files may share a process** (2026-12-31, `SUP-15`): the driver's complete gate puts six files together that do not load the
  suite's window, where the suite's pytest step has `[step.together]` (head of `scripts/gate/gate.py`); without it each file has a process of its
  own, as before. Files that the step changed stay by themselves. A group counts only when all of it is green: else each of its files runs again in
  its own process and that result is the one that counts. The step's line says how many did, and names a test that is red in a group only: its file
  goes on the suite's list. A session's quick gate and the nightly (`--full`) group nothing, so a file that is green only beside
  its neighbours is red there.
  Measured on the PyApp at `860d14b`, before `PY1-B62`: 204 of its 278 files fit into 34 groups, all green, and none needs the list. 66 of them took
  103 and 108 s in groups, 138 and 150 s one by one (4 processes, in turns, under the lock `heavy`): some 2.3 process-seconds a file.
- **A contract step meets its consumers before the push** (`consumers.py`): when a step of SharedContracts changed a file that another suite
  reads there, the driver puts the PyApp, the Dashboard and the AndroidApp, each at the commit `master` records, into a clean
  checkout under `.tmp/clean/` beside the new contracts and runs `consumers/<Suite>.toml` in place of the suite's steps (`gate.py --settings`; since 2026-12-31 the clone's own
  `scripts/gate.toml` stays as the suite committed it, so a test that reads it is no longer red by the trial's doing): one suite after the other, for they do not fit into the memory at once: about nine minutes, more when something is red. Red, and green with the
  contracts before the step: nothing is pushed and the session goes on with the output (`templates/consumers.txt`), at most twice, as with
  a red gate. **The next trial repeats no green** (2026-12-31): a suite that was green with the same commit of the contracts, the same
  commit of its own and the same checks (its file here and the code of the gate) is not run again, and the output and `log.md` name the run
  its green is from. A suite that was red always runs again. The last greens lie in `.tmp/orchestrator/consumers.json`: delete the file, and
  every suite runs. Red before as well: `log.md` says so and the step goes on. A break that is meant needs a decision file of the step with the mark `[breaks <Suite>]`;
  it is pushed, and stands under "decided in your name". A check that cannot run (no network for `npm ci`) fails the step: `close <ID> --at <sha>` tries it again. The AndroidApp's
  capture tests run there since 2026-12-31. Not covered: its device tests. Replayed over `SC1-B25` (contract 1.10.0), it names the 71 client tests of the PyApp that the push had turned red.
- **The machine's lock** (`machine_lock.py`, its head is the format): a gate of the PyApp, the Dashboard or the AndroidApp, the
  driver's and one that a session runs itself (`PLANTLIBRARY_GATE_TURN` in its environment, read by `gate.py`), the try
  of contracts with their consumers, and in the nightly the PyApp's gate and one with an emulator: each waits up to 45 minutes for another
  heavy run, says so, and then goes on without it. Who has waited longest goes next (2026-12-31); PhotoViewer's copy of the module
  does not know the waiting yet and takes a free lock at once. **A gate that runs nothing heavy takes no turn and waits for none** (2026-12-31):
  `gate.py` takes the lock itself, after it knows what the step changed, and one whose steps with `skip_if_only` are all
  light and that has no real-tier step goes straight on. **A real-tier step that needs little of the machine gives the lock
  back** (2026-12-31): one with `heavy = false` in its suite's `gate.toml` runs after all others, without the lock, so that a live run
  of 25 minutes keeps no other gate waiting. Measured on the Dashboard's `live`: usually 1.2 cores and 1.6 GB, nine of ten samples
  under 2.5 cores. A spec that measures time stands in a real-tier step of its own that keeps the lock; the step it was
  taken out of names it in `brings`, and whoever asks for `--real live` runs both, as before. Until a suite's file has these
  lines, its gate holds the lock to the end. Folder: `G:/Programmierung/_machine/locks/`, or `MACHINE_LOCK_DIR`. Not
  covered: tests that a session starts without the gate, and what an emulator itself takes.
- **The memory before a real-tier step** (2026-12-31): `gate.py` looks at what Windows can still give, waits up to 15 minutes while it is
  under 6 GB, then starts all the same and says so in the step's line; `free_gb` in the record is what there was. The size of
  the page file stays the operator's.
- **A real-tier step that ran no test is `not run`, exit 2,** in a quick gate and in every other. A quick gate runs such a step
  whole when none of its tests touches the change; with the key of a plan act or a task, which has no rows, it is the one without a key; a second `--real` or `--locks` adds to the first.
- **The machine's emulator slot** (`emulator`, the same folder and format): a step with `EMULATOR` holds it as long as its session
  lasts, a nightly gate with an emulator as long as it runs. It does not start into another project's heavy run: it
  waits for that up to 45 minutes, and does not take `heavy` itself, for that would be hours.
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

`state.json` (the step each lane stands at, the lines that wait for locks, the findings on their way), `log.md`, `review.jsonl` and
`reviewed` (the list behind "decided in your name"), `costs.tsv` (one line per run; a resumed session reports its cost so
far, so a session's cost is its highest line),
`gates.tsv` (the driver's own gate runs), `runs/` (each session's prompt and result; each gate run's output as
`<ID>_<time>.gate.txt`, beside it a red one's record as `.gate.json`, a green one's as `.record.json`), `questions/`, `locks/`, `limits.log`. A step's status
in `QUEUE.md` is `todo`, `done <sha>` or `skip`; that it runs, waits or failed stands in `state.json` only, so a step makes
one commit in its suite, not three.

## Readings taken when it was built

- **A row that is not done** ends a batch only when a decision file of the same step names it, or when it was `gated` or
  `deferred` before and still is.
- **Findings:** a report may end with `Findings:` lines (`run-batch` §6). A line without the form is a failed check; a report
  without the block is not.
- **`requires`:** the id of a queue line is met when the line is `done`, whatever rows it left open. Where one row matters,
  the line requires the row. A repeat is a line of its own: `PY1-B10` does not wait for `PY1-B10.2`. `<plan id>*` is met when the
  plan act and every line it wrote are done; the lines stand in the body of the commit that closed it (`Added: ...`), and
  one closed by hand without the driver has no such record. A line that stood as `skip` and that the plan act set back to
  `todo` counts among the lines it wrote. A line that stays `skip` and whose note says `replaced by <key>, <key>`, in these words,
  counts as done when those are, wherever it is required. `SUP-<n>` without a queue line is met by its ledger row.
- **A circle:** `dry-run` ends with the lines that no order of steps can start; a plan act that adds one fails its check.
- **The order in a queue:** `dry-run` names each batch whose text (`requirements` cells, `**Requires:**`) names an open row or batch of a
  later line of the same queue. Some are named in passing: it is a question, not an error.
- **`STACK`** is kept by a Server step that waits or failed: the stack runs from the Server's working tree.
- **`master` is pushed** only while every commit it is ahead by is the driver's. Somebody else's commit there holds the push,
  with a line, until it is pushed; the suites' pushes and the gitlink commits go on.
- **A re-pin line** is refused, before anything is written, when the design step changes a core file, a component, a
  pattern, an asset, the Gallery, the client's stack mapping or a page of the client's own platform. That is a batch.
- **The settings** are given to each session with `--settings`: a suite has none of its own.

## Its tests

`python -m unittest discover -s scripts/orchestrator`: scratch repositories with bare remotes, the real gate, stand-ins for
the `claude` executable (`claude_double.py`) and for `docker`, a local HTTP server in place of the stack; no model, no network.
A test that starts a driver beside it uses `beside` or `thread` of the rig: when the test ends, also by a failure, its sessions and its driver
end before its folder goes (2026-12-31; one that did not kept the gate for 30 minutes).
`test_drive.py` is the rig and one lane's step, `test_lanes.py` the lanes beside each other, `test_pages.py` what the driver writes for
people, `test_consumers.py` a contract that breaks a client, `test_nightly_watch.py` the lines on what no gate sees,
`test_runbook_lines.py` the runbook's lines over a small checkout. About fifteen minutes one after the other on a busy machine; the tests can run side by side, twelve at a time in two. The guard was also read over
the 50,399 shell commands of the sessions up to 2026-12-24, and its hook seen to refuse in Claude Code 2.1.357. The re-pin was
replayed on a clone of the AndroidApp from design `1.20.0` to `1.21.0`: every synced and generated file came out byte for byte
as in the session's commit `ad8863b`; the pin's wording differs.
