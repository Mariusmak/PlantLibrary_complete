"""A PreToolUse hook of the driver's sessions: a command that deletes a whole tree names what it
deletes, in full, under a ``.tmp/`` folder of this project. Everything else goes through.

    python -I -S -B guard_delete.py <superproject>        the hook's JSON on stdin

Exit 0: nothing to say. Exit 2: refused; stderr says why, and what to write instead. ``drive.py``
puts it into the settings it passes to each session (``templates/settings.driver.json``) and tries
it before a session starts.

Refused, in Bash and in PowerShell, also inside ``bash -c``, ``cmd /c``, ``powershell -Command``,
``eval``, ``trap``, ``$(...)`` and a here-document that a shell reads:

- ``rm -r``, ``find ... -delete`` or ``-exec rm``, ``Remove-Item -Recurse``, ``rmdir /s``, ``del /s``,
  unless each target is a literal path below ``.tmp/`` of the superproject, of a suite or of one of
  their worktrees. A variable, a pattern, ``~``, ``.tmp`` itself, a worktree, the driver's own
  scratch: no. A relative path after a ``cd`` counts from both folders, since the ``cd`` can fail.
- a delete whose targets come out of a pipe (``| xargs rm``, ``| Remove-Item``).
- the git and docker commands of the deny list in the forms its patterns miss (``git -C x push``,
  ``docker compose down --remove-orphans -v``).
- a command with a delete in it that this script cannot read.

It is a guard against an accident, not against intent: a script file or ``python -c`` is not read.
Standard library, and few modules of it: it runs before every shell command.
"""

import json
import os
import re
import sys

# Nothing of this in the command: nothing to look at.
QUICK = re.compile(
    r"\b(?:rm|rmdir|rd|ri|del|erase|unlink|git|docker|docker-compose)\b"
    r"|remove-item|-delete\b|\.delete\(|::delete|encodedcommand|\s-enc?\b",
    re.I,
)
# A delete of a tree, for a command that cannot be taken apart.
DANGER = re.compile(
    r"\brm\s+(?:-\S+\s+)*(?:-\w*r|--r)|\s-delete\b|remove-item\b[^\n]*\s-r|\b(?:rmdir|rd|del|erase)\s+/"
    r"|xargs\b[^\n]*\brm|-exec\w*\s+rm\b|\bri\b[^\n]*\s-r",
    re.I,
)
REMOVERS = {"rm", "rmdir", "unlink", "rd", "ri", "del", "erase", "remove-item"}
SHELLS = {"bash", "sh", "dash", "zsh"}
WRAPPERS = {"sudo", "command", "builtin", "env", "time", "nice", "nohup", "timeout", "exec", "stdbuf", "busybox", "winpty"}
KEYWORDS = {"{", "}", "if", "then", "elif", "else", "do", "while", "until", "!", "time", "return", "="}
PS_VALUES = ("include", "exclude", "filter", "erroraction", "ea", "errorvariable", "ev", "warningaction", "wa", "stream", "credential", "outvariable", "ov")
HOW = (
    "Write each target in full, as a literal path below .tmp/ of this repository, for example "
    "`rm -rf .tmp/<batch>/<folder>`: no variable, no pattern, no `cd` before a relative path, not .tmp itself. "
    "A tracked folder goes with `git rm -r <path>`, a worktree with `git worktree remove <path>`, single files with "
    "`rm <file>`. Caches and other generated folders outside .tmp/ stay. Do not delete it another way: what has to "
    "go and cannot be written so is a line of your report."
)


class Refused(Exception):
    pass


class Unreadable(Exception):
    pass


class Word:
    __slots__ = ("glob", "quoted", "text", "var")

    def __init__(self, text="", var=False, glob=False, quoted=False):
        self.text, self.var, self.glob, self.quoted = text, var, glob, quoted


class Command:
    __slots__ = ("piped", "stdin", "words")

    def __init__(self, piped=False):
        self.words, self.piped, self.stdin = [], piped, None


