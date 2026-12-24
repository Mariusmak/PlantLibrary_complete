"""The evidence store and the form of a capture set (master runbook SUP-5, decision R-12, audit FO-05).

    python ../scripts/orchestrator/evidence.py file --row ROW --from .tmp/shots --out implementation/PACKAGE/validation/evidence --data seeded
    python ../scripts/orchestrator/evidence.py check implementation/PACKAGE/validation/evidence/RUN
    python ../scripts/orchestrator/evidence.py where

A capture set is the pictures of one run of one row. Git gets a folder with three things: contact sheets, a
manifest and, where the row has no pack to hold it, the verdict in words. The files themselves go to the store.

The store
    The folder the environment variable ``PLANTLIBRARY_EVIDENCE`` names; ``G:/Programmierung/_evidence/PlantLibrary``
    without it. Outside every repository, kept, one copy on one disk. The driver sets the variable for each session,
    gate and nightly and makes the folder; it leaves the variable out when the folder cannot be made or lies in a
    repository. A suite's own capture command that finds no variable keeps its pictures under its ``.tmp/capture/``
    and says so, in its output and as ``"store": null`` (Dashboard, DM-DEC-77 point 7).

The names
    A run is ``<row>-<yyyymmdd>-<nn>``, ``nn`` the first number free in both places: no run writes over another.
    In the store ``<suite>/<run>/``, the suite's short name first (``Dashboard``). In git ``<run>/`` in the folder
    ``validation/evidence/`` of the row's package: ``sheet.jpg`` (``sheet-2.jpg`` ... after 48 pictures),
    ``manifest.json``, a verdict ``*.md``, nothing else.
    A picture is ``<page>__<state>__<theme>[__w<width>].png``; ``android`` may stand before the theme.

``manifest.json``
    Of the run: ``form`` (1), ``suite``, ``row``, ``run``, ``commit``, ``tree_changed``, ``tool`` (the browser's
    version, the emulator's renderer ...), ``arguments``, ``data`` (``generated``, ``fixture`` or ``seeded``, where
    what the pictures show comes from; the operator's own is not among them), ``store`` (the folder with the files,
    or null), ``sheets``.
    ``files``: one entry a file with ``file`` (its path in the store's folder), ``size``, ``sha256``, both read
    from the file in the store; a picture also has ``page``, ``state``, ``theme``, ``width`` (of the window; null:
    unknown) and ``findings`` (what a machine saw wrong, a list of texts).

A suite's capture command writes this form itself. ``file`` makes a set of pictures that were taken by hand, on a
real window, a device or the stack; it copies and leaves the source as it is. ``check`` holds a set of either kind
to the form and to the store. Exit 0: in order. 1: faults, one a line. 2: could not run. Only the sheet needs
Pillow; the rest is the standard library.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections.abc import MutableMapping, Sequence
from pathlib import Path
from typing import Any

VARIABLE = "PLANTLIBRARY_EVIDENCE"
FOLDER = "G:/Programmierung/_evidence/PlantLibrary"
FORM = 1
DATA = ("generated", "fixture", "seeded")
THEMES = ("light", "dark")
PICTURES = (".png", ".jpg", ".jpeg", ".webp")
RUN_KEYS = (
    "form",
    "suite",
    "row",
    "run",
    "commit",
    "tree_changed",
    "tool",
    "arguments",
    "data",
    "store",
    "sheets",
    "files",
)
FILE_KEYS = ("file", "size", "sha256")
PICTURE_KEYS = ("page", "state", "theme", "width", "findings")
SHEET = re.compile(r"sheet(-\d+)?\.jpg")
PER_SHEET = 48
SHEET_WIDTH = 1920
ROW = re.compile(r"[A-Za-z0-9][A-Za-z0-9.-]*")


class EvidenceError(Exception):
    """The set or the store cannot be written or read."""


# ------------------------------------------------------------------------------------- the store


def store() -> Path:
    """The store's folder, there after this call."""
    path = Path(os.environ.get(VARIABLE) or FOLDER)
    if not path.is_absolute():
        raise EvidenceError(f"{VARIABLE} is not a full path: {path}")
    path = path.resolve()
    if inside := next((up for up in (path, *path.parents) if (up / ".git").exists()), None):
        raise EvidenceError(f"the evidence store {path.as_posix()} lies in the repository {inside.as_posix()}")
    try:
        path.mkdir(parents=True, exist_ok=True)
    except OSError as error:
        raise EvidenceError(f"the evidence store {path.as_posix()} cannot be made: {error}") from error
    return path


def announce(env: MutableMapping[str, str]) -> None:
    """The variable in the environment of a session or a gate; not there when there is no store."""
    try:
        env[VARIABLE] = store().as_posix()
    except EvidenceError:
        env.pop(VARIABLE, None)


