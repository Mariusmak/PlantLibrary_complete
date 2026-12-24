---
name: gui-validation
description: Operational protocol for validating a real GUI application (desktop or browser) by direct mouse/keyboard control. Makes every action state-aware, evidence-based, and recoverable — never assumes the target window has focus, is in the foreground, is at a remembered position, or that a click/keypress landed where intended. Use before and during any session that drives a real application UI (PySide6/Qt desktop apps, Electron, browser-based flows opened from a desktop app, etc.) via simulated mouse/keyboard rather than in-process test APIs. Derived from a real PlantLibrary_PyApp validation session that lost clicks to an unfocused window, including one click that landed on an unrelated browser tab.
user-invocable: true
argument-hint: "[application/window-title]"
---

# GUI Validation Protocol

<!-- Shortened 2026-12-24 (master audit SK-16): each rule stands once; sections 3, 16 and 17 and the
     appendices repeated it. The section numbers did not move, other skills cite them. The session the
     rules come from: references/lessons.md. -->

## 1. Purpose

This skill governs validation of a real running application through **direct
mouse and keyboard control**: raw OS-level input (`SetCursorPos`/`mouse_event`,
`SendKeys`, UI Automation `Invoke`/`SetValue`, or equivalent), not an in-process
harness and not a browser framework that waits by itself. At this level the
operating system delivers a click to whatever window is in focus, not to the one
your last screenshot showed. So every action is **state-aware** (based on what is
true now), **evidence-based** (verified by a specific observable signal) and
**recoverable** (a wrong assumption is caught in one step, not in ten).

## 2. Non-negotiable rules

1. **Verify the target window is actually foreground before every click or keypress.** A successful screenshot of a window proves nothing about whether it currently has OS focus — some screenshot methods render window content regardless of focus or occlusion.
2. **One action, one verification.** Never chain a second click, keypress, or navigation step before confirming the visible/logged effect of the first.
3. **Never reuse coordinates or element references from an earlier observation.** Re-locate the target from the current screen state immediately before acting on it.
4. **Treat every click and keypress as unconfirmed until its specific expected effect is verified** — not a related-but-weaker signal (a status banner, a toast, an API call returning success) standing in for the actual expected behavior.
5. **Never retry a click or shortcut just because nothing visibly happened.** Diagnose first — the first attempt may already have landed on the wrong window.
6. **A negative/"not found" result from a lookup API is not proof the target doesn't exist.** Cross-check with an independent signal before concluding an action failed.
7. **Reacquire full state after any window move, resize, dialog, external tool call, or unexpected result** — assume nothing about focus or layout survives a context switch.
8. **Never target a shared resource (process, window) by a non-unique identifier.** Kill/close by exact PID or window handle, never by image name or title substring on a machine other automation or a human might also be using.
9. **Stop and classify before continuing when observed state differs from expected state.** Do not proceed on the assumption that it will "probably resolve itself."
10. **Capture evidence for passes and failures alike**, and explicitly separate "the application did something wrong" from "my input went to the wrong place."

## 4. Preflight procedure

Run this before any test action:

1. **Confirm the expected application process is running** (process list, not assumption).
2. **Identify the application by stable attributes**: exact or matching window title, process name, distinctive on-screen text, or layout — never by "it's probably the one I just launched."
3. **Bring the application to the foreground** and **verify** it actually became foreground (see §5) — do not trust the API call's return value alone.
4. **Confirm it is neither minimized nor obscured** by another window.
5. **Record current window position and size as a temporary observation only** — re-derive it before every subsequent action, never treat it as durable.
6. **Check screen resolution and display scaling** if available; a coordinate system mismatch between your input APIs and the accessibility APIs is a real, hard-to-diagnose failure mode (`references/lessons.md`, the DPI row).
7. **Identify unrelated windows that could steal focus** (browsers, IDEs, other app instances) — you do not need to close them, but you must know they exist and re-check foreground after any action that could plausibly hand them focus.
8. **Detect startup dialogs, error dialogs, splash screens, or modal windows** before proceeding.
9. **Navigate to a known initial state** and confirm you're in it.
10. **Capture a baseline screenshot** scoped to the target window only (see §11 — never capture the full desktop).
11. **Define the expected result and required evidence for each test** before starting it.
12. **Determine the reset method** for this test before starting it — how will you get back to a known state if it fails midway?

