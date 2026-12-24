"""Read-only: parse the six queues with the driver's own parser and print the open lines."""
import sys
from pathlib import Path
ROOT = Path("G:/Programmierung/PlantLibrary")
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts" / "orchestrator"))
import suites  # noqa: E402
SUITES = ["PlantLibrary_PyApp", "PlantLibrary_Server", "PlantLibrary_SharedContracts", "PlantLibrary_Dashboard", "PlantLibrary_AndroidApp", "PlantLibrary_Workspace"]
show_all = len(sys.argv) > 1 and sys.argv[1] == "all"
for s in SUITES:
    repo = ROOT / s
    pk = suites.packages(repo)
    lines = suites.queue(s, repo)
    todo = [l for l in lines if l.state != "done"]
    print(f"== {s}: prefixes {dict(pk)}; {len(lines)} lines, {len(todo)} not done")
    for l in (lines if show_all else todo):
        print(f"  {l.status.split()[0]:5} {l.id:12} {l.kind:8} {l.model:6} {l.effort:5} locks={','.join(l.locks) or '-':28} req={','.join(l.requires) or '-'} :: {l.note[:150]}")