# ------------------------------------------------------------------------------ Bash


class Bash:
    """Takes a Bash text apart into its simple commands, the nested ones included."""

    def __init__(self, text):
        self.s, self.i, self.n = text, 0, len(text)
        self.out = []
        self.waiting = []  # here-documents whose text begins after this line

    def block(self, closer=""):
        """Commands up to ``closer``, or to the end of the text."""
        command, word, after, cases = Command(), None, "", 0
        s = self.s

        def end_word():
            nonlocal word, after, cases
            if word is None:
                return
            if after == "<<":
                self.waiting.append((command, word.text, word.quoted))
            elif after == "<<<":
                command.stdin = word.text
            elif not after:
                if not command.words and word.text in ("case", "esac"):
                    cases = max(0, cases + (1 if word.text == "case" else -1))
                if word.glob == "{":
                    word.glob = word.text not in ("{", "{}")
                command.words.append(word)
            word, after = None, ""

        def end_command(piped=False):
            nonlocal command
            end_word()
            if command.words:
                self.out.append(command)
            command = Command(piped)

        while self.i < self.n:
            c = s[self.i]
            two = s[self.i : self.i + 2]
            if c == closer and not (c == ")" and cases):
                end_command()
                self.i += 1
                return
            if c in " \t\r":
                end_word()
                self.i += 1
            elif c == "\n":
                end_command()
                self.i += 1
                self.here_documents()
            elif c == "#" and word is None:
                end = s.find("\n", self.i)
                self.i = self.n if end < 0 else end
            elif two in ("&>", "<(", ">(") or c in "<>":
                if two in ("<(", ">("):
                    word = word or Word()
                    word.var = True
                    self.i += 2
                    self.block(")")
                    continue
                if word is not None and word.text.isdigit() and not word.quoted:
                    word = None
                end_word()
                found = re.compile(r"<<<|<<-?|&>>?|[<>]+[&|]?").match(s, self.i)
                self.i = found.end()
                after = found[0].rstrip("-") if found[0].startswith("<<") else ">"
            elif c in ";&|()":
                if c == "(":
                    end_command()
                    self.i += 1
                    self.block(")")
                    continue
                self.i += 2 if two in ("&&", "||", ";;", "|&") else 1
                end_command(piped=c == "|" and two != "||")
            else:
                word = word or Word()
                self.piece(word, c)
        if closer:
            raise Unreadable(f"no closing {closer}")
        end_command()

    def piece(self, word, c):
        """One character or one quoted part of a word."""
        s = self.s
        if c == "\\":
            follows = s[self.i + 1 : self.i + 2]
            self.i += 2
            if follows == "\r" and s[self.i : self.i + 1] == "\n":
                self.i += 1
            elif follows != "\n":
                word.text += follows
        elif c == "'":
            word.text += self.until("'")
            word.quoted = True
        elif c == '"':
            self.i += 1
            word.quoted = True
            while True:
                if self.i >= self.n:
                    raise Unreadable('no closing "')
                c = s[self.i]
                if c == '"':
                    self.i += 1
                    return
                if c == "\\" and s[self.i + 1 : self.i + 2] in ("\\", '"', "$", "`", "\n"):
                    word.text += s[self.i + 1].strip("\n")
                    self.i += 2
                elif c in "$`":
                    self.expansion(word, c)
                else:
                    word.text += c
                    self.i += 1
        elif c in "$`":
            self.expansion(word, c)
        else:
            if c in "*?[":
                word.glob = True
            elif c == "{" and not word.glob:
                word.glob = "{"
            word.text += c
            self.i += 1

    def expansion(self, word, c):
        s = self.s
        start = self.i
        follows = s[self.i + 1 : self.i + 2]
        if c == "`":
            end = self.i + 1
            while end < self.n and s[end] != "`":
                end += 2 if s[end] == "\\" else 1
            if end >= self.n:
                raise Unreadable("no closing `")
            self.nested(s[self.i + 1 : end])
            self.i = end + 1
        elif s.startswith("$((", self.i):
            depth, end = 0, self.i + 1
            while end < self.n:
                depth += {"(": 1, ")": -1}.get(s[end], 0)
                end += 1
                if not depth:
                    break
            self.i = end
        elif follows == "(":
            self.i += 2
            self.block(")")
        elif follows == "{":
            depth, end = 0, self.i + 1
            while end < self.n:
                depth += {"{": 1, "}": -1}.get(s[end], 0)
                end += 1
                if not depth:
                    break
            if depth:
                raise Unreadable("no closing }")
            inner = s[self.i + 2 : end - 1]
            if "$(" in inner or "`" in inner:
                self.nested('"' + inner.replace('"', "") + '"')
            self.i = end
        elif follows == "'" and not self.in_quotes(word):
            self.i += 1
            end = self.i + 1
            while end < self.n and s[end] != "'":
                end += 2 if s[end] == "\\" else 1
            word.text += s[self.i + 1 : end]
            word.quoted = True
            self.i = end + 1
            return
        elif re.match(r"[\w@*#?$!-]", follows):
            self.i += 2
        else:
            word.text += c
            self.i += 1
            return
        word.var = True
        word.text += s[start : self.i]

    def in_quotes(self, word):
        """Inside double quotes ``$'`` is two plain characters; there the word is quoted already."""
        return word.quoted

    def nested(self, text):
        inner = Bash(text)
        inner.block()
        self.out += inner.out

    def until(self, mark):
        end = self.s.find(mark, self.i + 1)
        if end < 0:
            raise Unreadable(f"no closing {mark}")
        text = self.s[self.i + 1 : end]
        self.i = end + 1
        return text

    def here_documents(self):
        waiting, self.waiting = self.waiting, []
        for command, mark, quoted in waiting:
            rows = []
            while self.i < self.n:
                end = self.s.find("\n", self.i)
                end = self.n if end < 0 else end
                row = self.s[self.i : end]
                self.i = min(end + 1, self.n)
                if row.strip("\t\r") == mark:
                    break
                rows.append(row)
            command.stdin = "\n".join(rows)
            if not quoted:
                for found in re.finditer(r"(?<!\\)\$\((?!\()", command.stdin):
                    inner = Bash(command.stdin)
                    inner.i = found.end()
                    inner.block(")")
                    self.out += inner.out


