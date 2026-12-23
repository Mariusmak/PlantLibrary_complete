# EVIDENCE — The process canary measured: ten steps under the driver (2026-12-23)

*Step `P-6` of `PROMPTS_continuation-runbook_2026-12-14.md`; Opus 5.6 · high. Measured at superproject `b110254`, against
sections 1 and 8 of `PROPOSAL_process-and-layout-reconciliation_2026-12-14.md`. Nothing was run again for this file: it
reads the driver's logs, the gate records and the session records. Section 7 says how. It proposes no rule.*

## 0. In short

- **All ten steps ended `done` on their first run under the driver.** No session was resumed, no check failed, no question
  came up, and the driver's own gate was green ten times out of ten.
- **The two medians meet their targets.** A batch took 1.7 million tokens (target 10.7) and 8.9 minutes (target 16). Counted
  to the end of the driver's checks it took 15.8 minutes, which only just meets the target.
- **The medians do not show that the process is six times cheaper.** Six of the eight batches change only tests or
  documents, and such batches were as small before. The models changed too. The one large feature batch is the better sign:
  `AN1-B06` took 12.3 million tokens where `AN1-B01` to `-B05` took 58 to 106 million. That is one case.
- **Three targets about the way of working are missed:** both plan sessions served a single finding or only changed a status
  word, a supervising session was open, and one gate result was read and judged by a model.
- **The largest remaining cost is the PyApp's gate:** 88 of the 209 minutes of all ten steps, and 81 % of the PyApp's own
  time. It runs at least twice per batch on the same content, and it grew during the canary.

## 1. The ten steps

"Tokens" are input, output, cache reads and cache writes together. *Main* is the session without its subagents, which is
what the baseline's medians and the driver's cost log count. *Turns* are model requests, as in the baseline; the cost log's
`num_turns` counts differently and stands in brackets. *Step* runs from the driver's start line to its `done` line.

| Step | Kind, model | Tokens, main (million) | With subagents (million) | Turns | Session (min) | Step (min) | Gate in the session (s) | The driver's gate (s) | USD |
|---|---|---|---|---|---|---|---|---|---|
| `PY1-B13` | batch, Opus | 1.56 | 1.56 | 14 (22) | 7.8 | 12.7 | 283 | 298 | 1.64 |
| `PY1-B15` | batch, Sonnet | 2.24 | 2.24 | 21 (32) | 11.0 | 18.6 | 442 | 454 | 0.86 |
| `PY1-B16` | batch, Sonnet | 2.70 | 2.70 | 23 (34) | 37.0 | 44.9 | 423 and 1,259 | 474 | 0.99 |
| `PY1-B17` | batch, Sonnet | 1.81 | 1.81 | 17 (33) | 9.3 | 15.9 | 384 | 398 | 0.81 |
| `PY1-B14` | batch, Opus | 0.66 | 0.66 | 8 (13) | 7.6 | 15.6 | 363 | 481 | 1.01 |
| `WGP1-P01` | plan, Opus | 0.83 | 0.83 | 8 (12) | 1.8 | 3.7 | none | 117 | 1.31 |
| `SY1-B03` | batch, Sonnet | 1.14 | 1.14 | 14 (34) | 2.9 | 3.7 | 13 | 2 | 0.62 |
| `SV1-P01` | plan, Opus | 1.84 | 1.84 | 13 (27) | 4.0 | 4.5 | none | 28 | 2.07 |
| `WGP1-B10` | batch, Opus | 1.38 | 1.82 | 13 (30) | 8.4 | 10.2 | 134 | 106 | 2.22 |
| `AN1-B06` | batch, Opus | 12.30 | 15.09 | 56 (130) | 78.5 | 79.0 | 480, with `instrumented` | 31 | 16.86 |
| **All ten** | | **26.46** | **29.69** | | **168** | **209** | **3,780** | **2,389** | **28.39** |

The first five ran one after the other from 08:21 to 10:10, the other five in four lanes from 10:10 to 11:30.
SharedContracts had no step: its first line, `SC1-P01`, requires `SV1-P01`, which ended when the five were already started.

## 2. Against the targets of section 8

| Target | Measured | Verdict |
|---|---|---|
| A median batch at or below 10.7 million tokens | 1.69 million over the eight batches; 1.82 with subagents. One batch is above: `AN1-B06`, 12.3 | met |
| A median batch at or below 16 minutes | 8.9 minutes for the session; 15.8 for the whole step. Two sessions are above: `PY1-B16` 37.0, `AN1-B06` 78.5 | met; the whole step only just |
| No plan session for a single finding | two plan sessions, neither for more than one subject | **missed**, 2 of 2 |
| No supervising session | one was open the whole time | **missed** |
| A gate that ends green or red with no reading by a model | every run ended green with exit 0; one asked for an entry, and a model judged the request | **missed once** |
| About 20 million tokens per finished batch, all in | 3.7 million for the ten steps over eight batches; 4.4 with the supervising session | below it, but not comparable (section 3) |

