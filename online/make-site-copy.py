#!/usr/bin/env python3
"""Copies the quests into the website (LightningPiggy/website), where lightningpiggy.com/quests/ serves them.

    python3 online/make-site-copy.py "<website checkout>/public/quests"

The copy holds what the page needs: index.html, core.js, quests/, img/ and fonts/ (not dev/, the tests or
QUESTS.md), and a COPY.md that says where it comes from: this repository (REPO below) and the commit it was made
from. So the quests must be committed first, with nothing in online/ changed since (or the script stops); push that
commit too, so the link in COPY.md works. The design tool's leftovers are taken out of it (STRIP
below: a search tag, a design note and a live-reload hook; the sources keep them). It is made in a temporary
folder and checked first:
no file, line or file name in it may name this project's own files or folders (LOCAL below), the book
generator's functions and constants (read from generator/ each time), a local path, the design tool's name
(DEV below), or this computer's user name or this project's folder name (binary files are checked for these
last two and the design tool's name). If one does, the script stops, says where, and leaves the website's
folder as it was. Otherwise it replaces the website's folder, but only one this script made (it holds a
COPY.md).
"""
import ast
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
KEEP = ["index.html", "core.js", "quests", "img", "fonts"]

REPO = "https://github.com/LightningPiggy/activity-book"

COPY_MD = """# Lightning Piggy Quests (a copy)

A copy of the Lightning Piggy Quests for lightningpiggy.com. Don't edit the files here: change the quests in
their repository, which holds their sources, their tests and the book they come from, and make the copy again.

- Repository: {repo}
- Made from commit {commit}: {repo}/tree/{commit}

Everything runs in the browser: there are no accounts, and the nym, bolts and drawings are kept in
the browser's own storage (keys starting `lpq-`), on that device only. The page loads nothing from other
sites, and its fonts are served with it (fonts/README.md has their licences).
"""

# this project's own files and folders, and local paths
LOCAL = re.compile(
    r"(?<![\w.-])(generator|dev|cache|repos|venv)/"
    r"|(?<![\w.-])online/(?=quests/|dev/|[\w.-]+\.(?:js|py|md|html|mjs)\b)"
    r"|QUESTS\.md|make-site-copy|\bsetup\.sh\b|\w\.py\b|\w\.mjs\b"
    r"|\b(check_answers|build_lang|build_da|dev_page|lineart|book_\w+_gen|lang_(da|de|es))\b"
    r"|/Users/|/home/|/private/|/var/folders/|~/|file:/|\b[A-Za-z]:\\")
# this computer's user name and this project's folder name, found here each time (never written down)
PERSONAL = sorted({v for v in (pathlib.Path.home().name, HERE.parent.name) if len(v) > 2})
# the design tool's leftovers, taken out of the copy: (file, what, pattern, replacement); each must be found exactly once
STRIP = [
    ("index.html", "its search tag", r'<meta name="claude:search"[^>]*>\n', ""),
    ("index.html", "the design note in its styles", r"/\* VOICE occasion:.*?stacks on phones \*/\n", ""),
    ("core.js", "the live-reload hook", r"    const hot = root\.claude && root\.claude\.hot;\n    if \(hot && hot\.snapshot\) [^\n]*\n", ""),
    ("core.js", "the live-reload start", r"    if \(hot && hot\.ready\) hot\.ready\(start\); else start\(hot && hot\.data \|\| \{\}\);\n", "    start({});\n"),
]
DEV = re.compile(r"claude", re.I)  # nothing of the design tool may be left
PERSONAL_RE = re.compile("|".join(rf"(?<![^\W\d_]){re.escape(v)}(?![^\W\d_])" for v in PERSONAL) or r"(?!)", re.I)  # (?!): no names, no match


def source_commit():
    """The commit the copy is made from; stops if online/ isn't committed as it is."""
    def git(*args):
        r = subprocess.run(["git", "-C", str(HERE.parent), *args], capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"git {' '.join(args)}: {r.stderr.strip()}; the website's folder was left as it was")
        return r.stdout.strip()
    if git("status", "--porcelain", "--", HERE.name):
        sys.exit(f"{HERE.name}/ has changes that aren't committed: commit them first, so COPY.md can name the commit "
                 "the copy is made from; the website's folder was left as it was")
    return git("rev-parse", "HEAD")