# ------------------------------------------------------------------------ PowerShell


class PowerShell:
    """The same for a PowerShell text. What stands in brackets is a value nobody can read here."""

    def __init__(self, text):
        self.s, self.i, self.n = text, 0, len(text)
        self.out = []

    def block(self, closer=""):
        command, word, skip = Command(), None, False
        s = self.s

        def end_word():
            nonlocal word, skip
            if word is not None:
                if not skip:
                    command.words.append(word)
                word, skip = None, False

        def end_command(piped=False):
            nonlocal command
            end_word()
            if command.words:
                self.out.append(command)
            command = Command(piped)

        while self.i < self.n:
            c = s[self.i]
            two = s[self.i : self.i + 2]
            if c == closer:
                end_command()
                self.i += 1
                return
            if two == "<#":
                end = s.find("#>", self.i)
                self.i = self.n if end < 0 else end + 2
            elif two in ("@'", '@"'):
                end = s.find("\n" + two[::-1], self.i)
                if end < 0:
                    raise Unreadable("no end of a here-string")
                word = word or Word(quoted=True)
                word.text += s[self.i + 2 : end]
                word.var = word.var or (two == '@"' and "$" in word.text)
                self.i = end + 3
            elif c in " \t\r,":
                end_word()
                self.i += 1
            elif c == "#" and word is None:
                end = s.find("\n", self.i)
                self.i = self.n if end < 0 else end
            elif c == ">":
                if word is not None and word.text in ("1", "2", "3", "4", "5", "6", "*"):
                    word = None
                end_word()
                found = re.compile(r">+(&\d)?").match(s, self.i)
                self.i = found.end()
                skip = not found[1]
            elif c in ";|&\n":
                self.i += 2 if two in ("&&", "||") else 1
                end_command(piped=c == "|" and two != "||")
            elif c == "{":
                word = word or Word()
                word.var = True
                self.i += 1
                self.block("}")
                end_word()
            elif c == "(" or two in ("@(", "$(", "@{"):
                word = word or Word()
                word.var = True
                self.i += 1 if c == "(" else 2
                self.block("}" if two == "@{" else ")")
            elif c in ")}":
                self.i += 1
                end_command()
            else:
                word = word or Word()
                self.piece(word, c)
        if closer:
            raise Unreadable(f"no closing {closer}")
        end_command()

    def piece(self, word, c):
        s = self.s
        if c == "`":
            follows = s[self.i + 1 : self.i + 2]
            self.i += 3 if s[self.i + 1 : self.i + 3] == "\r\n" else 2
            word.text += follows.strip("\r\n")
        elif c == "'":
            word.quoted = True
            while True:
                end = s.find("'", self.i + 1)
                if end < 0:
                    raise Unreadable("no closing '")
                word.text += s[self.i + 1 : end]
                self.i = end + 1
                if s[self.i : self.i + 1] != "'":
                    break
                word.text += "'"
        elif c == '"':
            word.quoted = True
            self.i += 1
            while True:
                if self.i >= self.n:
                    raise Unreadable('no closing "')
                c = s[self.i]
                if c == '"' and s[self.i + 1 : self.i + 2] != '"':
                    self.i += 1
                    break
                if c in '`"':
                    word.text += s[self.i + 1 : self.i + 2]
                    self.i += 2
                elif s.startswith("$(", self.i):
                    word.var = True
                    self.i += 2
                    self.block(")")
                else:
                    word.var = word.var or bool(re.match(r"\$[\w{:?$^]", s[self.i : self.i + 2]))
                    word.text += c
                    self.i += 1
        else:
            word.var = word.var or c == "$"
            word.text += c
            self.i += 1
        word.glob = word.glob or any(mark in word.text for mark in "*?[")