**The misses, each with its cause.**

- **`WGP1-P01`, a plan session that changed a word.** It turned `WD-GP1-LIST-02` and `WD-GP1-SYNC-01` from `gated` to
  `todo`. What both waited for was already done. The proposal's section 3 names these two rows as examples of its rule "a
  row waits on a fact, not on a word". The driver applies that rule to queue lines, but old rows keep the status word they
  were planned with. Cost: 0.83 million tokens and 3.7 minutes.
- **`SV1-P01`, a plan session for one deferred finding.** It planned the enrichment cooldown (`Q-C2-764`) as `SV1-B18`, four
  rows. The finding is from 2026-12-05, before the new process, and had no row. The queues were written with 11 plan
  lines for such older work, so the target can only hold for findings made from now on. Cost: 1.84 million tokens and 4.5 minutes.
- **The supervising session.** The operator's night session, which had run `P-2` to `P-5`, stayed open. After the operator's
  word it made the first push, started the driver twice and looked in once an hour. From 08:20 on it used 5.8 million tokens
  in 31 turns, a fifth as much as the ten steps together. Its notes record no intervention in a step. The driver did the
  checks, the pushes and the gitlink commits itself.
- **The gate that a model had to read (`PY1-B16`).** The gate was green, but asked for
  `test_gesture_saves_within_100_ms` on the quarantine list. The session read `gate.py`, found that a strict entry would
  turn the gate red whenever the test passes, and wrote a finding instead. Cause: the test misses its 100 ms bound beside or
  just after other work on the machine, it has been green alone five times since 2026-12-22, and no row owns it.
- **`PY1-B16`, 37 minutes.** Its gate runs took 28 of them. Section 4 has the cause.
- **`AN1-B06`, 78.5 minutes and 12.3 million tokens.** It is the canary's only large product batch: three sync rows, one of
  risk H, 59 files, 5,611 lines added. The model's own time was 31 minutes. Commands that name Gradle or the emulator took
  about 37 minutes before the gate, with the whole build and the instrumented tests of all modules run twice each, and the
  gate took 8 more. Its context averaged 220,000 tokens a turn, against 81,000 to 142,000 in the other nine.

## 3. Against the baseline of section 1

| Measure, batch sessions | Baseline, 181 sessions | Canary, 8 batches |
|---|---|---|
| Tokens, median, main session | 10.7 million | 1.69 million |
| Tokens, median, with subagents | 12.7 million | 1.82 million |
| Minutes, median, session | 16 | 8.9 |
| Turns, median | 73 | 15.5 |
| Context per turn, median of the sessions' averages | 145,000 | 107,000 |
| Context at the first turn | 55,000 to 68,000 | 45,000 to 55,000 (all ten steps) |
| Sessions for each finished batch | 1.7 | 1.25 |

| Suite, main-session medians | Baseline | Canary |
|---|---|---|
| PyApp | 14.8 million, 25 min | 1.81 million, 9.3 min (5 batches) |
| AndroidApp | 18.1 million, 27 min | 12.3 million, 78.5 min (1 batch) |
| Dashboard | 10.1 million, 13 min | 1.38 million, 8.4 min (1 batch) |
| Workspace | 5.7 million, 9 min | 1.14 million, 2.9 min (1 batch) |

**What this comparison carries, and what it does not.**

- **The mix is lighter.** The five PyApp batches change only tests, and `SY1-B03` changes only documents. Small test batches
  were cheap before too: `WD1-B14` took 1.7 million tokens and 5 minutes, the two runs of `WGP1-B11` 2.8 and 1.5 million and
  7 and 5 minutes. On such batches the canary shows no saving.
- **The models changed.** The baseline ran on Opus 5.5 throughout; the canary ran on Opus 5.6 and Sonnet 5.6. These figures
  cannot separate the process from the models.
- **The instruction text is shorter, and it shows.** The first turn is smaller by about 10,000 to 14,000 tokens in each
  suite. That agrees with the 10,000 the proposal assumed, though whether Claude Code itself changed was not checked.
- **On a feature batch there is one case.** `AN1-B01` to `-B05` took 58 to 106 million tokens, 265 to 477 turns and 90 to 251
  minutes, for 1,883 to 5,824 added lines each. `AN1-B06` took 12.3 million, 56 turns and 78.5 minutes for 5,611. That is a
  fifth of the cheapest of them in tokens, but only a little less time.

**The model trial** (decision 8; session rule 1 of `CLAUDE.md`). Four batches ran on Sonnet 5.6: `PY1-B15`, `-B16`, `-B17` and
`SY1-B03`. All passed every check of the driver on the first run, for 0.62 to 0.99 USD each. This supports Sonnet for tests
and documents of risk L. It says nothing about product code, and nobody reviewed the four diffs beyond the driver's checks.

## 4. What needed a second run, and why

