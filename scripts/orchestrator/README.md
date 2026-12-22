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
| Whenever | `status`: what runs, what waits for you, the costs |
| A lane waits with a question | `answer <ID> "<text>"`; the session goes on with it. The question is also a line of the open-questions page |
| An operator line is done | `ack <ID>` |
| A step failed | `status` says which check. `answer <ID> "<what to do>"` goes on in its session; `ack <ID>` starts it anew; `close <ID> --at <sha>` ends it after a repair by hand |
| Stop | `pause`, or Ctrl+C: running sessions go on, the next `run` takes them up |

You need the desktop for yourself: write a line of your own into `.tmp/orchestrator/locks/DESKTOP` (or `SCREEN`, `STACK`,
`EMULATOR`). No step that names the lock starts until you delete the file.

## What it keeps, all under `.tmp/orchestrator/`

`state.json` (the step each lane stands at), `log.md`, `costs.tsv` (one line per run; a resumed session reports its cost so
far, so a session's cost is its highest line), `gates.tsv` (the driver's own gate runs), `runs/` (each session's prompt,
result and gate output), `questions/`, `locks/`, `limits.log`. A step's status in `QUEUE.md` is `todo`, `done <sha>` or
`skip`; that it runs, waits or failed stands in `state.json` only, so a step makes one commit in its suite, not three.

## Readings taken when it was built

- **A row that is not done** ends a batch only when a decision file of the same step names it, or when it was `gated` or
  `deferred` before and still is.
- **`requires`:** the id of a queue line is met when the line is `done`, whatever rows it left open. Where one row matters,
  the line requires the row. A repeat is a line of its own: `PY1-B10` does not wait for `PY1-B10.2`.
- **A circle:** `dry-run` ends with the lines that no order of steps can start; a plan act that adds one fails its check.
- **`STACK`** is kept by a Server step that waits or failed: the stack runs from the Server's working tree.
- **`master` is pushed** only while every commit it is ahead by is the driver's. Somebody else's commit there holds the push,
  with a line, until it is pushed; the suites' pushes and the gitlink commits go on.
- **A re-pin line** is refused, before anything is written, when the design step changes a core file, a component, a
  pattern, an asset, the Gallery, the client's stack mapping or a page of the client's own platform. That is a batch.
- **The deny list** of `.claude/settings.json` is given to each session with `--settings`: a suite has no settings of its own.

Not here yet: the `nightly` verb, step `P-5`.

## Its tests

`python -m unittest discover -s scripts/orchestrator`: scratch repositories with bare remotes, the real gate, a stand-in
for the `claude` executable (`claude_double.py`); no model, no network, two to three minutes. The re-pin was also replayed
on a clone of the AndroidApp from design `1.20.0` to `1.21.0`: every synced and generated file came out byte for byte as
in the session's commit `ad8863b`; the pin's wording differs.
