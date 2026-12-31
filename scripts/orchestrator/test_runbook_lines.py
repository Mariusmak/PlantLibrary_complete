"""runbook_lines.py over a small checkout of real repositories: a new line, a carried line, a held line.

Nothing is stood in for: the tool reads the rig's queues with the driver's own parser and view.
"""

from __future__ import annotations

import contextlib
import io

import test_drive as rig
from test_drive import QUEUE, line

import runbook_lines

BOOK = "rework/PROMPTS_book.md"
FENCE = "```"


def entry(ident: str, wave: int, requires: str = "-", note: str = "Plan it.") -> list[str]:
    """A new line as a runbook writes it: the entry with its wave, then the line in a fence."""
    return [
        f"- **`{ident}`** (wave {wave}, slice `E-X1`; one batch; risk M). Place: at the end of the queue.",
        "",
        f"  {FENCE}",
        f"  | todo | {ident} | plan | opus | high | - | {requires} | {note} |",
        f"  {FENCE}",
    ]


class RunbookLines(rig.DriverCase):
    def setUp(self) -> None:
        super().setUp()
        path = self.root / QUEUE
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(("# Queue\n\n" + rig.HEAD).encode("utf-8"))

    def book(self, *rows: str, source: str = "") -> None:
        for name, body in ((BOOK, "\n".join(rows)), (runbook_lines.SOURCES["runbook"], source)):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_bytes((body + "\n").encode("utf-8"))

    def tool(self, *args: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = runbook_lines.main(["--root", str(self.root), "--runbook", BOOK, *args])
        return code, out.getvalue()

    def test_a_new_line_and_a_carried_line_pass_and_the_carried_one_is_put_together(self) -> None:
        self.queue(PyApp=[line("PY1-B01")], Server=[line("SV1-B01")])
        self.book(
            "| `S-FRAME` | Read it against {line} first. |",
            "| `S-OPEN` | Open choices: the recommended option. |",
            *entry("SV1-P70", 0, "SV1-B01"),
            "| `PY1-P05` | runbook | read again | `SV1-P70`* | SV1-P70* | `S-FRAME` |",
            source="  | todo | PY1-P05 | plan | opus | high | - | PY1-B01 | Plan the list. |",
        )
        code, said = self.tool("check")
        self.assertEqual(code, 0, said)
        self.assertIn("1 new lines, 1 carried lines; 0 stand in a queue", said)
        self.assertIn(f"runbook_lines: pass — 0 finding(s) over 2 lines of {BOOK}", said)
        code, said = self.tool("emit", "PY1-P05")
        self.assertEqual(code, 0, said)
        self.assertEqual(
            said.strip(),
            "| todo | PY1-P05 | plan | opus | high | - | SV1-P70* | Plan the list. Read it against SV1-P70 first. "
            "Open choices: the recommended option. |",
        )
        code, said = self.tool("placed")
        self.assertEqual(code, 0, said)
        self.assertIn("not in a queue yet (2): SV1-P70, PY1-P05", said)

    def test_a_line_that_requires_nothing_known_or_a_later_wave_is_a_finding(self) -> None:
        self.queue(PyApp=[line("PY1-B01")], Server=[line("SV1-B01")])
        self.book(*entry("SV1-P70", 0, "PY1-P71"), *entry("PY1-P71", 1, "PY1-P99"))
        code, said = self.tool("check")
        self.assertEqual(code, 1, said)
        self.assertIn("SV1-P70 (wave 0) requires PY1-P71 of a later wave", said)
        self.assertIn("PY1-P71 requires PY1-P99: no ", said)
        self.assertIn("runbook_lines: fail", said)

    def test_a_held_line_counts_as_open_so_what_waits_for_it_can_start(self) -> None:
        held = "| skip | SV1-B02 | batch | opus | high | - | - | {note} |"
        self.queue(Server=[held.format(note="held 2026-12-30 by the operator's order"), line("SV1-B03", requires="SV1-B02")])
        self.book(*entry("SV1-P70", 0))
        code, said = self.tool("check")
        self.assertEqual(code, 0, said)
        self.assertIn("no order of steps can start: none", said)
        # a line that is skipped for another reason stays skipped, and what requires it is named
        self.queue(Server=[held.format(note="not now"), line("SV1-B03", requires="SV1-B02")])
        code, said = self.tool("check")
        self.assertEqual(code, 0, said)
        self.assertIn("no order of steps can start: SV1-B03", said)

    def test_a_line_of_the_runbook_that_requires_a_held_line_itself_is_a_finding(self) -> None:
        """What dry-run says of it too: the held line may be replaced, and then it never comes back."""
        held = "| skip | SV1-B02 | batch | opus | high | - | - | {note} |"
        self.queue(Server=[held.format(note="held 2026-12-30 by the operator's order")])
        self.book(*entry("SV1-P70", 0), *entry("SV1-P71", 1, "SV1-B02"), *entry("SV1-P72", 1, "SV1-P70*"))
        code, said = self.tool("check")
        self.assertEqual(code, 1, said)
        self.assertIn("SV1-P71 can start only when a held line is set back, and dry-run says never: SV1-B02 is skipped", said)
        self.assertIn("fail — 1 finding(s)", said)
        self.queue(Server=[held.format(note="held 2026-12-30: replaced by SV1-B03"), line("SV1-B03")])
        code, said = self.tool("check")
        self.assertEqual(code, 0, said)

    def test_a_runbook_that_is_not_there_cannot_be_read(self) -> None:
        code, said = self.tool("check")
        self.assertEqual(code, 2, said)
        self.assertIn("runbook_lines: error — could not run: no runbook at", said)
