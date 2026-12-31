"""A lock for the whole machine, shared by projects that know nothing of each other: two heavy test
runs do not meet on 20 threads and 32 GB. Standard library only; this head is the whole contract,
so another project can write its own side from it.

The folder
    ``G:/Programmierung/_machine/locks/``, or the one the environment variable
    ``MACHINE_LOCK_DIR`` names. Outside every repository; whoever comes first makes it.

The files, for a lock called ``<name>``
    ``<name>.lock``    there while somebody holds the lock. UTF-8, one JSON object:

        {"pid": 1234, "created": 134425923152719655, "token": "9f0c...", "holder": "PlantLibrary driver: gate PyApp PY1-B28", "since": "2026-12-24T15:04:05"}

        ``pid``      the process that holds it and must stay alive as long as it does
        ``created``  when that process was created: Windows ``GetProcessTimes``, the creation time
                     as one 64-bit number, 100 ns units since 1601-01-01 UTC (``high << 32 | low``).
                     Windows gives a pid again; the pair names one process for good
        ``token``    a random text of this one acquisition; only who wrote it releases the lock
        ``holder``   for people and logs: which project, doing what
        ``since``    local time, for people

    ``<name>.guard``   an empty file that is never deleted. Who changes ``<name>.lock`` in any way
                       (takes, takes over, releases) first locks byte 0 of this file for itself
                       (``msvcrt.locking(fd, LK_NBLCK, 1)`` at offset 0, that is ``LockFile``),
                       waits its turn in short steps, and lets go within milliseconds. Windows
                       frees it when a process dies, so it never stays behind.

    ``<name>.<token>.wait``    one for each who waits, since 2026-12-31: the fields of the lock's file, with a
                       token of the waiting and ``asked``, when it began, in ns since 1970 (``time.time_ns``).
                       Written whole (a file beside it, then ``os.replace``) when the first try failed, touched
                       at every further try, deleted when the waiting ends. It never says who holds the lock

To take the lock, under the guard
    No ``<name>.lock``, or one that is no JSON object with ``pid`` and ``created``: write your own
    (a file beside it, then ``os.replace``). One whose process lives: not yours, let go of the
    guard and try again after some seconds. One whose process is gone, or whose ``pid`` now has
    another creation time: the holder is dead, write your own over it. A process that exists and
    may not be asked for its times counts as alive.
    Before a free lock is taken: somebody who waits longer goes first, so leave it when another ``.wait``
    file has a smaller ``asked``, or, for one that does not wait itself, when there is any. A file whose
    process is gone is deleted; one that nobody touched for two minutes does not count. A project whose
    copy does not know these files works with one that does: it takes a free lock at once, as before, and
    nobody sees that it waits.
To release it, under the guard
    Delete ``<name>.lock`` when its ``token`` is yours; else leave it.
Waiting
    Is bounded. Who waited too long goes on without the lock and says so in its log: the lock saves
    time and false reds, it protects no data.

The locks in use, by name
    ``heavy``      a test run with many workers (the PyApp's gate, PhotoViewer's gate) or a nightly
                   gate with an emulator in it. Do not take it around a whole session: hours, for a gate
                   of minutes.
    ``emulator``   an Android emulator is up, for as long as the session or the gate that uses it: hours.
                   Who wants to start a second one takes this lock first. A session with an emulator
                   also looks at ``heavy`` before it starts, and waits, bounded, while another project
                   holds it (``wait_for``); it does not take it. Who starts a heavy run may read
                   ``emulator``, to use fewer workers; nobody has to wait for it.

    with machine_lock.held("heavy", "PlantLibrary driver: gate PyApp", wait_s=2700, log=print) as mine:
        ...                                      # mine: False when the wait ran out
"""

from __future__ import annotations

import contextlib
import ctypes
import datetime as dt
import json
import os
import time
import uuid
from collections.abc import Callable, Iterator
from ctypes import wintypes
from pathlib import Path
from typing import Any