**No step needed a second run under the driver:** the cost log has one line per step, each with exit 0. Second runs of other
kinds:

| What | Why | Cost |
|---|---|---|
| `PY1-B14`, the batch | Its first run, on 2026-12-04, ended with 42 tests in 7 files red only with its new `conftest.py`. `PY1-B15` and `-B16` repaired them first. The second run re-created the drafted files byte for byte | first run 7.5 million tokens, 33 min; second 0.66 million, 7.6 min |
| `PY1-B16`, the gate inside the session | The first run was green after 423 s. The session then wrote the gate's request into its journal file, and an edit after the gate means the gate runs again | 1,259 s |
| `test_phase7_gui_shell.py` in that second gate | The file met its 900 s limit and was green alone. It is the PyApp's longest file, 243 s in the last run. The PhotoViewer project's gate commands ran during about 17 of this run's 21 minutes. Whether that is the cause is not shown | most of the 1,259 s |
| Three more PyApp tests or test runs green only alone | The gesture test in `PY1-B16`'s first gate and in the driver's gate of `PY1-B17`; one of `PY1-B15`'s new proof modules in the driver's gate of `PY1-B16` | seconds each |
| `AN1-B06`, the builds and instrumented tests before its gate | Once after the implementation, once after the ten findings of its review; one further build failed and was repaired | about 37 min of commands |

## 5. The largest remaining cost: the PyApp's gate

| | Gate in the sessions | The driver's gate | Together | Share of the step time |
|---|---|---|---|---|
| PyApp, 5 steps | 3,153 s | 2,105 s | 5,258 s | 81 % |
| The other 5 steps | 627 s | 284 s | 911 s | 15 % |
| All ten | 3,780 s | 2,389 s | 6,169 s | 49 % |

- **It runs twice by design.** The session needs a green gate to commit, and the driver runs its own gate after the commit
  (proposal, section 6). For a batch the second run reads the same content. In the PyApp that is 5 to 8 minutes per batch.
- **It grew during the canary.** With no PhotoViewer gate beside it, it took 283 and 298 s at `PY1-B13`, and 384 and
  398 s at `PY1-B17`. The test files went from 157 to 168. The new proof modules, which start a child pytest for each test
  they prove, hold about 340 of the set's 3,540 s of serial test time. They explain part of the growth, not all of it.
- **The machine is shared.** The six PyApp gates that took more than 420 s all overlapped a gate command of the
  PhotoViewer project, one of them for little more than a minute.
- **In tokens the largest item is a different one:** `AN1-B06` alone is half of all tokens (15.1 of 29.7 million) and 59 % of
  the money. Across all ten steps 91 % of the main sessions' tokens are cache reads, the context sent again with each turn.
  A stage of feature batches will look like `AN1-B06`, not like the median above.

## 6. Findings, for whoever owns them

No new rule follows from these. Each is a gap between the proposal and what runs today.

1. **`test_gesture_saves_within_100_ms` needs an owner row.** The proposal's section 5 asks for one after three cases in 14
   days; there are five. No queue line and no quarantine entry names it.
2. **A request in a green gate reaches nobody when the driver runs the gate.** The driver keeps the gate's output but passes
   on only a red one. After `PY1-B17` its gate asked for the same quarantine entry, and the driver's log does not say so.
3. **The cost log leaves subagents out.** Its token columns are the main session's; its USD column includes everything. For
   `AN1-B06` it shows 12.3 of 15.1 million tokens, for `WGP1-B10` 1.4 of 1.8.
4. **`num_turns` is not the baseline's turn.** It reads about twice as high as the count of model requests.
5. **The canary did not test** a re-pin without a session, a resumed session, a question, a failed check or a red gate.
   The driver's own tests cover those with a stand-in; no real step has met them yet.

## 7. How this was measured, and what was not looked at

- **Sources:** `costs.tsv`, `gates.tsv`, `log.md` and `runs/` under `.tmp/orchestrator/`; the batch records
  `validation/<KEY>_gate.json`; the PyApp's log of tests green only alone and its duration history; the session records of the
  ten steps, of the supervising session and of the baseline period. The first gate of `PY1-B16` has no record left, because
  the second overwrote it; its 423 s are from the session record.
- **The baseline was counted again** with the same script as the canary: 181 batch sessions, median 10.67 million tokens in
  the main session, 15.8 minutes, 73 turns. That matches the proposal's figures and shows that its 10.7 million leaves
  subagents out. The per-batch figures quoted for the baseline are main-session tokens from this count.
- **Tokens with subagents** are the `modelUsage` totals of each result. For `AN1-B06` they are 0.75 million above what its
  session records add up to; the difference was not traced.
- **The PhotoViewer project's load** was read as the start and length of its long commands only, so an overlap is shown, not an
  effect.
- **Not looked at:** the quality of the ten commits beyond the checks the driver made; the cost of this measuring session;
  what the operator spent.
