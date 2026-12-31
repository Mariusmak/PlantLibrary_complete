"""Read-only: the driver's own View over the six real queues with the runbook's 64 lines appended in memory.
Prints the open lines that no order of steps could start (drive.View.dead_ends)."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ROOT = Path("G:/Programmierung/PlantLibrary")
sys.path.insert(0, str(ROOT / "scripts" / "orchestrator"))
sys.path.insert(0, str(Path(__file__).parent))
import suites, drive  # noqa: E402
import runbook_lines as rb  # noqa: E402

real_packages, real_queue = suites.packages, suites.queue
def packages(root):
    table = dict(real_packages(root))
    for prefix, (owner, package, _by) in rb.NEW_PREFIXES.items():
        if root.name == f"PlantLibrary_{owner}":
            table[prefix] = f"implementation/{package}"
    return table
def queue(suite, root):
    text = (root / suites.QUEUE).read_text(encoding="utf-8")
    text += "\n" + "\n".join(item["line"] for item in rb.LINES[suite]) + "\n"
    return suites.parse_queue(suite, text, packages(root))
suites.packages, suites.queue = packages, queue

class Cfg:
    root = ROOT
    def repo(self, suite): return ROOT / f"PlantLibrary_{suite}"
    def suites(self): return list(rb.LINES)

view = drive.View(Cfg(), {"lanes": {}})
print("queue errors:", view.errors)
mine = {i["id"] for its in rb.LINES.values() for i in its}
dead = view.dead_ends()
print("dead ends among the runbook's lines:", {k: v for k, v in dead.items() if k in mine})
print("dead ends among today's lines:", {k: v for k, v in dead.items() if k not in mine})
todo = [l for q in view.queues.values() for l in q if l.state == "todo"]
print(len(todo), "open lines in the six queues with the runbook's lines")