If the target application cannot be brought to the foreground after
reasonable retries: **stop, do not click blind, and report a blocked
precondition** rather than guessing at coordinates on an unconfirmed window.

## 5. Observe → Act → Verify loop

Mandatory for every meaningful interaction. Do not skip or reorder steps.
Do not batch multiple loop iterations before verifying any of them —
intermediate states matter.

1. Capture or inspect the current screen/accessibility tree.
2. Confirm the target application and intended control are visible in it.
3. Confirm no modal dialog or overlay blocks the action.
4. **Re-identify the control from the current state** — never reuse a reference or coordinate from a prior loop iteration.
5. Bring the target window to foreground and **verify** (§5.1) before any input.
6. Move the pointer to the newly determined target.
7. Where possible, confirm the pointer is over the intended control before clicking.
8. Perform **exactly one** click, keypress, or text-entry action.
9. Wait for a **state-dependent completion condition**, not a fixed delay assumed to be "long enough" (§9).
10. Capture or inspect the resulting screen.
11. Verify the **specific** expected change — not a proxy signal.
12. If confirmed: continue. If not: **stop**, classify the discrepancy (§12), and recover (§13) before any further input.

### 5.1 Foreground verification, concretely

"Verified" means checking an independent signal after attempting to focus
the window — for example, comparing the current foreground window's handle
or title against the target, or a UI Automation focus indicator on the
specific control. It does not mean assuming a focus API call succeeded
because it returned without an error, and it does not mean assuming a
window has focus because a screenshot of it looks correct — some capture
methods render window content regardless of whether that window is actually
focused or even visible on top.

## 6. Window focus and foreground protocol

- **Explicitly activate the application before any keyboard input.** Never type immediately after a terminal command, file operation, or screenshot — assume focus may have changed.
- **Verify activation with current evidence**: foreground window handle/title match, a focus-indicator/caret in the target control, a selected-state change, or another available signal. A successful window-content screenshot is *not* sufficient evidence of focus.
- **If focus is uncertain, click a safe, non-destructive region of the intended window first** (e.g., a neutral label or empty panel area) before typing or invoking shortcuts.
- **Do not send shortcuts** (including Ctrl+W, Escape, Alt+Tab, Enter) **until the active window is confirmed** — an unconfirmed shortcut can act on an entirely unintended application.
- **Reconfirm focus after**: opening or closing any dialog, switching applications, running a terminal command, taking a screenshot, any filesystem operation, or any wait longer than a few hundred milliseconds. Treat every one of these as a potential focus-stealing event.
- **If a foreground-activation call appears to succeed but the observed foreground window doesn't match the target, do not proceed.** This is a known, common failure mode (OS foreground-lock timeout protections silently refuse activation requests from background processes) — retry activation a bounded number of times with a short backoff; if it still fails, stop and report the environment as unable to grant focus rather than clicking blind.
- **Never use a destructive or state-changing shortcut as a way to test whether focus landed correctly.** Use a reversible probe (reading current focus/foreground state) instead.
- **If the intended application cannot be brought to the foreground after retries**: stop, capture the current foreground window's identity, and report a blocked precondition. Do not fall back to coordinate-only clicking on an unconfirmed window.

## 7. Coordinate and target-selection protocol

