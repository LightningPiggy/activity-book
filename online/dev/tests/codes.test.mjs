// Pure logic: the shift code round-trips and only uses A-Z; the html has one box per letter.
// Book text: the two secret messages are the book's MSG1/MSG2 (generator/book.py, and lang_xx.py for da/de/es),
// and the page title, the fact and the meaning of code 2 use the book's own translation.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const GEN = path.resolve(HERE, "..", "..", "..", "generator");

export default async (t, lang) => {
  const q = t.LPQ.byId.codes, L = t.ctx().L;
  t.eq(q.shift(q.shift(L.msg2, 3), -3), L.msg2, "shift round trip");
  t.ok(/^[A-Z ,]+$/.test(L.msg1 + L.msg2), "messages use A-Z only");
  t.ok(/^[A-Z ]+$/.test(L.demo), "demo message uses A-Z only");
  t.ok(/^[A-Z ]+$/.test(q.shift(L.demo, 5)), "shifted demo stays A-Z");
  const h = t.render();
  const boxes = [...h.matchAll(/data-code="c1"/g)].length;
  t.eq(boxes, L.msg1.replace(/ /g, "").length, "one box per letter in code 1");
  const boxes2 = [...h.matchAll(/data-code="c2"/g)].length;
  t.eq(boxes2, L.msg2.replace(/[ ,]/g, "").length, "one box per letter in code 2");

  // the book's messages
  const book = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
  if (lang === "en") {
    t.ok(book.includes(`MSG1 = "${L.msg1}"`), "msg1 is the book's MSG1");
    t.ok(book.includes(`MSG2 = "${L.msg2}"`), "msg2 is the book's MSG2");
    const joined = book.replace(/"\s*\\?\s*\n\s*f"/g, "");
    t.ok(joined.includes(`{MSG2}. It means: ${L.m2[0].toLowerCase()}${L.m2.slice(1)}"`), "m2 is the book's answer");
  } else {
    const tr = fs.readFileSync(path.join(GEN, `lang_${lang}.py`), "utf8");
    t.ok(tr.includes(`'MSG1 = "${L.msg1}"'`), `msg1 is the book's ${lang} MSG1`);
    t.ok(tr.includes(`'MSG2 = "${L.msg2}"'`), `msg2 is the book's ${lang} MSG2`);
    t.ok(tr.includes(`"Satoshi's Secret Codes":\n        '${L.h}'`), `page title is the book's ${lang} title`);
    const fact = (tr.match(/'Did you know\? The very first bitcoin payment[^']*':\n\s+'([^']+)'/) || [])[1];
    t.eq(L.fact, fact, `fact is the book's ${lang} text`);
    // the meaning of code 2: the book's a["codes"] answer after "{MSG2}. <It means>: "
    const raw = (tr.match(/'''\s+a\["codes"\] = \(f"[^\n]*?\{MSG2\}\. [^:]+: ([\s\S]*?)"\)'''/) || [])[1];
    const ans = raw && raw.replace(/"\s*\n\s*f"/g, "").replace(/\\/g, "");
    t.ok(ans, `book's ${lang} codes answer found`);
    const norm = s => s.toLowerCase().replace(/["„“]/g, "").replace(/\s+/g, " ").trim();
    t.eq(norm(L.m2), norm(ans), `m2 is the book's ${lang} answer`);
  }
};
