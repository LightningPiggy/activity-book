// Spot the 7 Differences: check the scene and answers against the book, then solve it by tapping like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..");
const book = fs.readFileSync(path.join(ROOT, "generator", "book.py"), "utf8");
const tr = Object.fromEntries(["da", "de", "es"].map(l => [l, fs.readFileSync(path.join(ROOT, "generator", `lang_${l}.py`), "utf8")]));

export default async (t, lang) => {
  const q = t.LPQ.byId.spot;
  const {DIFFS, W, H} = q;

  // 1) The 7 differences are the book's DIFFS, in the same order and places.
  const m = book.match(/DIFFS = \[([\s\S]*?)\n\]/);
  t.ok(m, "DIFFS found in book.py");
  const bookDiffs = [...m[1].matchAll(/\("([^"]+)",\s*([\d.]+),\s*([\d.]+)\)/g)].map(x => [x[1], +x[2], +x[3]]);
  t.eq(bookDiffs.length, 7, "book has 7 differences");
  t.eq(DIFFS, bookDiffs, "quest DIFFS match the book");

  // 2) The answer texts are the book's answer, split into its 7 parts (English, Danish, German, Spanish).
  const en = book.match(/a\["spot"\] = \("([^"]+)"\s*\n\s*"([^"]+)"\)/);
  t.ok(en, "spot answer found in book.py");
  const enParts = (en[1] + en[2]).split("; ").map(p => p.replace(/\.$/, ""));
  const cap = s => s[0].toUpperCase() + s.slice(1) + ".";
  t.eq(q.text.en.diffs, enParts.map(cap), "English differences match the book's answer");
  for (const l of ["da", "de", "es"]) {
    const line = tr[l].match(/'The sun is orange;[^\n]*\n\s*'([^']+)'/);
    if (!t.ok(line, `${l} spot answer found in lang_${l}.py`)) continue;
    const parts = line[1].split("; ").map(p => p.replace(/\.$/, ""));
    t.eq(parts.length, 7, `${l} book answer has 7 parts`);
    t.eq(q.text[l].diffs, parts.map(cap), `${l} differences match lang_${l}.py`);
  }
  // the title is the book's page title in every language
  const title = l => { const r = tr[l].match(/'Spot the 7 Differences':\s*\n\s*'([^']+)'/); return r && r[1]; };
  t.eq(q.text.en.title, "Spot the 7 Differences", "English title is the book's");
  for (const l of ["da", "de", "es"]) t.eq(q.text[l].title, title(l), `${l} title matches lang_${l}.py`);
  // subtitle, heading and the start of the lead are the book's too; every language has the same texts as English
  const trOf = (l, key) => { const r = tr[l].match(new RegExp(`${key}:\\s*\\n\\s*'([^']+)'`)); return r && r[1]; };
  for (const l of ["da", "de", "es"]) {
    t.eq(q.text[l].h, title(l), `${l} heading matches lang_${l}.py`);
    t.eq(q.text[l].sub, (l === "es" ? "¡" : "") + trOf(l, "'Look closely'") + "!", `${l} subtitle matches lang_${l}.py`);
    const lead = trOf(l, `"These two pictures look the same[^"]*"`);
    if (t.ok(lead, `${l} lead found in lang_${l}.py`)) t.ok(q.text[l].lead.startsWith(lead.slice(0, lead.indexOf("!") + 1)), `${l} lead starts like the book`);
    t.eq(Object.keys(q.text[l]).sort(), Object.keys(q.text.en).sort(), `${l} has the same texts as English`);
    t.eq(typeof q.text[l].count, "function", `${l} counter is a function`);
    for (const [k, v] of Object.entries(q.text[l])) if (typeof v === "string") t.ok(v.trim() && v !== q.text.en[k], `${l}.${k} is translated`);
  }

  // 3) The two pictures really differ in exactly those 7 things.
  const A = q.scene(0), B = q.scene(1);
  const part = (svg, name) => { const r = svg.match(new RegExp(`data-part="${name}"[^>]*>`)); return r ? r[0] : null; };
  t.ok(A.includes(`fill="#FFD700" stroke="#1E1630" stroke-width="1.6" data-part="sun"`), "sun is gold in picture A");
  t.ok(B.includes(`fill="#FF9F1C" stroke="#1E1630" stroke-width="1.6" data-part="sun"`), "sun is orange in picture B");
  t.ok(part(A, "cloud") && !part(B, "cloud"), "cloud only in picture A");
  t.ok(part(A, "small tree") && !part(B, "small tree"), "small tree only in picture A");
  t.ok(part(A, "coin") && !part(B, "coin"), "4th coin only in picture A");
  t.ok(!part(A, "bolt") && part(B, "bolt"), "extra bolt only in picture B");
  t.ok(/data-part="tree">[^]*?fill="#4CAF50"/.test(A.split('data-part="small tree"')[0]) && /data-part="tree">[^]*?fill="#FF2D95"/.test(B), "big tree green in A, pink in B");
  t.ok(part(A, "flower") && !part(B, "flower"), "pink flower only in picture A");
  t.eq((A.match(/<image /g) || []).length, 3, "three heroes in picture A");
  t.eq((B.match(/<image /g) || []).length, 3, "three heroes in picture B");
  for (const h of [A, B]) for (const src of h.matchAll(/href="([^"]+)"/g)) t.ok(fs.existsSync(path.join(ROOT, "online", src[1])), "image exists: " + src[1]);
  // everything else is the same: remove the differing parts and compare
  const strip = s => s.replace(/<g data-part="[^"]+">[^]*?<\/g>/g, "").replace(/<circle[^>]*data-part="sun"\/>/, "");
  t.eq(strip(A), strip(B), "the rest of the two pictures is identical");

  // 4) Tap zones sit on the book's positions in both pictures, and do not overlap too much.
  let h = t.render();
  const zones = t.acts(h, "find");
  t.eq(zones.length, 14, "7 tap zones in each picture");
  for (const pic of ["a", "b"]) DIFFS.forEach(([, fx, fy], i) => {
    const re = new RegExp(`<circle class="spot-zone" cx="([\\d.]+)" cy="([\\d.]+)" r="(\\d+)"[^>]*data-i="${i}" data-pic="${pic}"`);
    const z = h.match(re);
    if (t.ok(z, `zone ${pic}${i} present`)) {
      t.ok(Math.abs(+z[1] - W * fx) < 0.2 && Math.abs(+z[2] - H * (1 - fy)) < 0.2, `zone ${pic}${i} at book position`);
      // a 360px phone leaves about 280px for the picture (page and panel padding)
      t.ok(2 * +z[3] * 280 / W >= 44, `zone ${pic}${i} is at least 44px across on a phone`);
    }
  });
  for (let i = 0; i < 7; i++) for (let j = i + 1; j < 7; j++) {
    const d = Math.hypot(W * (DIFFS[i][1] - DIFFS[j][1]), H * (DIFFS[i][2] - DIFFS[j][2]));
    t.ok(d > Math.max(q.R[i], q.R[j]), `zones ${i} and ${j} are apart`);
  }
  t.ok(h.includes(t.ctx().esc(q.text[lang].count(0, 7))), "counter starts at 0");
  t.eq(q.text.en.count(0, 7), "0 of 7 found", "English counter text");
  t.eq(q.text.da.count(0, 7), "0 af 7 fundet", "Danish counter text");
  t.eq(q.text.de.count(0, 7), "0 von 7 gefunden", "German counter text");
  t.eq(q.text.es.count(0, 7), "0 de 7 encontradas", "Spanish counter text");

  // 5) Play like a child: a miss, a hint, then find all 7 (mixing pictures), with a repeat tap.
  t.click("miss", {pic: "b"});
  h = t.render();
  t.eq(t.state().found.length, 0, "a miss finds nothing");
  t.ok(h.includes(q.text[lang].missWhy), "kind message after a miss");
  t.click("hint");
  h = t.render();
  t.eq(t.state().hint, 0, "hint points at the first unfound difference");
  t.ok(h.includes("spot-hint"), "hint ring shown");
  const order = [3, 0, 6, 1, 5, 2, 4];
  order.forEach((i, k) => {
    t.click("find", {i: String(i), pic: k % 2 ? "a" : "b"});
    h = t.render();
    t.eq(t.state().found.length, k + 1, `found ${k + 1}`);
    t.eq((h.match(/class="spot-ring"/g) || []).length, 2 * (k + 1), `circles on both pictures after ${k + 1}`);
    t.ok(h.includes(t.ctx().esc(q.text[lang].count(k + 1, 7))), `counter shows ${k + 1}`);
    if (k < 6) t.ok(!t.done(), `no bolt yet after ${k + 1}`);
    if (k === 0) { t.click("find", {i: "3", pic: "a"}); t.eq(t.state().found.length, 1, "tapping a found one again does not count twice"); }
  });
  t.ok(t.done(), "bolt awarded after all 7");
  t.ok(h.includes(q.text[lang].done), "well-done message");
  for (const d of q.text[lang].diffs) t.ok(h.includes(t.ctx().esc(d)), "answer listed: " + d);
  t.click("again");
  h = t.render();
  t.eq(t.state().found.length, 0, "play again starts fresh");
  t.ok(t.done(), "bolt kept after play again");
  // a bad index does nothing
  t.eq(t.click("find", {i: "9"}), false, "bad index ignored");
};