- Determine target locations from the **newest** available screenshot or live accessibility-tree query — never from an observation more than one action old.
- **Recalculate targets after** any window movement, resize, maximize/restore, scroll, layout change, or dialog appearance.
- **Prefer controls identified by label/name, role, or stable layout position** over raw pixel coordinates. When the accessibility tree exposes no stable identifier (common for custom-styled controls), match by exact visible text or accessible name — and verify that name against the live tree rather than assuming it matches the visible label (accessible names and visible text can differ, including punctuation).
- **Verify your element-lookup mechanism against a known, simple control before relying on it broadly.** A lookup helper that silently returns nothing for the wrong reason (e.g., a bad type/role mapping) is indistinguishable from "the control isn't there yet" unless you've proven the mechanism itself works.
- Use coordinates **only as a short-lived execution detail for the immediately following action** — never store and reuse them across a multi-step sequence.
- **Reject a coordinate outright** when the current screen no longer matches the screen it was derived from.
- Click near the **center** of a control, away from borders and neighboring controls.
- **Do not click while the interface is animating, loading, or otherwise visibly changing.**
- **Scroll in small increments and reacquire the target after each scroll** — do not scroll a large, unverified distance and assume the target is now visible at a computed offset.

## 8. Keyboard and text-entry protocol

- **Verify the intended input field has focus** (caret visible, field highlighted, or equivalent signal) before typing anything.
- **Clear existing text only through a deliberate, verified operation** (select-all + delete, or a field-clear API) — never assume a field was empty.
- **Avoid typing secrets or destructive commands** unless the test explicitly requires them; when it does, use disposable/local test credentials only, never real ones.
- **Enter text in controlled chunks when field behavior is uncertain**, verifying after each chunk.
- **Verify the rendered value after entry** — read it back from the control rather than assuming the typed string landed correctly.
- **Account for keyboard layout, modifier keys, autocomplete, and default-button behavior.**
- **Do not press Enter or Escape unless you know what it will do in the current control** — confirm first whether Enter submits a form, inserts a newline, activates a default (possibly destructive) button, or does nothing.

## 9. Waiting and synchronization

**Never rely on a fixed sleep as your only completion signal for a
consequential action.** A fixed delay that "usually works" is a latent
flake — prefer an explicit, observable completion condition:

- A button becomes enabled/disabled.
- A progress indicator appears then disappears.
- A new window or dialog appears (verified by title/handle, not just "some time passed").
- A status label or banner text changes to the expected value.
- A table row, list item, or field value appears/updates.
- A file is created or a log line appears.
- The interface is visually/structurally stable across two or more consecutive observations a short interval apart.

Define a **bounded** retry/poll strategy for every wait — never wait
indefinitely, and never repeatedly click while waiting for a condition (a
repeated click during a wait is itself an unverified action and risks
double-submission). If the condition isn't met within the bound, treat it
as a failed verification (§5 step 12) and go to recovery (§13), not as
license to keep clicking.

## 10. Dialog, overlay, and unexpected-window handling

Before every action, check for: modal confirmation dialogs, error dialogs,
file pickers, permission prompts, tooltips covering the target control,
context menus, dropdown menus, secondary application windows, crash
dialogs, and OS notifications obscuring the application.

