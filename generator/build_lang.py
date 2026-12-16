"""Build a translated edition of the book: da (Danish), de (German), es (Spanish), or any lang_<code>.py.

Makes a translated copy of book.py (cache/book_<code>_gen.py) using the text in lang_<code>.py, then runs it.
lang_<code>.py has TR (each English string in book.py -> its translation) and SRC (bits of book.py code, such as
word lists, puzzle words and f-strings, replaced as code). Any English text in book.py with no translation yet is
listed, so new pages are not missed.

Run:  ./venv/bin/python build_lang.py de [output.pdf]
"""
import ast
import io
import os
import re
import runpy
import sys
import importlib
import tokenize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

KEEP = {"Title", "Body", "BodyB", "Lightning ", "Lightning Piggy", "Hodlnaut", "Schifty", "Craig", "Satoshi", "Hal",
        "Torogoz", "Kiki", "Rufus", "Toby", "Ubel Owl", "Lightning Piggy Love", "Quiz", "Design"}


def translate_source(code):
    mod = importlib.import_module("lang_" + code)
    SRC, TR = mod.SRC, mod.TR
    src = open(os.path.join(HERE, "book.py"), encoding="utf-8").read()
    return translate_text(src, SRC, TR, code)


def translate_text(src, SRC, TR, code="xx"):
    """Apply SRC (code swaps) and TR (string translations) to book source text; returns (src, missing)."""
    for old, new in SRC:
        if src.count(old) != 1:
            sys.exit(f"build_lang: this code in book.py has changed, update lang_{code}.SRC:\n{old[:200]}")
        src = src.replace(old, new)
    src = src.replace("SCR = os.path.dirname(os.path.abspath(__file__))", f"SCR = {HERE!r}", 1)
    # replace string literals (and implicitly joined groups of them) that have a translation
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    lines = src.splitlines(keepends=True)
    starts = [0]
    for ln in lines:
        starts.append(starts[-1] + len(ln))
    pos = lambda rc: starts[rc[0] - 1] + rc[1]  # noqa: E731
    groups, cur = [], []
    for t in toks:
        if t.type == tokenize.STRING:
            cur.append(t)
        elif t.type in (tokenize.NL, tokenize.COMMENT) and cur:
            continue
        elif cur:
            groups.append(cur)
            cur = []
    edits, missing = [], []
    for g in groups:
        val = "".join(ast.literal_eval(t.string) for t in g)
        if val in TR:
            edits.append((pos(g[0].start), pos(g[-1].end), repr(TR[val])))
        elif (re.search(r"[a-z]{3,} [a-z]{2,}", val) or re.fullmatch(r"[A-Z][a-z]+[a-z !?.:]*", val)) \
                and val not in KEEP and not g[0].string.startswith(('"""', "'''")) and "/" not in val \
                and not any(val in new for _, new in SRC):
            missing.append(val)
    for a, b, new in sorted(edits, reverse=True):
        src = src[:a] + new + src[b:]
    return src, missing


def main(code):
    src, missing = translate_source(code)
    if missing:
        print(f"build_lang: no {code} text yet for (shown in English):")
        for m in sorted(set(missing)):
            print("   ", repr(m))
    out = os.path.join(HERE, "cache", f"book_{code}_gen.py")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(src)
    return out


def build(code, out=None):
    gen = main(code)
    sys.argv = [gen] + ([out] if out else [])
    mod = runpy.run_path(gen, run_name="book_" + code)
    mod["build"]()


if __name__ == "__main__":
    if len(sys.argv) < 2 or not os.path.exists(os.path.join(HERE, f"lang_{sys.argv[1]}.py")):
        sys.exit("usage: build_lang.py <da|de|es> [output.pdf]")
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