# ------------------------------------------------------------------------------- cmd


def cmd_commands(text):
    """``cmd /c`` has few signs: ``&``, ``|``, quotes, ``%NAME%``."""
    out = []
    for part in re.split(r"[&|\n]+", text):
        command = Command()
        for quoted, plain in re.findall(r'"([^"]*)"|([^\s",;=]+)', part):
            raw = quoted or plain.replace("^", "")
            command.words.append(Word(raw, "%" in raw or "$" in raw or "!" in raw, "*" in raw or "?" in raw, bool(quoted)))
        if command.words:
            out.append(command)
    return out


# ----------------------------------------------------------------------- the targets


def under(path, folder):
    path, folder = os.path.normcase(os.path.normpath(path)), os.path.normcase(os.path.normpath(folder))
    return path.startswith(folder.rstrip("\\/") + os.sep)


def git_folder(repo):
    """The git data of a working tree: its ``.git`` folder, or the one its ``.git`` file names."""
    path = os.path.join(repo, ".git")
    if os.path.isfile(path):
        with open(path, encoding="utf-8", errors="replace") as f:
            path = os.path.join(repo, f.read().partition("gitdir:")[2].strip())
    return os.path.normpath(path)


class Guard:
    def __init__(self, root, cwd):
        data = git_folder(root)
        marks = data.replace("\\", "/").split("/.git/worktrees/")
        self.root = os.path.normpath(marks[0]) if len(marks) > 1 else os.path.normpath(root)
        self.places = [cwd]  # where a relative path may start: a `cd` can fail
        self.lost = False  # after a `cd` to a place that cannot be read

    # ---- one path

    def place(self, path):
        """Why this absolute path must not go; empty when it may."""
        repo = os.path.dirname(path)
        while not os.path.lexists(os.path.join(repo, ".git")):
            if os.path.dirname(repo) == repo:
                return "is in none of the project's repositories"
            repo = os.path.dirname(repo)
        if not under(git_folder(repo), self.root):
            return "is in another project"
        if not under(path, os.path.join(repo, ".tmp")):
            return "is not below a .tmp/ folder"
        if not under(os.path.realpath(path), os.path.realpath(os.path.join(repo, ".tmp"))):
            return "leads out of .tmp/ through a link"
        own = os.path.join(self.root, ".tmp", "orchestrator")
        if under(path, own) or under(os.path.join(path, "x"), own):
            return "is the driver's own scratch"
        for tree in self.worktrees():
            if under(os.path.join(tree, "x"), path):
                return "is or holds a git worktree"
        return ""

    def worktrees(self):
        homes = [os.path.join(self.root, ".git")]
        homes += [os.path.join(self.root, ".git", "modules", n) for n in listed(os.path.join(homes[0], "modules"))]
        homes += [os.path.join(self.root, n, ".git") for n in listed(self.root) if n.startswith("PlantLibrary_")]
        for home in homes:
            for name in listed(os.path.join(home, "worktrees")):
                try:
                    with open(os.path.join(home, "worktrees", name, "gitdir"), encoding="utf-8") as f:
                        yield os.path.dirname(f.read().strip())
                except OSError:
                    continue

    def absolute(self, text, msys):
        """The places a literal path can mean."""
        path = text.replace("\\", "/")
        if msys:
            path = re.sub(r"^/([A-Za-z])(?=/|$)", r"\1:", path)
            if path.startswith("/"):
                return ["/"]  # of the Git installation, or /tmp
        if re.match(r"^[A-Za-z]:/", path):
            return [os.path.normpath(path)]
        if path.startswith("/") or re.match(r"^[A-Za-z]:", path):
            return ["/"]
        if self.lost:
            raise Refused("is a relative path after a `cd` that cannot be read")
        return [os.path.normpath(os.path.join(place, path)) for place in self.places]

    def target(self, what, word, msys):
        why = ""
        if word.var:
            why = "holds a variable or a value that is only known when it runs"
        elif not word.text.strip():
            why = "is empty"
        elif word.glob:
            why = "is a pattern"
        elif word.text.startswith("~"):
            why = "is in the home folder"
        else:
            try:
                for path in self.absolute(word.text, msys):
                    why = why or self.place(path)
            except Refused as error:
                why = str(error)
        if why:
            raise Refused(f"`{what}`: the target {word.text[:120]!r} {why}. {HOW}")

    def targets(self, what, words, msys):
        if not words:
            raise Refused(f"`{what}` names no target. {HOW}")
        for word in words:
            self.target(what, word, msys)

    def moves(self, word, msys):
        if word is None or word.var or word.glob or word.text.startswith(("~", "-")):
            self.lost = True
            return
        try:
            self.places += [path for path in self.absolute(word.text, msys) if path not in self.places]
        except Refused:
            pass

    # ---- the commands

    def bash(self, text):
        parser = Bash(text)
        parser.block()
        for command in parser.out:
            self.one(command, "bash")

    def powershell(self, text):
        if re.search(r"Directory\]::Delete\s*\(|\.Delete\(\s*\$true", text, re.I):
            raise Refused(f"a delete through .NET cannot be checked: use Remove-Item. {HOW}")
        parser = PowerShell(text)
        parser.block()
        for command in parser.out:
            self.one(command, "powershell")

    def cmd(self, text):
        for command in cmd_commands(text):
            self.one(command, "cmd")

    def one(self, command, shell):
        words = list(command.words)
        while words:
            text = words[0].text
            if shell == "bash" and re.match(r"^\w+\+?=", text):
                words.pop(0)
            elif shell == "powershell" and len(words) > 1 and words[1].text in ("=", "+=") and words[0].var:
                del words[:2]
            elif text in KEYWORDS:
                words.pop(0)
            elif name_of(words[0]) in WRAPPERS:
                words.pop(0)
                while words and re.match(r"^(-.*|\d+(\.\d+)?[smhd]?|\w+=.*)$", words[0].text):
                    words.pop(0)
            else:
                break
        if not words or words[0].text in ("for", "select", "case", "function"):
            return
        name, args, msys = name_of(words[0]), words[1:], shell == "bash"
        texts = [word.text for word in args]
        if name in ("cd", "chdir", "pushd", "popd", "set-location", "sl", "push-location", "pop-location"):
            where = [w for w in args if w.text.lower() not in ("/d", "--", "-path", "-literalpath")]
            self.moves(where[0] if where else None, msys)
        elif name in REMOVERS and (shell == "cmd" or any(re.match(r"^/{1,2}[sS]$", t) for t in texts)):
            if any(re.match(r"^/{1,2}s$", t, re.I) for t in texts):
                self.targets(f"{name} /s", [w for w in args if not re.match(r"^/{1,2}\w$", w.text)], msys)
        elif name in REMOVERS and shell == "powershell":
            self.remove_item(name, args, command.piped)
        elif name == "rm":
            self.rm(args)
        elif name == "find":
            self.find(args, msys)
        elif name in ("xargs", "parallel"):
            if any(name_of(w) in REMOVERS or DANGER.search(w.text) for w in args):
                raise Refused(f"`{name} rm` takes its targets from a pipe. {HOW}")
        elif name in SHELLS:
            at = next((i for i, w in enumerate(args) if re.match(r"^-\w*c$", w.text)), None)
            if at is not None and at + 1 < len(args):
                self.bash(args[at + 1].text)
            elif command.stdin and all(t.startswith("-") for t in texts):
                self.bash(command.stdin)
        elif name == "eval":
            self.bash(" ".join(texts))
        elif name == "trap" and args:
            self.bash(texts[0])
        elif name == "cmd":
            at = next((i for i, t in enumerate(texts) if re.match(r"^/{1,2}[ck]$", t, re.I)), None)
            if at is not None:
                rest = args[at + 1 :]
                quoted = len(rest) == 1
                self.cmd(rest[0].text if quoted else " ".join(f'"{w.text}"' if w.quoted else w.text for w in rest))
        elif name in ("powershell", "pwsh"):
            if any(re.match(r"^-e(nc|ncodedcommand|c)?$", t, re.I) for t in texts):
                raise Refused("an encoded command cannot be read: write the command itself.")
            if not any(re.match(r"^-f(ile)?$", t, re.I) for t in texts):
                at = next((i for i, t in enumerate(texts) if re.match(r"^-c(o(m(m(a(n(d)?)?)?)?)?)?$", t, re.I)), None)
                rest = texts[at + 1 :] if at is not None else [t for t in texts if not t.startswith("-")]
                self.powershell(" ".join(rest))
        elif name == "git":
            git_command(args)
        elif name in ("docker", "docker-compose"):
            docker_command(name, texts)

    def rm(self, args):
        ends = next((i for i, w in enumerate(args) if w.text == "--"), len(args))
        options = [w for w in args[:ends] if w.text.startswith("-")]
        if any(re.match(r"^(-[A-Za-z]*[rR]|--r)", w.text) or w.var for w in options):
            words = [w for w in args[:ends] if not w.text.startswith("-") or w.text == ""]
            self.targets("rm -r", words + args[ends + 1 :], True)

    def find(self, args, msys):
        at = next((i for i, w in enumerate(args) if not w.quoted and re.match(r"^(-[^HLPOD]|-.{2,}|\(|!)", w.text)), len(args))
        does = args[at:]
        deletes = any(w.text == "-delete" for w in does)
        for i, word in enumerate(does[:-1]):
            if word.text in ("-exec", "-execdir", "-ok", "-okdir"):
                run = does[i + 1 :]
                deletes = deletes or name_of(run[0]) in REMOVERS or any(DANGER.search(w.text) for w in run)
                deletes = deletes or (name_of(run[0]) in SHELLS and any(re.search(r"\brm\b", w.text) for w in run))
        if deletes:
            self.targets("find ... -delete", [w for w in args[:at] if not w.text.startswith("-")], msys)

    def remove_item(self, name, args, piped):
        recurse, words, i = False, [], 0
        while i < len(args):
            word = args[i]
            i += 1
            if word.quoted or not word.text.startswith("-"):
                words.append(word)
                continue
            option, colon, value = word.text[1:].lower().partition(":")
            if option and "recurse".startswith(option) or option in ("rf", "fr"):
                recurse = recurse or value != "$false"
            elif option in ("path", "literalpath", "lp", "pspath"):
                if colon:
                    words.append(Word(word.text.partition(":")[2], word.var, word.glob))
            elif option in PS_VALUES and not colon:
                i += 1
        if recurse:
            self.targets(f"{name} -Recurse", words, False)
        elif piped and not words:
            raise Refused(f"`{name}` takes its targets from a pipe. {HOW}")