def generator_names():
    """The book generator's own names: its functions with an underscore in their names and its constants
    (capitals, four or more), from generator/*.py and generator/new/*/page.py; less the names the quests'
    code declares itself."""
    gen = HERE.parent / "generator"
    names = set()
    for f in sorted(gen.glob("*.py")) + sorted(gen.glob("new/*/page.py")):
        for node in ast.parse(f.read_text(encoding="utf-8")).body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and "_" in node.name.strip("_"):
                names.add(node.name)
            targets = node.targets if isinstance(node, ast.Assign) else \
                [node.target] if isinstance(node, (ast.AnnAssign, ast.AugAssign)) else []
            for t in targets:
                names |= {n.id for n in ast.walk(t) if isinstance(n, ast.Name) and re.fullmatch(r"[A-Z][A-Z0-9_]{3,}", n.id)}
    own = set()
    for f in [HERE / "index.html", HERE / "core.js", *sorted((HERE / "quests").glob("*.js"))]:
        own |= set(re.findall(r"\b(?:const|let|var|function)\s+([A-Za-z_$][\w$]*)", f.read_text(encoding="utf-8")))
    names -= own
    return re.compile(r"\b(" + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")\b") if names else None


def leaks(root, gen):
    """Each file name, and each line of the text files, in root that names one of them; and any file whose
    bytes hold this computer's user name or this project's folder name."""
    def named(text):
        return bool(LOCAL.search(text) or (gen and gen.search(text)) or PERSONAL_RE.search(text) or DEV.search(text))
    found = []
    for f in sorted(root.rglob("*")):
        rel = f.relative_to(root).as_posix()
        if named(rel):
            found.append(f"{rel}: its name")
        if not f.is_file():
            continue
        data = f.read_bytes()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            if any(v.encode() in data for v in PERSONAL):
                found.append(f"{rel}: holds this computer's user name or this project's folder name")
            if re.search(DEV.pattern.encode(), data, re.I):
                found.append(f"{rel}: holds the design tool's name")
            continue
        found += [f"{rel}:{n}: {line.strip()[:120]}" for n, line in enumerate(text.splitlines(), 1) if named(line)]
    return found


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dest = pathlib.Path(sys.argv[1]).resolve()
    if dest.name != "quests" or dest.parent.name != "public":
        sys.exit(f"{dest}: expected a public/quests folder in the website checkout")
    if dest.exists() and not (dest / "COPY.md").is_file():
        sys.exit(f"{dest} exists and isn't a copy this script made (no COPY.md): not touching it")
    commit = source_commit()
    with tempfile.TemporaryDirectory() as tmp:
        new = pathlib.Path(tmp) / "quests"
        new.mkdir()
        for name in KEEP:
            src = HERE / name
            if src.is_dir():
                shutil.copytree(src, new / name, ignore=shutil.ignore_patterns(".DS_Store"))
            else:
                shutil.copy2(src, new / name)
        (new / "COPY.md").write_text(COPY_MD.format(repo=REPO, commit=commit), encoding="utf-8")
        for name, what, pattern, repl in STRIP:
            f = new / name
            text, n = re.subn(pattern, repl, f.read_text(encoding="utf-8"), flags=re.S)
            if n != 1:
                sys.exit(f"{name}: {what} was found {n} times, not once: update STRIP; the website's folder was left as it was")
            f.write_text(text, encoding="utf-8")
        bad = leaks(new, generator_names())
        if bad:
            sys.exit("the copy would name this project's own files, the generator's code, a local path or the design tool; the\n"
                     "website's folder was left as it was. Reword these in the sources, then make the copy again:\n  "
                     + "\n  ".join(bad))
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(new, dest)
    files = [p for p in dest.rglob("*") if p.is_file()]
    print(f"{dest}: {len(files)} files, {sum(p.stat().st_size for p in files) / 1e6:.1f} MB, from commit {commit}")


if __name__ == "__main__":
    main()