# --------------------------------------------------------------------------------------- one set


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def named(name: str) -> dict[str, Any]:
    """Page, state, theme and width, as far as a picture's name tells them."""
    parts = Path(name).stem.split("__")
    theme = next((part for part in parts[1:] if part in THEMES), None)
    width = next((int(m[1]) for part in parts[1:] if (m := re.fullmatch(r"w?(\d{3,4})", part))), None)
    words = [part for part in parts[1:] if part not in (*THEMES, "android") and not re.fullmatch(r"w?\d{3,4}", part)]
    return {"page": parts[0], "state": "__".join(words) or None, "theme": theme, "width": width, "findings": []}


def sheets(pictures: Sequence[tuple[str, Path]], folder: Path, phone: bool) -> list[str]:
    """Contact sheets, the name under each picture. A window: four in a row, cut at one and a half
    times its width. A phone: six in a row, its whole screen."""
    from PIL import Image, ImageDraw, ImageFont  # only here: the driver has the standard library alone

    columns, tallest = (6, 2.25) if phone else (4, 1.5)
    width, gap, label = SHEET_WIDTH // columns, 8, 22
    font = ImageFont.load_default(13)
    names = []
    for start in range(0, len(pictures), PER_SHEET):
        cells = []
        for name, path in pictures[start : start + PER_SHEET]:
            with Image.open(path) as opened:
                picture = opened.convert("RGB")
            picture = picture.crop((0, 0, picture.width, min(picture.height, round(picture.width * tallest))))
            picture.thumbnail((width - gap, round(width * tallest)), Image.Resampling.LANCZOS)
            cells.append((name, picture))
        rows = [cells[n : n + columns] for n in range(0, len(cells), columns)]
        heights = [max(picture.height for _, picture in row) + label + gap for row in rows]
        sheet = Image.new("RGB", (SHEET_WIDTH, sum(heights)), "#808080")
        draw = ImageDraw.Draw(sheet)
        top = 0
        for row, height in zip(rows, heights, strict=True):
            for n, (name, picture) in enumerate(row):
                left = n * width + gap // 2
                sheet.paste(picture, (left, top))
                text = name
                while draw.textlength(text, font=font) > width - gap:  # the end tells theme and size
                    text = "…" + text[2:]
                draw.text((left, top + picture.height + 2), text, fill="white", font=font)
            top += height
        names.append(f"sheet{f'-{len(names) + 1}' if names else ''}.jpg")
        sheet.save(folder / names[-1], quality=70)
    return names


def git(folder: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "--no-optional-locks", *args], cwd=folder, capture_output=True, text=True, encoding="utf-8"
    )
    if done.returncode:
        raise EvidenceError(f"git {args[0]}: {done.stderr.strip()[:200]}")
    return done.stdout.strip()


def claim(row: str, places: Sequence[Path]) -> str:
    """A run's name that is free in every place, and its folder made in each."""
    for number in range(1, 100):
        run = f"{row}-{dt.date.today():%Y%m%d}-{number:02}"
        if any((place / run).exists() for place in places):
            continue
        try:
            for place in places:
                (place / run).mkdir(parents=True)
        except FileExistsError:  # another run was quicker
            continue
        return run
    raise EvidenceError(f"{row} has 99 runs today")


def file_set(source: Path, out: Path, row: str, data: str, tool: str, suite: str = "") -> Path:
    """The files below ``source`` into the store, sheet and manifest into ``out/<run>``."""
    if not ROW.fullmatch(row):
        raise EvidenceError(f"{row!r} is no row id")
    if data not in DATA:
        raise EvidenceError(f"the data of a capture is one of {', '.join(DATA)}, not {data!r}")
    found = sorted(path for path in source.rglob("*") if path.is_file())
    pictures = [path for path in found if path.suffix.lower() in PICTURES]
    if not pictures:
        raise EvidenceError(f"no picture below {source}")
    try:
        from PIL import Image

        for path in pictures:
            with Image.open(path) as opened:
                opened.verify()
    except ImportError:
        raise EvidenceError("the contact sheet needs Pillow, which this Python has not") from None
    except (OSError, SyntaxError) as error:
        raise EvidenceError(f"{path} is no picture: {error}") from error
    root = Path(git(Path.cwd(), "rev-parse", "--show-toplevel"))
    suite = suite or root.name.removeprefix("PlantLibrary_")
    # read before the set itself changes the tree
    commit, changed = git(root, "rev-parse", "HEAD"), bool(git(root, "status", "--porcelain"))
    home = store() / suite
    run = claim(row, (home, out))
    kept, files = home / run, []
    for path in found:
        name = path.relative_to(source).as_posix()
        copy = kept / name
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, copy)
        entry = {"file": name, "size": copy.stat().st_size, "sha256": digest(copy)}
        files.append(entry | (named(name) if path in pictures else {}))
    shown = [(path.relative_to(source).as_posix(), path) for path in pictures]
    manifest = {
        "form": FORM,
        "suite": suite,
        "row": row,
        "run": run,
        "commit": commit,
        "tree_changed": changed,
        "tool": tool,
        "arguments": sys.argv[1:],
        "data": data,
        "store": kept.as_posix(),
        "sheets": sheets(shown, out / run, suite == "AndroidApp"),
        "files": files,
    }
    text = json.dumps(manifest, indent=1, ensure_ascii=False) + "\n"
    (out / run / "manifest.json").write_text(text, encoding="utf-8", newline="\n")
    return out / run