def name_of(word):
    name = re.split(r"[\\/]", word.text)[-1].lower()
    return name[:-4] if name.endswith((".exe", ".cmd")) else name


def listed(folder):
    try:
        return os.listdir(folder)
    except OSError:
        return []


def git_command(args):
    """The deny list's git commands, behind ``git``'s own options too."""
    texts = [word.text for word in args]
    while texts and texts[0].startswith("-"):
        del texts[: 2 if texts[0] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else 1]
    if not texts:
        return
    verb, rest = texts[0], texts[1:]
    short = "".join(t[1:] for t in rest if re.match(r"^-\w+$", t))
    bad = {
        "push": True,
        "stash": not (rest and rest[0] in ("list", "show")),
        "rebase": True,
        "filter-branch": True,
        "restore": True,
        "clean": not ("n" in short or "--dry-run" in rest),
        "commit": "--amend" in rest,
        "reset": "--hard" in rest,
        "checkout": "--" in rest or any(t.startswith(".") for t in rest),
        "branch": "D" in short or "d" in short or "--delete" in rest,
        "gc": any(t.startswith("--prune") for t in rest),
    }
    if bad.get(verb):
        why = "the driver pushes, after its own checks" if verb == "push" else "it can lose work that is not yours"
        raise Refused(f"`git {verb}` in this form is not for a session: {why}. Leave it, and say in your report what you needed it for.")