FOLDER = "G:/Programmierung/_machine/locks"
VARIABLE = "MACHINE_LOCK_DIR"
HEAVY = "heavy"
EMULATOR = "emulator"
WAITER_S = 120.0  # who has not looked for so long is passed over, not forgotten
DENIED = -1  # a live process that this one may not ask


def folder() -> Path:
    return Path(os.environ.get(VARIABLE) or FOLDER)


def process_started(pid: int) -> int | None:
    """When a live process was created; None when no process has the id; DENIED when it does not say."""
    if os.name != "nt":
        return None
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
    kernel.GetProcessTimes.argtypes = [wintypes.HANDLE, *[ctypes.POINTER(wintypes.FILETIME)] * 4]
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    handle = kernel.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        return DENIED if ctypes.get_last_error() == 5 else None  # ERROR_ACCESS_DENIED
    try:
        code = wintypes.DWORD()
        times = [wintypes.FILETIME() for _ in range(4)]
        if not kernel.GetExitCodeProcess(handle, ctypes.byref(code)) or code.value != 259:  # STILL_ACTIVE
            return None
        if not kernel.GetProcessTimes(handle, *[ctypes.byref(t) for t in times]):
            return None
        return (times[0].dwHighDateTime << 32) | times[0].dwLowDateTime
    finally:
        kernel.CloseHandle(handle)


def holder(name: str) -> dict[str, Any] | None:
    """Who holds the lock now; None when nobody does, or a process that is gone."""
    try:
        data = json.loads((folder() / f"{name}.lock").read_text(encoding="utf-8"))
        alive = process_started(int(data["pid"]))
        return data if alive in (DENIED, data["created"]) else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


@contextlib.contextmanager
def _guard(name: str, seconds: float = 30.0) -> Iterator[None]:
    """The few milliseconds in which one process changes the lock's file."""
    folder().mkdir(parents=True, exist_ok=True)
    with (folder() / f"{name}.guard").open("a+b") as stream:
        end = time.monotonic() + seconds
        while True:
            try:
                _byte(stream, True)
                break
            except OSError:
                if time.monotonic() > end:
                    raise
                time.sleep(0.02)
        try:
            yield
        finally:
            _byte(stream, False)


def _byte(stream: Any, lock: bool) -> None:
    if os.name == "nt":
        import msvcrt

        stream.seek(0)
        msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK if lock else msvcrt.LK_UNLCK, 1)
    else:
        import fcntl

        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB if lock else fcntl.LOCK_UN)


def _patient(act: Callable[[], Any]) -> None:
    """Somebody may be reading the file this moment: Windows then refuses to replace or delete it."""
    for _ in range(100):
        with contextlib.suppress(PermissionError):
            act()
            return
        time.sleep(0.02)
    act()


def _entry(who: str) -> dict[str, Any]:
    return {
        "pid": os.getpid(),
        "created": process_started(os.getpid()),
        "token": uuid.uuid4().hex,
        "holder": who,
        "since": dt.datetime.now().isoformat(timespec="seconds"),
    }


def _write(name: str, file: str, data: dict[str, Any]) -> None:
    fresh = folder() / f"{name}.{data['token']}.new"
    fresh.write_text(json.dumps(data) + "\n", encoding="utf-8")
    _patient(lambda: os.replace(fresh, folder() / file))


def take(name: str, who: str, waiter: str = "") -> str:
    """One try. The token of the acquisition, or nothing when a live process holds the lock, or somebody
    waits for it longer. ``waiter``: the token of the caller's own waiting."""
    with _guard(name):
        if holder(name) is not None:
            return ""
        first = next(iter(waiting(name)), None)
        if first and first["token"] != waiter:
            return ""
        data = _entry(who)
        _write(name, f"{name}.lock", data)
        return str(data["token"])