To determine whether a new window belongs to the application under test:
check its owning process, its title against known application window
titles, or a parent/child relationship in the accessibility tree — do not
assume based on timing alone ("it appeared right after my click, so it
must be mine"). If a window's ownership is ambiguous, capture evidence of
it (title, screenshot) before touching it, then close it via its own
explicit close control (not a blind keyboard shortcut) so you don't
accidentally act on a window you don't actually control.

If an unrelated window unexpectedly has focus (e.g., a browser tab
belonging to something else entirely), do not interact with it beyond what
is needed to safely restore focus to the target application — record what
happened as evidence, then follow the recovery procedure (§13).

## 11. Evidence collection

For every test, record: a test identifier; a concise description of the
intended behavior; preconditions; the exact actions performed; a screenshot
**before** the critical action; a screenshot **after** the result; relevant
logs or file output; the expected result; the observed result; a status of
`pass | fail | blocked | inconclusive`; and a classification of application
defect vs. validation-agent error.

**A screenshot is not valid evidence unless you confirm it actually shows
the target application, the relevant control, and the result** — check this
before filing it as evidence, not after. Scope screenshots to the target
window, not the full desktop: a full-desktop capture routinely includes
unrelated windows (other applications, browser tabs, editors, chat
sessions) that were never part of the test and should not appear in
evidence artifacts. Prefer a capture method that renders a specific
window's content directly (e.g., window-content capture) over a
full-screen-region capture, both for evidence hygiene and because
full-screen capture can be unreliable on remote/virtual sessions.

**What is filed, and where** (`run-batch` §4.8). Take the pictures and logs of a
run into the suite's `.tmp/capture/<ROW-ID>/`, then make the set with
`python ../scripts/orchestrator/evidence.py file ...`: git gets the contact
sheet and the manifest with size and SHA-256 of each file, the pack holds the
verdict, the full files go to the evidence store that `PLANTLIBRARY_EVIDENCE`
names, under `<suite>/<ROW-ID>-<yyyymmdd>-<nn>/`. No full picture is committed.
A picture that only shows how a page looks needs no window: use the suite's
capture command once it has one.

**Never the operator's data.** The application under test runs on a generated,
fixture or seeded library in a folder of this run, never on the operator's
library, account, photos or settings; confirm the library's path before the
first picture. A picture that shows the operator's data or another program's
window all the same is not filed and not described in detail: say that it
happened, and take it again.

## 12. Failure classification

Classify every unexpected result into one category before deciding what to
do next:

- **Application defect** — the application behaved incorrectly given confirmed-correct input delivery.
- **Automation targeting error** — the input went to the wrong window/control.
- **Focus error** — the target window was not actually foreground when input was sent.
- **Synchronization error** — the action was taken before the UI finished updating from a prior action.
- **Invalid precondition** — the test started from a state other than the one it assumed.
- **Environment issue** — display/DPI mismatch, unrelated process interference, resource unavailable.
- **Ambiguous result** — the effect can't be distinguished between two or more of the above from available evidence.
- **Test-design issue** — the test itself specifies an unreachable or ill-defined state.
- **Evidence-capture failure** — the action may have succeeded or failed, but the evidence captured doesn't show which.

**Do not report an application defect until focus, targeting,
synchronization, and environment errors have been explicitly ruled out or
the evidence clearly isolates the application as the cause.** When in
doubt, classify as ambiguous/inconclusive rather than asserting a defect.

## 13. Recovery procedure

On any unexpected result:

1. **Stop issuing input immediately.**
2. Capture the current screen (window-scoped).
3. Record the last confirmed state and the last action taken.
4. Check the active/foreground window and any visible dialogs.
5. Determine whether the action landed on the intended target at all.
6. Determine whether the application is still responsive.
7. Classify the failure (§12).
8. Restore a known state using the **least destructive** method available (e.g., navigate back, close an unintended dialog via its own control — not force-kill unless nothing else works).
9. **Reacquire all target positions/references** — nothing carries over from before the failure.
10. Retry only if the original action is confirmed safe and idempotent, or after the application has been reset to a known state. **Never blindly repeat a click or shortcut as a first response.**
11. If reliable recovery isn't possible, **mark the result inconclusive** and move on rather than continuing to guess.

## 14. Destructive-action safeguards

For any action that deletes, overwrites, submits, closes-without-saving, or
otherwise alters persistent state:

- Perform a **second verification immediately before** the action (target window, target control, both reconfirmed fresh).
- Confirm the data being affected is disposable test data, not real user data.
- Capture evidence of the **pre-action state**.
- Have a defined rollback/reset method **before** performing the action, not improvised after.
- Verify the **resulting persistent state** afterward (not just the UI acknowledgment of the action).
- **Never target a shared process/window by a non-unique identifier** (e.g., kill-by-image-name) when other processes with the same name could exist on the machine — resolve to the exact PID/handle for the process you actually launched or are actually driving, and kill only that.

## 15. Test record

One per test: the plan before it starts, the steps as they happen, the result at the end.

```text
Test ID:                     Description / objective:
Preconditions:               Known initial state:
Target window identity:      Reset method:
Expected result:             Required evidence:

Step:                        Current observed state:
Target control:              Focus verification:
Action:                      Completion condition:
Observed result:             Evidence (before, after, logs):
Decision:

Status: pass | fail | blocked | inconclusive
Classification: one category of §12
Notes:
```