def faults(folder: Path) -> list[str]:
    """What is not in order in a set: its form, what lies in git, and the files in the store."""
    try:
        manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise EvidenceError(f"no manifest that can be read in {folder}: {error}") from error
    if not isinstance(manifest, dict):
        raise EvidenceError(f"the manifest in {folder} is no object")
    found = [f"manifest.json: no {key!r}" for key in RUN_KEYS if key not in manifest]
    if manifest.get("data") not in DATA:
        found.append(f"manifest.json: data is {manifest.get('data')!r}, not one of {', '.join(DATA)}")
    if manifest.get("run") != folder.name:
        found.append(f"manifest.json: run is {manifest.get('run')!r}, the folder is {folder.name}")
    listed = manifest.get("sheets") or []
    found += [f"{name}: a sheet the manifest names, not there" for name in listed if not (folder / name).is_file()]
    if not listed:
        found.append("no contact sheet")
    for path in sorted(folder.rglob("*")):
        name = path.relative_to(folder).as_posix()
        if path.is_file() and name != "manifest.json" and not SHEET.fullmatch(name) and path.suffix != ".md":
            found.append(f"{name}: does not belong in git, only in the store")
    kept = Path(manifest["store"]) if manifest.get("store") else None
    if kept is None:
        found.append("no store: the pictures are in scratch only")
    elif not kept.is_dir():
        found.append(f"the store's folder is not there: {kept.as_posix()}")
        kept = None
    entries = manifest.get("files") or []
    if not entries:
        found.append("manifest.json: it lists no file")
    for entry in entries:
        name = str(entry.get("file"))
        keys = FILE_KEYS + (PICTURE_KEYS if Path(name).suffix.lower() in PICTURES else ())
        found += [f"{name}: no {key!r}" for key in keys if key not in entry]
        if kept is None:
            continue
        path = kept / name
        if not path.is_file():
            found.append(f"{name}: not in the store")
        elif path.stat().st_size != entry.get("size") or digest(path) != entry.get("sha256"):
            found.append(f"{name}: the file in the store is another one")
    if kept is not None:
        names = {str(entry.get("file")) for entry in entries}
        there = {path.relative_to(kept).as_posix() for path in kept.rglob("*") if path.is_file()}
        found += [f"{name}: in the store, not in the manifest" for name in sorted(there - names)]
    return found


# ----------------------------------------------------------------------------------------- verbs


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="The evidence store: file a capture set, check one.")
    verbs = parser.add_subparsers(dest="verb", required=True)
    verbs.add_parser("where", help="the store's folder; made when missing")
    check = verbs.add_parser("check", help="hold a set to its form and to the store")
    check.add_argument("folder", type=Path)
    new = verbs.add_parser("file", help="make a set of pictures taken by hand")
    new.add_argument("--row", required=True)
    new.add_argument("--from", dest="source", type=Path, required=True, help="the folder with the files; only read")
    new.add_argument("--out", type=Path, required=True, help="the package's validation/evidence")
    new.add_argument("--data", choices=DATA, required=True, help="where what the pictures show comes from")
    new.add_argument("--tool", default="", help="what drew them: browser, renderer, device")
    new.add_argument("--suite", default="", help="default: the repository's name")
    args = parser.parse_args(argv)
    try:
        if args.verb == "where":
            print(store().as_posix())
            return 0
        if args.verb == "file":
            folder = file_set(args.source, args.out, args.row, args.data, args.tool, args.suite)
        else:
            folder = args.folder.resolve()
        found = faults(folder)
        for fault in found:
            print(fault)
        manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        print(
            f"evidence: {'fail' if found else 'pass'} - {folder.as_posix()}: {len(manifest.get('sheets') or [])} sheet(s), "
            f"{len(manifest.get('files') or [])} file(s) in {manifest.get('store')}, {len(found)} fault(s)"
        )
        return bool(found)
    except (EvidenceError, OSError) as error:
        print(f"evidence: error - could not run: {error}")
        return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