def waiting(name: str) -> list[dict[str, Any]]:
    """Who waits for the lock, the longest first. The file of a process that is gone is deleted."""
    found = []
    for path in folder().glob(f"{name}.*.wait"):
        with contextlib.suppress(OSError, ValueError, KeyError, TypeError):  # its waiting ends this moment
            data = json.loads(path.read_text(encoding="utf-8"))
            if process_started(int(data["pid"])) not in (DENIED, data["created"]):
                path.unlink(missing_ok=True)
            elif time.time() - path.stat().st_mtime < WAITER_S:
                found.append((int(data["asked"]), str(data["token"]), data))
    return [data for *_, data in sorted(found, key=lambda entry: entry[:2])]


def release(name: str, token: str) -> None:
    with _guard(name):
        path = folder() / f"{name}.lock"
        with contextlib.suppress(OSError, ValueError, AttributeError):
            if json.loads(path.read_text(encoding="utf-8")).get("token") == token:
                _patient(lambda: path.unlink(missing_ok=True))


def wait_for(
    name: str, who: str, wait_s: float, log: Callable[[str], object], but: str = "", poll_s: float = 5.0
) -> bool:
    """Wait, bounded, until nobody holds the lock, without taking it. A holder whose text begins with
    ``but`` does not count: one's own project. False: it is still held, and the caller goes on."""
    started, said = time.monotonic(), ""
    while other := holder(name):
        by = str(other.get("holder") or "somebody")
        waited = time.monotonic() - started
        if but and by.startswith(but):
            return True
        if waited >= wait_s:
            log(f"{who}: goes on beside {by}, which has the machine's lock {name!r}, after {waited / 60:.0f} min")
            return False
        if by != said:
            said = by
            log(f"{who}: does not start beside {by}, which has the machine's lock {name!r}: waits")
        time.sleep(min(poll_s, max(wait_s - waited, 0.01)))
    return True


@contextlib.contextmanager
def held(
    name: str, who: str, wait_s: float, log: Callable[[str], object], poll_s: float = 5.0
) -> Iterator[bool]:
    """Hold the lock for a block. Yields False when it was not to be had: the block runs all the same."""
    started, asked = time.monotonic(), time.time_ns()
    token, said, waiter = "", "", ""
    try:
        while not (token := take(name, who, waiter)):
            if not waiter:
                mine = {**_entry(who), "asked": asked}
                waiter = str(mine["token"])
                _write(name, f"{name}.{waiter}.wait", mine)
            else:
                with contextlib.suppress(OSError):
                    os.utime(folder() / f"{name}.{waiter}.wait")
            first = next(iter(waiting(name)), {})
            other = holder(name) or (first if first.get("token") != waiter else {})
            by = str(other.get("holder") or "somebody")
            by += ", who waits longer" if "asked" in other else ""
            waited = time.monotonic() - started
            if waited >= wait_s:
                log(f"{who}: goes on without the machine's lock {name!r} after {waited / 60:.0f} min; {by} has it")
                break
            if by != said:
                said = by
                log(f"{who}: waits for the machine's lock {name!r}: {by}, since {other.get('since', '?')}")
            time.sleep(min(poll_s, max(wait_s - waited, 0.01)))
        if token and said:
            log(f"{who}: has the machine's lock {name!r} after {(time.monotonic() - started) / 60:.0f} min")
    except OSError as error:  # no such drive, no right to write: no reason to run no gate
        log(f"{who}: goes on without the machine's lock {name!r}: {error}")
    finally:
        if waiter:
            with contextlib.suppress(OSError):  # two minutes later it counts no more
                _patient(lambda: (folder() / f"{name}.{waiter}.wait").unlink(missing_ok=True))
    try:
        yield bool(token)
    finally:
        if token:
            try:
                release(name, token)
            except OSError as error:  # it hangs on this process, and is free when that ends
                log(f"{who}: the machine's lock {name!r} was not released: {error}")
