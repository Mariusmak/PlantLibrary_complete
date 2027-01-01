"""The gate's pytest plugin: strict quarantine, a time limit per test, an event log.

``gate.py`` loads it with ``-p gate_pytest`` into every pytest process it starts; a pytest run
started by hand does not have it and shows a listed test as red. It is driven by environment:

``GATE_EVENTS``        the JSON-lines file the gate reads: tests collected, started, reported,
                       each with the time ``at`` it happened
``GATE_LISTED``        a JSON object, node id -> reason: each becomes ``xfail(strict=True)``
``GATE_SKIP``          a JSON list of exact node ids to leave out (the rest of a file whose
                       process a test ended)
``GATE_TEST_TIMEOUT``  seconds a test may take, setup and teardown included
``GATE_TIMEOUTS``      a JSON object, node id -> seconds, for the tests that name their own

The limit is ``faulthandler``'s watchdog: it needs no dependency, fires while native code holds
the interpreter, writes every thread's stack to the log and ends the process. The gate then
reads from the event log which test was running, and runs the rest of the file again.
"""

from __future__ import annotations

import faulthandler
import json
import os
import time
from pathlib import Path

import pytest

# Before pytest's capture redirects descriptor 2, so that the stack dump reaches the log.
_STDERR = os.dup(2)


def _load(variable: str, default: object) -> object:
    path = os.environ.get(variable)
    return json.loads(Path(path).read_text(encoding="utf-8")) if path else default


_LISTED: dict[str, str] = _load("GATE_LISTED", {})  # type: ignore[assignment]
_SKIP: set[str] = set(_load("GATE_SKIP", []))  # type: ignore[call-overload]
_TIMEOUTS: dict[str, float] = _load("GATE_TIMEOUTS", {})  # type: ignore[assignment]
_TIMEOUT = float(os.environ.get("GATE_TEST_TIMEOUT") or 0)
_EVENTS = os.environ.get("GATE_EVENTS")


def _emit(**event: object) -> None:
    if _EVENTS:
        with open(_EVENTS, "ab") as stream:
            stream.write(json.dumps({**event, "at": time.monotonic()}).encode("ascii") + b"\n")


def _message(report: pytest.TestReport | pytest.CollectReport) -> str:
    crash = getattr(report.longrepr, "reprcrash", None)
    text = crash.message if crash is not None else str(report.longrepr or "")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    causes = [line[1:].strip() for line in lines if line.startswith("E ")]
    return (causes[-1] if causes else lines[0] if lines else "")[:300]


@pytest.hookimpl(trylast=True)
def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    _emit(event="collected", nodes=[item.nodeid for item in items])
    left_out = [item for item in items if item.nodeid in _SKIP]
    if left_out:
        config.hook.pytest_deselected(items=left_out)
        items[:] = [item for item in items if item.nodeid not in _SKIP]
    for item in items:
        reason = _LISTED.get(item.nodeid)
        if reason is not None:
            item.add_marker(pytest.mark.xfail(strict=True, reason=reason))


def pytest_collectreport(report: pytest.CollectReport) -> None:
    if report.failed:
        _emit(event="collect-error", node=report.nodeid, message=_message(report))


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_protocol(item: pytest.Item) -> object:
    _emit(event="start", node=item.nodeid)
    limit = _TIMEOUTS.get(item.nodeid, _TIMEOUT)
    if limit:
        faulthandler.dump_traceback_later(limit, exit=True, file=_STDERR)
    try:
        return (yield)
    finally:
        if limit:
            faulthandler.cancel_dump_traceback_later()
        _emit(event="end", node=item.nodeid)


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    if hasattr(report, "wasxfail") and report.skipped:
        outcome = "xfailed"
    elif report.failed:
        outcome = "failed" if report.when == "call" else "error"
    else:
        outcome = report.outcome
    message = _message(report) if outcome in ("failed", "error") else ""
    _emit(event="report", node=report.nodeid, outcome=outcome, message=message)


def pytest_sessionfinish(session: pytest.Session) -> None:
    _emit(event="finish")