def docker_command(name, texts):
    words = [t for t in texts if not t.startswith("-")]
    first, second = [*words, "", ""][:2]
    compose = name == "docker-compose" or "compose" in words[:3]
    bad = (
        (first in ("volume", "image") and second in ("rm", "remove", "prune"))
        or first == "rmi"
        or (first == "system" and second == "prune")
        or (compose and "down" in words and any(re.match(r"^(-v|--volumes|--rmi)", t) for t in texts))
        or (compose and "rm" in words and any(re.match(r"^-\w*v|--volumes", t) for t in texts))
    )
    if bad:
        raise Refused(
            "a docker volume or image is never removed by a session: that is the operator's. `docker compose stop` "
            "ends the containers and keeps the data."
        )


def judge(root, tool, command, cwd):
    """Why the command is refused; empty when it may run."""
    if not QUICK.search(command):
        return ""
    guard = Guard(root, cwd)
    try:
        (guard.powershell if tool == "PowerShell" else guard.bash)(command)
    except Refused as error:
        return str(error)
    except Exception as error:  # a form this script does not know, or a fault of its own
        if DANGER.search(command):
            return f"this command deletes, and the guard cannot read it ({error}): give the delete a command of its own. {HOW}"
    return ""


def main():
    try:
        call = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        command = call["tool_input"].get("command") or ""
        why = judge(sys.argv[1], call["tool_name"], command, call.get("cwd") or os.getcwd())
    except Exception as error:
        why = f"the guard could not read this tool call: {type(error).__name__}: {error}"
    if why:
        sys.stderr.buffer.write(f"Refused by the driver's guard (hooks/guard_delete.py): {why}\n".encode())
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
