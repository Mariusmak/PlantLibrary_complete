"""A stand-in for the ``claude`` executable, for the driver's tests: a process boundary, nothing else.

It plays what the test put down for the queue line it is started for (``-n <ID>``), in the folder
``CLAUDE_DOUBLE`` names. ``<ID>.json`` is a list of actions, one per call, in order::

    write     {path: text}         files of the suite, written
    replace   {path: [old, new]}   text replaced in a file of the suite
    delete    [path]               files of the suite, deleted
    commit_in [folder]             ``git add -A`` and a commit in a repository below, before the next
    commit    subject              ``git add -A`` and a commit
    lose      [path]               files of the suite, deleted after the commit
    question  text                 .tmp/orchestrator/question.md
    until     name                 wait until the test puts down the file <name>; the file ``end``, which the
                                   rig puts down when the test is over, ends each call with exit code 1
    tools     [[tool, command]]    asks the hooks of its --settings about each, as Claude Code does
                                   before it runs one; runs none, and records each exit and answer
    result    text                 the result's text
    subtype   text                 the result's subtype (default "success")
    exit      int                  the exit code (default 0)

Each call is recorded in ``calls/``: its arguments, its prompt, the locks held while it ran, when
it began and ended, its process, the evidence store it was told, and whether it saw the variables of a parent
session. ``--version`` prints the file ``version`` (default 2.1.400).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

from machine_lock import process_started


def git(*args: str) -> None:
    subprocess.run(["git", *args], check=True, capture_output=True)


def ask_hooks(argv: list[str], tool: str, command: str) -> list[object]:
    settings = json.loads(Path(argv[argv.index("--settings") + 1]).read_text("utf-8"))
    call = {"tool_name": tool, "tool_input": {"command": command}, "cwd": str(Path.cwd())}
    for entry in settings["hooks"]["PreToolUse"]:
        if tool in entry["matcher"].split("|"):
            for hook in entry["hooks"]:
                asked = [hook["command"], *hook["args"]]
                done = subprocess.run(asked, input=json.dumps(call), capture_output=True, text=True)
                if done.returncode:
                    return [done.returncode, done.stderr]
    return [0, ""]


def main(argv: list[str]) -> int:
    plan = Path(os.environ["CLAUDE_DOUBLE"])
    if "--version" in argv:
        version = plan / "version"
        print(f"{version.read_text() if version.is_file() else '2.1.400'} (Claude Code)")
        return 0
    began = time.time_ns()
    ident = argv[argv.index("-n") + 1]
    script = plan / f"{ident}.json"
    actions = json.loads(script.read_text("utf-8")) if script.is_file() else []
    action = actions.pop(0) if actions else {}
    script.write_text(json.dumps(actions), "utf-8")
    top = Path.cwd() if Path(".gitmodules").is_file() else Path.cwd().parent
    locks = top / ".tmp" / "orchestrator" / "locks"
    call = {
        "id": ident,
        "argv": argv,
        "prompt": sys.stdin.buffer.read().decode("utf-8"),
        "cwd": Path.cwd().name,
        "locks": sorted(p.name for p in locks.glob("*")) if locks.is_dir() else [],
        "nested": "CLAUDECODE" in os.environ,
        "evidence": os.environ.get("PLANTLIBRARY_EVIDENCE"),
        "turn": os.environ.get("PLANTLIBRARY_GATE_TURN"),
        "began": began,
        "process": [os.getpid(), process_started(os.getpid())],
    }
    record = plan / "calls" / f"{began}-{ident}.json"
    record.parent.mkdir(exist_ok=True)
    record.write_text(json.dumps(call), "utf-8")

    def over() -> bool:
        return (plan / "end").is_file() or not plan.is_dir()

    while "until" in action and not (plan / action["until"]).is_file() and not over():
        time.sleep(0.05)
    if over():
        return 1
    if "tools" in action:
        call["tools"] = [ask_hooks(argv, *each) for each in action["tools"]]
    for name, text in action.get("write", {}).items():
        path = Path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    for name, (old, new) in action.get("replace", {}).items():
        path = Path(name)
        text = path.read_bytes().decode("utf-8")
        assert old in text, f"{old!r} is not in {name}"
        path.write_bytes(text.replace(old, new).encode("utf-8"))
    for name in action.get("delete", []):
        Path(name).unlink()
    for name in action.get("commit_in", []):
        git("-C", name, "add", "-A")
        git("-C", name, "commit", "-q", "-m", action["commit"])
    if "commit" in action:
        git("add", "-A")
        git("commit", "-q", "-m", action["commit"])
    for name in action.get("lose", []):
        Path(name).unlink()
    if "question" in action:
        question = Path(".tmp/orchestrator/question.md")
        question.parent.mkdir(parents=True, exist_ok=True)
        question.write_text(action["question"], "utf-8")

    session = argv[argv.index("--resume" if "--resume" in argv else "--session-id") + 1]
    mine = [c for c in (plan / "calls").glob("*.json") if session in c.read_text("utf-8")]
    record.write_text(json.dumps({**call, "ended": time.time_ns()}), "utf-8")
    code = action.get("exit", 0)
    result = {
        "type": "result",
        "subtype": action.get("subtype", "success"),
        "is_error": code != 0,
        "result": action.get("result", "done"),
        "session_id": session,
        "num_turns": 3,
        "total_cost_usd": 0.25 * len(mine),  # the session's so far, as Claude Code reports it
        "usage": {"input_tokens": 100, "output_tokens": 20},
    }
    print(json.dumps(result))
    return int(code)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
