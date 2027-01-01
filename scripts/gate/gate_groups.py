"""Which test files share a pytest process (``[step.together]`` in a suite's ``gate.toml``; head of ``gate.py``).

A process costs its start, the import of the app and its end, whatever it runs. A file may share one unless it
loads a module of ``not_importing``: for the PyApp its main window, since windows of several files in one process end
it (F-PY1-B61-06). The gate reads that from the sources, it imports nothing. Followed are the imports a process
makes on its own, those at the level of a module, and all imports of the test tree, those in a function too,
for a test runs its functions. What stays unseen, such as a module named in a string, costs time and no verdict:
a group that is not green is run again file by file.
"""

from __future__ import annotations

import ast
import re
from collections.abc import Collection, Iterator, Sequence
from pathlib import Path, PurePosixPath

FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)


def _nodes(tree: ast.Module, whole: bool) -> Iterator[ast.AST]:
    todo: list[ast.AST] = [tree]
    while todo:
        node = todo.pop()
        if isinstance(node, ast.If) and "TYPE_CHECKING" in ast.unparse(node.test):
            todo += node.orelse  # the rest is for the type checker
            continue
        yield node
        if whole or not isinstance(node, FUNCTIONS):
            todo += ast.iter_child_nodes(node)


class Imports:
    """The modules below ``root`` that files load. Each source is read once, and only when a file comes to it."""

    def __init__(self, root: Path, tests: Sequence[str]) -> None:
        self.root = root
        self.tests = tests  # folders, or files, whose functions count; as every path here "a/b.py" from the root
        self.here = {entry.name.removesuffix(".py") for entry in root.iterdir()}
        self.found: dict[str, str | None] = {}

    def module(self, name: str) -> str | None:
        """The file of the module ``name``, or None for one that is not below the root."""
        if name.partition(".")[0] not in self.here:
            return None
        if name not in self.found:
            path = name.replace(".", "/")
            places = (f"{path}/__init__.py", f"{path}.py")
            self.found[name] = next((place for place in places if (self.root / place).is_file()), None)
        return self.found[name]

    def _direct(self, path: str) -> set[str]:
        """What ``path`` itself imports, and its packages."""
        package = path.split("/")[:-1]
        whole = any(path == tests or path.startswith(f"{tests}/") for tests in self.tests)
        names: set[str] = set()
        for node in _nodes(ast.parse((self.root / path).read_bytes()), whole):
            if isinstance(node, ast.Import):
                names.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                above = package[: len(package) - node.level + 1] if node.level else []
                base = ".".join([*above, *filter(None, [node.module])])
                names.update(f"{base}.{alias.name}" if base else alias.name for alias in node.names)
        whole_names = {name[: dot.start()] for name in names for dot in re.finditer(r"\.|$", name)}
        return {file for name in whole_names if (file := self.module(name))}

    def loading(self, files: Collection[str], modules: Collection[str]) -> set[str]:
        """Those of ``files`` that come, or whose ``conftest.py`` does, to one of ``modules``. A source that cannot
        be read counts as one that does: its file runs as it always did."""
        reached = set(modules)
        by: dict[str, set[str]] = {}  # module -> what imports it
        todo = list(files)
        seen = set(files)
        while todo:
            path = todo.pop()
            try:
                direct = self._direct(path)
            except (SyntaxError, ValueError, RecursionError):
                reached.add(path)
                continue
            if path in files:
                above = (f"{folder.as_posix()}/conftest.py".removeprefix("./") for folder in PurePosixPath(path).parents)
                direct.update(conftest for conftest in above if (self.root / conftest).is_file())
            for other in direct:
                by.setdefault(other, set()).add(path)
            todo += direct - seen
            seen |= direct
        todo = list(reached)
        while todo:
            new = by.get(todo.pop(), set()) - reached
            reached |= new
            todo += new
        return reached & set(files)


def in_groups(files: Collection[str], size: int) -> list[list[str]]:
    """By name, ``size`` to a group, and none of one file: the same tree gives the same groups on each run, so
    that a red of a group can be looked for."""
    ordered = sorted(files)
    groups = [ordered[start : start + size] for start in range(0, len(ordered), size)]
    return [group for group in groups if len(group) > 1]
