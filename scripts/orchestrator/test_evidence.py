"""The evidence store and the capture sets, in a scratch repository with real files.

    python -m unittest discover -s scripts/orchestrator        from the superproject
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import evidence
import test_drive
from test_drive import finished, git, line

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore[assignment]


@unittest.skipUnless(Image, "a contact sheet needs Pillow")
class Sets(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()
        self.repo = self.base / "PlantLibrary_PyApp"
        self.repo.mkdir()
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "start")
        self.store = self.base / "store"
        self.enterContext(mock.patch.dict(os.environ, {evidence.VARIABLE: str(self.store)}))
        self.enterContext(contextlib.chdir(self.repo))
        self.shots = self.repo / ".tmp" / "shots"
        self.picture("plants__full__light.png", (1600, 1000))
        self.picture("plants__full__dark__w1024.png", (1024, 3000))

    def picture(self, name: str, size: tuple[int, int]) -> None:
        path = self.shots / name
        path.parent.mkdir(parents=True, exist_ok=True)
        Image.new("RGB", size, "green").save(path)

    def call(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = evidence.main(args)
        return code, out.getvalue()

    def file(self, *more: str) -> tuple[int, str]:
        out = "implementation/P/validation/evidence"
        return self.call("file", "--row", "PY-T-01", "--from", str(self.shots), "--out", out, "--data", "generated", *more)

    def sets(self) -> list[Path]:
        return sorted((self.repo / "implementation/P/validation/evidence").glob("*"))

    def test_git_gets_sheet_and_manifest_and_the_store_the_files(self) -> None:
        (self.shots / "logs").mkdir()
        (self.shots / "logs/window.xml").write_text("<x/>")
        code, said = self.file("--tool", "Qt offscreen")
        self.assertEqual(code, 0, said)
        (folder,) = self.sets()
        self.assertRegex(folder.name, r"^PY-T-01-\d{8}-01$")
        self.assertEqual(sorted(p.name for p in folder.iterdir()), ["manifest.json", "sheet.jpg"])
        manifest = json.loads((folder / "manifest.json").read_text("utf-8"))
        kept = self.store / "PyApp" / folder.name
        self.assertEqual(manifest["store"], kept.as_posix())
        self.assertEqual((manifest["suite"], manifest["commit"]), ("PyApp", git(self.repo, "rev-parse", "HEAD")))
        files = {entry["file"]: entry for entry in manifest["files"]}
        self.assertEqual(set(files), {"logs/window.xml", "plants__full__dark__w1024.png", "plants__full__light.png"})
        dark = files["plants__full__dark__w1024.png"]
        self.assertEqual([dark[k] for k in evidence.PICTURE_KEYS], ["plants", "full", "dark", 1024, []])
        for name, entry in files.items():
            self.assertEqual((kept / name).read_bytes(), (self.shots / name).read_bytes())
            self.assertEqual((entry["size"], entry["sha256"]), ((kept / name).stat().st_size, evidence.digest(kept / name)))

    def test_no_run_writes_over_another(self) -> None:
        self.file()
        (self.store / "PyApp" / f"{self.sets()[0].name[:-2]}02").mkdir()  # taken in the store only
        self.file()
        first, second = self.sets()
        self.assertEqual((first.name[-2:], second.name[-2:]), ("01", "03"))

    def test_the_check_names_what_is_wrong(self) -> None:
        self.file()
        (folder,) = self.sets()
        kept = self.store / "PyApp" / folder.name
        (kept / "plants__full__light.png").write_bytes(b"another")
        (kept / "plants__full__dark__w1024.png").unlink()
        (kept / "more.png").write_bytes(b"x")
        (folder / "plants__full__light.png").write_bytes(b"x")
        (folder / "verdict.md").write_text("fine")
        code, said = self.call("check", str(folder))
        self.assertEqual(code, 1)
        for row in (
            "plants__full__light.png: does not belong in git, only in the store",
            "plants__full__light.png: the file in the store is another one",
            "plants__full__dark__w1024.png: not in the store",
            "more.png: in the store, not in the manifest",
        ):
            self.assertIn(row, said.splitlines())
        self.assertNotIn("verdict.md", said)
        self.assertEqual(self.call("check", str(self.shots))[0], 2)

    def test_forty_eight_pictures_a_sheet(self) -> None:
        for n in range(48):
            self.picture(f"p{n:02}__s__light.png", (160, 100))
        self.file()
        self.assertEqual(sorted(p.name for p in self.sets()[0].glob("*.jpg")), ["sheet-2.jpg", "sheet.jpg"])

    def test_a_store_in_a_repository_is_refused(self) -> None:
        for value in (str(self.repo / "evidence"), "evidence"):
            env = {evidence.VARIABLE: value}
            with mock.patch.dict(os.environ, env):
                self.assertEqual(self.call("where")[0], 2)
                evidence.announce(env)
            self.assertEqual(env, {})
        self.assertFalse((self.repo / "evidence").exists())

    def test_pictures_that_cannot_be_read_leave_nothing_behind(self) -> None:
        (self.shots / "broken.png").write_bytes(b"no picture")
        self.assertEqual(self.file()[0], 2)
        self.assertEqual(self.sets(), [])
        self.assertEqual(list(self.store.rglob("*")), [])


class Announced(test_drive.DriverCase):
    def test_sessions_and_gates_know_the_store_and_find_it_made(self) -> None:
        check = self.repo("PyApp") / "check.py"
        asks = "import os\nfrom pathlib import Path\n"
        asks += "p = os.environ['PLANTLIBRARY_EVIDENCE']\nassert Path(p).is_dir()\n"
        asks += "Path('.tmp/gate_saw').write_text(p)\n"
        check.write_text(asks + check.read_text("utf-8"), "utf-8")
        self.commit("PyApp", "the check asks")
        self.queue(PyApp=[line("PY1-B01")])
        self.acts("PY1-B01", finished("PY-V1-R-01"))
        code, out = self.drive("run")
        self.assertEqual(code, 0, out)
        store = (self.base / "evidence").as_posix()
        self.assertEqual((self.repo("PyApp") / ".tmp/gate_saw").read_text(), store)
        self.assertEqual(self.calls("PY1-B01")[0]["evidence"], store)


if __name__ == "__main__":
    unittest.main()
