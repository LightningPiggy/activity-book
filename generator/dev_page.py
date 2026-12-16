"""Try out a new book page on its own, in any language, before it is merged into book.py.

A new page lives in new/<id>/:
  page.py      constants + page function(s) + answers_<id>() + check_<id>(), written as if they were
               part of book.py (use its helpers: header, para, tip, label_box, bolt, coin, hero_img, end_page...)
  meta.json    {"pages": ["page_x"], "answers": [["Answer title", "answers_x"]]}
  tr_da.py, tr_de.py, tr_es.py   TR = {english: translation}; optional SRC = [(old_code, new_code)]

Run:  ./venv/bin/python dev_page.py <id> [en|da|de|es|all]
Writes new/<id>/out/<lang>.pdf and <lang>-p1.png, ... (the page(s), then a sample answers page), runs
check_<id>() if page.py defines it, and lists any English text with no translation.
"""
import importlib
import importlib.util
import json
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_lang  # noqa: E402

MARK = "# ------------------------------------------------------------------ assemble"


def load_tr(path):
    if not os.path.exists(path):
        return {}, []
    spec = importlib.util.spec_from_file_location("tr", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return getattr(m, "TR", {}), getattr(m, "SRC", [])


def source(pid, meta):
    book = open(os.path.join(HERE, "book.py"), encoding="utf-8").read()
    page = open(os.path.join(HERE, "new", pid, "page.py"), encoding="utf-8").read()
    ans = ", ".join(f"({t!r}, {f})" for t, f in meta.get("answers", []))
    dev = (f"\n\ndef _dev_answers(c):\n"
           f"    y = header(c, \"Answers (part 4)\", kind=\"You did it!\")\n"
           f"    for t, f in [{ans}]:\n"
           f"        y = ans_title(c, M, y, t)\n"
           f"        y = para(c, f(), M, y, W - 2 * M, \"Body\", 11.5) - 8\n"
           f"    end_page(c)\n\n\n")
    assert book.count(MARK) == 1
    return book, book.replace(MARK, page.rstrip() + "\n" + dev + MARK)


def run(pid, lang):
    meta = json.load(open(os.path.join(HERE, "new", pid, "meta.json")))
    book, src = source(pid, meta)
    out = os.path.join(HERE, "new", pid, "out")
    os.makedirs(out, exist_ok=True)
    if lang != "en":
        base = importlib.import_module("lang_" + lang)
        tr, srcswaps = load_tr(os.path.join(HERE, "new", pid, f"tr_{lang}.py"))
        _, base_missing = build_lang.translate_text(book, base.SRC, base.TR, lang)
        src, missing = build_lang.translate_text(src, base.SRC + list(srcswaps), {**base.TR, **tr}, lang)
        new_missing = sorted(set(missing) - set(base_missing))
        if new_missing:
            print(f"[{lang}] NO TRANSLATION for:")
            for m in new_missing:
                print("   ", repr(m))
    src = src.replace("SCR = os.path.dirname(os.path.abspath(__file__))", f"SCR = {HERE!r}", 1)
    gen = os.path.join(HERE, "cache", f"dev_{pid}_{lang}.py")
    open(gen, "w", encoding="utf-8").write(src)
    pdf = os.path.join(out, f"{lang}.pdf")
    sys.argv = [gen, pdf]
    mod = runpy.run_path(gen, run_name="dev_" + pid)
    if f"check_{pid}" in mod:
        mod[f"check_{pid}"]()
        print(f"[{lang}] check_{pid}() passed")
    c = mod["canvas"].Canvas(pdf, pagesize=mod["A4"])
    for f in meta["pages"]:
        mod[f](c)
    if meta.get("answers"):
        mod["_dev_answers"](c)
    c.save()
    import pymupdf
    doc = pymupdf.open(pdf)
    for i, p in enumerate(doc):
        p.get_pixmap(dpi=90).save(os.path.join(out, f"{lang}-p{i + 1}.png"))
    print(f"[{lang}] wrote {pdf} ({len(doc)} pages) and PNGs in {out}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    pid = sys.argv[1]
    langs = ["en", "da", "de", "es"] if len(sys.argv) < 3 or sys.argv[2] == "all" else [sys.argv[2]]
    for lg in langs:
        run(pid, lg)
