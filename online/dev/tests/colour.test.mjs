// Colouring Studio: pick every hero through clicks, use the palette and tools, and test the flood fill
// (a pure helper) on small synthetic RGBA pictures: the fill stops at dark lines and lines stay black.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";
import zlib from "node:zlib";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..");
const BOOK_FACTS_EN = {
  piggy: "Lightning Piggy is a Bitcoin piggy bank.", hodlnaut: "Hodlnaut the space cat floats deep in the rabbit hole",
  schifty: "Schifty the golden monkey", rabbit: "The orange-eyed white rabbit", satoshi: "Satoshi the wise owl writes code",
  hal: "Hal the panther is a cypherpunk", torogoz: "national bird of El Salvador", penguin: "one of the very first heroes",
  dino: "3 times fast", lion: "Lightning Lion is brave!", llama: "Lightning Llama is calm and patient.",
  badger: "never giving up", chicken: "Cluck!", dog: "guards the piggy bank", squirrel: "Squirrels save nuts",
  mcpiggy: "work cap", kiki: "Ubel Owl Studios", rufus: "Kiki's pal", toby: "adventure", ubel: "gives the studio its name",
  love: "We love you!", craig: "killer ants"
};

// a w x h white RGBA picture; walls: list of [x, y] painted black
function pic(w, h, walls) {
  const d = new Uint8ClampedArray(w * h * 4).fill(255);
  for (const [x, y] of walls) { const p = (y * w + x) * 4; d[p] = d[p + 1] = d[p + 2] = 0; }
  return d;
}
const px = (d, w, x, y) => Array.from(d.slice((y * w + x) * 4, (y * w + x) * 4 + 4));


/* ---------- a tiny fake page so mount() (canvas, taps, brush, saving) runs in Node.
   Images: img/line/*.png are decoded from disk (1-bit greyscale PNGs); toDataURL gives "data:image/png;fake,<n>". */
function decodePng(file) {
  const b = fs.readFileSync(file); let p = 8, w, h, bd, ct; const idat = [];
  while (p < b.length) {
    const len = b.readUInt32BE(p), type = b.toString("ascii", p + 4, p + 8), d = b.subarray(p + 8, p + 8 + len);
    if (type === "IHDR") { w = d.readUInt32BE(0); h = d.readUInt32BE(4); bd = d[8]; ct = d[9]; }
    if (type === "IDAT") idat.push(d);
    p += 12 + len;
  }
  if (bd !== 1 || ct !== 0) throw new Error(`${file}: expected a 1-bit greyscale png`);
  const raw = zlib.inflateSync(Buffer.concat(idat)), stride = Math.ceil(w / 8), out = new Uint8ClampedArray(w * h * 4);
  let prev = new Uint8Array(stride);
  for (let y = 0; y < h; y++) {
    const ft = raw[y * (stride + 1)], line = Uint8Array.from(raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1)));
    for (let i = 0; i < stride; i++) {
      const a = i ? line[i - 1] : 0, up = prev[i], c = i ? prev[i - 1] : 0;
      if (ft === 1) line[i] += a; else if (ft === 2) line[i] += up; else if (ft === 3) line[i] += (a + up) >> 1;
      else if (ft === 4) { const pp = a + up - c, pa = Math.abs(pp - a), pb = Math.abs(pp - up), pc = Math.abs(pp - c); line[i] += pa <= pb && pa <= pc ? a : pb <= pc ? up : c; }
    }
    for (let x = 0; x < w; x++) { const v = (line[x >> 3] >> (7 - (x & 7))) & 1 ? 255 : 0, o = (y * w + x) * 4; out[o] = out[o + 1] = out[o + 2] = v; out[o + 3] = 255; }
    prev = line;
  }
  return {w, h, px: out};
}
function fakeWindow() {
  const REG = [], files = {};
  const rgb = c => c === "#fff" || c === "#ffffff" ? [255, 255, 255, 255] : [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16), 255];
  class ImageData { constructor(data, w, h) { this.data = data; this.width = w; this.height = h; } }
  class G {
    constructor(c) { this.c = c; this.path = []; this.fillStyle = "#000"; this.strokeStyle = "#000"; this.lineWidth = 1; }
    set(x, y, col) { const c = this.c; x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x >= c.width || y >= c.height) return; c.px.set(col, (y * c.width + x) * 4); }
    disc(cx, cy, r, col) { for (let y = Math.floor(cy - r); y <= cy + r; y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) if ((x - cx) ** 2 + (y - cy) ** 2 <= r * r) this.set(x, y, col); }
    fillRect(x, y, w, h) { const col = rgb(this.fillStyle); for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) this.set(i, j, col); }
    putImageData(im) { this.c.px.set(im.data.subarray(0, this.c.px.length)); }
    getImageData(x, y, w, h) { if (this.c.tainted) throw new Error("SecurityError"); return new ImageData(this.c.px.slice(), w, h); }
    drawImage(img) { if (img.width !== this.c.width || img.height !== this.c.height) throw new Error("fake drawImage only copies same-size pictures"); this.c.px.set(img.px); if (img.taint) this.c.tainted = true; }
    beginPath() { this.path = []; }
    arc(x, y, r) { this.path.push(["c", x, y, r]); }
    moveTo(x, y) { this.path.push(["m", x, y]); }
    lineTo(x, y) { this.path.push(["l", x, y]); }
    fill() { for (const [k, x, y, r] of this.path) if (k === "c") this.disc(x, y, r, rgb(this.fillStyle)); }
    stroke() {
      let at = null; const col = rgb(this.strokeStyle), r = this.lineWidth / 2;
      for (const [k, x, y] of this.path) {
        if (k === "l" && at) { const n = Math.max(1, Math.ceil(Math.hypot(x - at[0], y - at[1]))); for (let i = 0; i <= n; i++) this.disc(at[0] + (x - at[0]) * i / n, at[1] + (y - at[1]) * i / n, r, col); }
        at = [x, y];
      }
    }
  }
  class Canvas {
    constructor(w = 300, h = 150, cls = "") { this._w = w; this._h = h; this.px = new Uint8ClampedArray(w * h * 4); this.on = {}; this.className = cls; }
    get width() { return this._w; } set width(v) { this._w = v; this.px = new Uint8ClampedArray(this._w * this._h * 4); }
    get height() { return this._h; } set height(v) { this._h = v; this.px = new Uint8ClampedArray(this._w * this._h * 4); }
    addEventListener(type, f) { (this.on[type] = this.on[type] || []).push(f); }
    // events in page pixels; the canvas is shown at half size, 10px from the left and 20px from the top
    fire(type, x, y, more) { for (const f of this.on[type] || []) f(Object.assign({clientX: 10 + x / 2, clientY: 20 + y / 2, isPrimary: true, pointerId: 1, preventDefault() {}}, more)); }
    getBoundingClientRect() { return {left: 10, top: 20, width: this._w / 2, height: this._h / 2}; }
    setPointerCapture() {}
    getContext() { return this.g || (this.g = new G(this)); }
    toDataURL() { if (this.full) throw new Error("QuotaExceededError"); REG.push({w: this._w, h: this._h, px: this.px.slice()}); return "data:image/png;fake," + (REG.length - 1); }
  }
  class Image {
    set src(v) {
      this._src = v;
      setTimeout(() => {
        const m = /^img\/line\/([a-z]+)\.png$/.exec(v), f = /^data:image\/png;fake,(\d+)$/.exec(v);
        let pic = null;
        if (m && !win.broken.has(m[1])) pic = files[m[1]] || (files[m[1]] = decodePng(path.join(ROOT, "img", "line", m[1] + ".png")));
        if (f) pic = REG[+f[1]];
        if (!pic) { if (this.onerror) this.onerror(); return; }
        win.loads.push(v);
        this.width = this.naturalWidth = pic.w; this.height = this.naturalHeight = pic.h; this.px = pic.px; this.taint = win.taint;
        if (this.onload) this.onload();
      }, 0);
    }
    get src() { return this._src; }
  }
  const win = {Image, ImageData, Canvas, broken: new Set(), loads: [], taint: false};
  win.document = {defaultView: win, createElement: () => new Canvas()};
  return win;
}
// the quest's html made into a fake panel: the canvases, the message line and the stage
function fakePanel(win, html) {
  const w = +/class="colpaint[^"]*" width="(\d+)"/.exec(html)[1], h = +/class="colpaint[^"]*" width="\d+" height="(\d+)"/.exec(html)[1];
  const paint = new win.Canvas(w, h, "colpaint"), lines = new win.Canvas(w, h, "collines"), msg = {textContent: "(render)"};
  const stage = {style: {}, querySelector: sel => sel === ".colpaint" ? paint : sel === ".collines" ? lines : null};
  return {paint, lines, msg, stage, isConnected: true, ownerDocument: win.document,
    querySelector: sel => sel === ".colstage" ? stage : sel === "[data-colmsg]" ? msg : null};
}
const settle = async () => { for (let i = 0; i < 6; i++) await new Promise(r => setTimeout(r, 0)); };

export default async (t, lang) => {
  const q = t.LPQ.byId.colour, L = t.ctx().L, PAL = t.LPQ.PALETTE;
  t.eq(q.bolt, false, "creative quest has no bolt");
  t.eq(q.group, "create", "group");
  t.eq(q.KEYS.length, 22, "all 22 hero keys");
  t.eq([...q.KEYS].sort(), Object.keys(t.LPQ.HERO_NAMES.en).sort(), "keys match the core's heroes");
  for (const k of q.KEYS) {
    t.ok(fs.existsSync(path.join(ROOT, "img", "line", k + ".png")), `line art exists for ${k}`);
    t.ok(fs.existsSync(path.join(ROOT, "img", "hero", k + ".webp")), `thumbnail exists for ${k}`);
    t.ok(typeof L.facts[k] === "string" && L.facts[k].length > 10, `fact for ${k}`);
  }
  if (lang === "en") for (const [k, f] of Object.entries(BOOK_FACTS_EN)) t.ok(L.facts[k].includes(f), `book fact for ${k}`);
  // the book's colouring-page facts, word for word (lang_<xx>.py has each English fact and its translation; English is checked against lang_da.py)
  const py = fs.readFileSync(path.join(ROOT, "..", "generator", `lang_${lang === "en" ? "da" : lang}.py`), "utf8");
  const pyHas = str => py.includes(JSON.stringify(str).slice(1, -1).replace(/\\"/g, '"')) || py.includes(str.replace(/'/g, "\\'"));
  for (const k of q.KEYS) if (k !== "craig") t.ok(pyHas(L.facts[k]), `${k}: fact is the book's own ${lang} text`);
  t.eq(L.names.length, PAL.length, "a name for every palette colour");
  t.eq(L.sizes.length, 3, "three brush sizes");
  // de/es: same keys as English, and no English or Danish text left (a few colour words are the same in several languages)
  if (lang === "de" || lang === "es") {
    const T = q.text, SAME = new Set(["Pink", "Gold", "Orange", "Azul", "Rosa", "Pincel"]);
    t.eq(Object.keys(T[lang]).sort(), Object.keys(T.en).sort(), `${lang}: same text keys as English`);
    for (const [key, v] of Object.entries(T[lang])) {
      const list = typeof v === "string" ? [[v, T.en[key], T.da[key]]] : Array.isArray(v) ? v.map((x, i) => [x, T.en[key][i], T.da[key][i]]) : [];
      for (const [x, en, da] of list) t.ok(SAME.has(x) || (x !== en && x !== da), `${lang}.${key}: "${x}" is translated`);
    }
    for (const k of q.KEYS) t.ok(L.facts[k] !== T.en.facts[k] && L.facts[k] !== T.da.facts[k], `${lang}: fact for ${k} is translated`);
    t.ok(!/\b(the|and|colour|tap|your)\b/i.test(JSON.stringify(T[lang], (k, v) => typeof v === "function" ? v("X") : v)), `${lang}: no English words left`);
    t.ok(lang !== "es" || /^¡.*!$/.test(L.colourX("Hal")), "Spanish exclamation has ¡ and !");
  }

  // ---- the hero picker
  t.reset();
  let h = t.render();
  const picks = t.acts(h, "pick").map(a => a.v);
  t.eq(picks, q.KEYS, "picker shows all 22 heroes");
  t.ok((h.match(/<img /g) || []).length >= 22, "picker has thumbnails");
  t.ok(!h.includes("<canvas"), "no canvas before a hero is picked");

  // ---- pick every hero like a child, check the colouring screen
  for (const k of q.KEYS) {
    t.click("pick", {v: k});
    t.eq(t.state().hero, k, `picked ${k}`);
    h = t.render();
    t.ok(h.includes("<canvas") && h.includes(`data-hero="${k}"`), `${k}: canvas shown`);
    t.eq(t.acts(h, "colour").length, PAL.length, `${k}: full palette`);
    t.ok(h.includes(t.ctx().esc(L.facts[k])), `${k}: book fact shown`);
    t.ok(h.includes(`img/hero/${k}.webp`) && h.includes(L.guide), `${k}: colour guide picture as in the book`);
    for (const a of ["undo", "clear", "back", "tool"]) t.ok(t.acts(h, a).length, `${k}: has ${a}`);
    if (lang === "da" && k === "rabbit") t.ok(h.includes("Farvelæg Den Hvide Kanin!"), "Danish rabbit title as in the book");
    if (lang === "de" && k === "rabbit") t.ok(h.includes("Mal das Weiße Kaninchen aus!"), "German rabbit title as in the book");
    if (lang === "es" && k === "rabbit") t.ok(h.includes("¡Colorea al Conejo Blanco!"), "Spanish rabbit title as in the book");
    if (lang === "de" && k === "piggy") t.ok(h.includes("Mal Lightning Piggy aus!"), "German piggy title as in the book");
    if (lang === "es" && k === "piggy") t.ok(h.includes("¡Colorea a Lightning Piggy!"), "Spanish piggy title as in the book");
    if (lang !== "en" && lang !== "da") t.ok(pyHas(L.colourX(t.LPQ.HERO_NAMES[lang][k])) || !/^(piggy|hodlnaut|schifty|rabbit|satoshi|hal|torogoz|penguin|dino|lion|llama|badger)$/.test(k), `${k}: colouring title is the book's own ${lang} text`);
    if (lang !== "en" && lang !== "da") t.ok(pyHas(L.guide), "colour guide label is the book's own text");
    if (lang === "en" && k === "rabbit") t.ok(h.includes("Colour the White Rabbit!"), "English rabbit title as in the book");
    if (lang === "en" && k === "piggy") t.ok(h.includes("Colour Lightning Piggy!"), "English piggy title as in the book");
    t.click("back");
    t.eq(t.state().hero, null, `${k}: back to the picker`);
  }

  // ---- palette and tools
  t.click("pick", {v: "hal"});
  h = t.render();
  const cols = t.acts(h, "colour");
  cols.forEach((a, i) => { t.click("colour", {v: a.v}); t.eq(t.state().colour, i, `colour ${i} chosen`); t.ok(t.render().includes(`background:${PAL[i]}`), `colour ${i} shown`); });
  t.click("colour", {v: "99"}); t.eq(t.state().colour, PAL.length - 1, "bad colour index ignored");
  t.click("tool", {v: "brush"}); t.eq(t.state().tool, "brush", "brush mode");
  h = t.render();
  t.ok(h.includes("colbrush"), "canvas in brush mode");
  const sizes = t.acts(h, "size");
  t.eq(sizes.length, 3, "brush sizes shown in brush mode");
  sizes.forEach((a, i) => { t.click("size", {v: a.v}); t.eq(t.state().size, i, `size ${i}`); });
  t.click("tool", {v: "fill"}); t.eq(t.state().tool, "fill", "fill mode");
  t.eq(t.acts(t.render(), "size").length, 0, "no brush sizes in fill mode");
  t.eq(t.click("undo"), false, "undo with nothing to undo does nothing");
  t.ok(JSON.stringify(t.state()).length > 0, "state is plain JSON");

  // ---- flood fill (pure helper)
  const ff = q.floodFill, RED = [255, 0, 0, 255], BLACK = [0, 0, 0, 255], WHITE = [255, 255, 255, 255];
  // 7x5 with a vertical line at x=3
  const W = 7, H = 5, wall = Array.from({length: H}, (_, y) => [3, y]);
  let d = pic(W, H, wall);
  t.eq(ff(d, W, H, 0, 0, RED), 15, "left side filled (3 x 5)");
  for (let y = 0; y < H; y++) {
    for (let x = 0; x < 3; x++) t.eq(px(d, W, x, y), RED, `left ${x},${y} red`);
    t.eq(px(d, W, 3, y), BLACK, `line ${y} stays black`);
    for (let x = 4; x < W; x++) t.eq(px(d, W, x, y), WHITE, `right ${x},${y} untouched`);
  }
  t.eq(ff(d, W, H, 3, 2, RED), 0, "tapping a line fills nothing");
  t.eq(ff(d, W, H, 1, 1, RED), 0, "same colour again fills nothing");
  t.eq(ff(d, W, H, 1, 1, [0, 0, 255, 255]), 15, "recolour the left side");
  t.eq(ff(d, W, H, -1, 0, RED) + ff(d, W, H, 0, 99, RED), 0, "outside the picture does nothing");

  // a closed box: fill inside does not leak out; fill outside does not leak in
  const box = [];
  for (let i = 1; i <= 5; i++) box.push([i, 1], [i, 5], [1, i], [5, i]);
  d = pic(7, 7, box);
  t.eq(ff(d, 7, 7, 3, 3, RED), 9, "inside of the box (3 x 3)");
  t.eq(px(d, 7, 0, 0), WHITE, "outside untouched");
  t.eq(ff(d, 7, 7, 0, 0, [0, 255, 0, 255]), 49 - 9 - 16, "outside of the box");
  t.eq(px(d, 7, 3, 3), RED, "inside kept");
  for (const [x, y] of box) t.eq(px(d, 7, x, y), BLACK, `box line ${x},${y} stays black`);

  // diagonal gap: 4-way fill does not leak through a diagonal line
  const diag = Array.from({length: 6}, (_, i) => [i, 5 - i]);
  d = pic(6, 6, diag);
  const n = ff(d, 6, 6, 0, 0, RED);
  t.eq(n, 15, "fill stops at a diagonal line");
  t.eq(px(d, 6, 5, 5), WHITE, "other side of the diagonal untouched");

  // tolerance: near-white (anti-aliased brush edge) joins, a mid colour does not
  d = pic(4, 1, []);
  d.set([250, 250, 250, 255], 4); d.set([128, 128, 128, 255], 8);
  t.eq(ff(d, 4, 1, 0, 0, RED, null, 40), 2, "near-white joins the fill, grey stops it");
  t.eq(px(d, 4, 3, 0), WHITE, "pixel behind the grey untouched");

  // the mask wins: with a mask, a dark fill colour is not a wall, the mask is
  d = pic(5, 1, []);
  const mask = new Uint8Array([0, 0, 1, 0, 0]);
  t.eq(ff(d, 5, 1, 0, 0, [30, 22, 48, 255], mask), 2, "mask stops the fill");
  t.eq(ff(d, 5, 1, 0, 0, RED, mask), 2, "a dark colour can be refilled when a mask is given");

  // makeMask / stampLines
  d = pic(3, 1, [[1, 0]]);
  const m = q.makeMask(d, 3, 1);
  t.eq(Array.from(m), [0, 1, 0], "mask finds the dark line");
  d.set([255, 0, 0, 255], 4);
  q.stampLines(d, m);
  t.eq(px(d, 3, 1, 0), BLACK, "stampLines makes lines black again");
  t.eq(q.hexToRgba("#FF2D95"), [255, 45, 149, 255], "hex to rgba");
  for (const hex of PAL) t.ok(q.hexToRgba(hex).every(v => v >= 0 && v <= 255), `palette ${hex} parses`);

  // ---- tap-fill, undo and clear through the quest's layer (what the canvas does), then clicks
  const lw = 7, lh = 5, lmask = new Uint8Array(lw * lh);
  for (let y = 0; y < lh; y++) lmask[y * lw + 3] = 1;
  const lay = {w: lw, h: lh, mask: lmask, data: pic(lw, lh, wall), undo: [], dirty: false};
  q.layers.hal = lay;
  t.ok(q.tapFill("hal", 1.6, 2.2, PAL[0]) === 15, "tap fills the left side");
  t.eq(px(lay.data, lw, 0, 0), q.hexToRgba(PAL[0]), "filled with pink");
  t.ok(q.tapFill("hal", 5, 2, PAL[4]) === 15, "tap fills the right side");
  t.eq(q.tapFill("hal", 3, 2, PAL[4]), 0, "tapping a line does nothing");
  t.eq(lay.undo.length, 2, "two undo steps");
  t.click("undo");
  t.eq(px(q.layers.hal.data, lw, 5, 2), WHITE, "undo took back the right side");
  t.eq(px(q.layers.hal.data, lw, 0, 0), q.hexToRgba(PAL[0]), "left side still pink");
  t.click("clear");
  for (let y = 0; y < lh; y++) for (let x = 0; x < lw; x++) t.eq(px(q.layers.hal.data, lw, x, y), x === 3 ? BLACK : WHITE, `clear ${x},${y}`);
  t.click("undo");
  t.eq(px(q.layers.hal.data, lw, 0, 0), q.hexToRgba(PAL[0]), "undo after clear brings the colours back");
  t.ok(q.layers.hal.dirty, "layer marked for saving");
  h = t.render();
  t.ok(!h.includes(L.loading), "no loading text once the picture is ready");
  delete q.layers.hal;


  // ---- mount() on a fake page: load the line art, tap to fill, brush, undo, save, reload
  {
    const win = fakeWindow(), PINK = q.hexToRgba(PAL[0]), BLUE = q.hexToRgba(PAL[4]);
    const open = () => { const h = t.render(), panel = fakePanel(win, h); q.mount(panel, t.ctx()); return {h, panel}; };
    t.reset(); t.click("pick", {v: "rabbit"});
    let {h: html, panel} = open();
    t.ok(html.includes(L.loading), "loading text before the picture is ready");
    await settle();
    let Ly = q.layers.rabbit;
    t.ok(Ly && Ly.w === 464 && Ly.h === 720, "rabbit line art loaded at its own size");
    t.eq([panel.paint.width, panel.paint.height, panel.lines.width, panel.lines.height], [464, 720, 464, 720], "both canvases sized to the picture");
    t.ok(/min\(100%, calc\(70vh \* 0\.6444/.test(panel.stage.style.width), "stage keeps the picture's shape");
    t.eq(panel.msg.textContent, "", "loading text gone");
    const lineIdx = []; for (let i = 0; i < Ly.mask.length; i++) if (Ly.mask[i]) lineIdx.push(i);
    t.ok(lineIdx.length > 1000, "line art has lines");
    t.ok(lineIdx.every(i => panel.lines.px[i * 4 + 3] === 255) && panel.lines.px[3] === 0, "top canvas shows only the lines");
    const linesBlack = d => lineIdx.every(i => d[i * 4] === 0 && d[i * 4 + 1] === 0 && d[i * 4 + 2] === 0 && d[i * 4 + 3] === 255);
    // find a closed space inside the rabbit (not the background): a dry-run fill on a copy
    let inside = null;
    for (let y = 300; y < 500 && !inside; y += 7) for (let x = 150; x < 320 && !inside; x += 7) {
      const i = y * Ly.w + x; if (Ly.mask[i]) continue;
      const n = q.floodFill(Ly.data.slice(), Ly.w, Ly.h, x, y, [1, 2, 3, 255], Ly.mask);
      if (n > 500 && n < Ly.w * Ly.h * 0.2) inside = [x, y, n];
    }
    t.ok(inside, "found a space inside the rabbit");
    const [ix, iy, isize] = inside, at = (d, x, y) => Array.from(d.slice((y * Ly.w + x) * 4, (y * Ly.w + x) * 4 + 4));
    panel.paint.fire("click", ix, iy);
    Ly = q.layers.rabbit;
    t.eq(at(Ly.data, ix, iy), PINK, "tap filled the space with pink");
    t.eq(at(panel.paint.px, ix, iy), PINK, "the canvas shows the pink");
    t.eq(at(Ly.data, 1, 1), [255, 255, 255, 255], "the background did not get filled (no leak)");
    let pinkCount = 0; for (let i = 0; i < Ly.w * Ly.h; i++) if (Ly.data[i * 4] === PINK[0] && Ly.data[i * 4 + 1] === PINK[1] && Ly.data[i * 4 + 2] === PINK[2]) pinkCount++;
    t.eq(pinkCount, isize, "exactly that space is pink");
    t.ok(linesBlack(Ly.data), "lines stay black after a fill");
    t.ok(String(t.ctx().load("pic-rabbit", "")).startsWith("data:image/png"), "picture saved in this browser");
    t.eq(panel.msg.textContent, L.saved, "child is told it was saved");
    t.eq(Ly.undo.length, 1, "one undo step");
    panel.paint.fire("click", ix, iy);
    t.eq(Ly.undo.length, 1, "tapping the same space with the same colour adds no undo step");
    // choose blue (the page re-renders), then fill the background
    t.click("colour", {v: "4"});
    ({panel} = open());
    t.eq(at(panel.paint.px, ix, iy), PINK, "pink still shown after a re-render");
    panel.paint.fire("click", 1, 1);
    t.eq(at(q.layers.rabbit.data, 1, 1), BLUE, "background filled blue");
    t.eq(at(q.layers.rabbit.data, ix, iy), PINK, "blue did not leak into the pink space");
    // brush: a stroke across lines, then the lines are black again
    t.click("tool", {v: "brush"});
    ({panel} = open());
    t.eq(panel.paint.on.click, undefined, "no tap-fill in brush mode");
    const before = q.layers.rabbit.data.slice(), y0 = iy;
    panel.paint.fire("pointerdown", 20, y0);
    panel.paint.fire("pointermove", 200, y0);
    panel.paint.fire("pointermove", 440, y0, {isPrimary: false});
    panel.paint.fire("pointerup", 440, y0);
    Ly = q.layers.rabbit;
    let painted = 0, changed = 0;
    for (let x = 30; x <= 190; x++) if (!Ly.mask[y0 * Ly.w + x]) { painted++; if (at(Ly.data, x, y0).join() === BLUE.join()) changed++; }
    t.ok(painted > 0 && changed === painted, "brush painted blue all along the stroke");
    t.ok(at(before, 30, y0).join() !== BLUE.join() || at(before, 190, y0).join() !== BLUE.join() || at(before, ix, iy).join() === PINK.join(), "stroke went over some non-blue space");
    t.eq(at(Ly.data, 400, y0), at(before, 400, y0), "a second finger does not draw");
    t.ok(linesBlack(Ly.data), "lines black again after the brush");
    let crossed = 0; for (let x = 20; x <= 200; x++) if (Ly.mask[y0 * Ly.w + x]) crossed++;
    t.ok(crossed > 0, "the stroke crossed a line");
    t.eq(Ly.undo.length, 3, "brush stroke is an undo step");
    t.click("undo");
    ({panel} = open());
    t.eq(Array.from(q.layers.rabbit.data), Array.from(before), "undo took the brush stroke back");
    t.eq(at(panel.paint.px, 100, y0), at(before, 100, y0), "canvas shows the undone picture");
    t.eq(panel.msg.textContent, L.saved, "undo is saved too");
    // a new visit: the picture comes back from this browser, lines black
    t.click("tool", {v: "fill"});
    delete q.layers.rabbit;
    ({panel} = open());
    await settle();
    Ly = q.layers.rabbit;
    t.eq(at(Ly.data, ix, iy), PINK, "saved colouring restored");
    t.eq(at(Ly.data, 1, 1), BLUE, "saved background restored");
    t.ok(linesBlack(Ly.data), "lines black after restoring");
    t.eq(Ly.undo.length, 0, "fresh visit starts with an empty undo");
    // re-render while loading (a quick colour tap): the picture is loaded once and the new canvas gets it
    delete q.layers.rabbit;
    win.loads.length = 0;
    const first = open().panel;
    t.click("colour", {v: "2"}); first.isConnected = false;
    ({panel} = open());
    await settle();
    t.eq(win.loads.filter(v => v === "img/line/rabbit.png").length, 1, "line art loaded once");
    t.eq(Object.keys(q.loading).length, 0, "nothing left loading");
    t.eq(at(panel.paint.px, ix, iy), PINK, "the new canvas shows the picture");
    t.eq(first.paint.on.click, undefined, "the old canvas is not used");
    panel.paint.fire("click", ix, iy);
    t.eq(at(q.layers.rabbit.data, ix, iy), q.hexToRgba(PAL[2]), "tap works after the re-render");
    // storage full: a kind message, the picture stays
    t.click("colour", {v: "5"});
    ({panel} = open()); panel.paint.full = true;
    panel.paint.fire("click", ix, iy);
    t.eq(panel.msg.textContent, L.full, "storage full message");
    t.eq(at(q.layers.rabbit.data, ix, iy), q.hexToRgba(PAL[5]), "picture kept on the page");
    t.ok(t.render().includes(t.ctx().esc(L.full)), "message still shown after a re-render");
    // other heroes: memory for undo is only kept for the hero being coloured
    t.click("back"); t.click("pick", {v: "dino"});
    t.eq(q.layers.rabbit.undo.length, 0, "rabbit's undo dropped when colouring another hero");
    // a picture that cannot be read (broken file, or the page opened from a file) gives a message, not a stuck page
    win.broken.add("dino");
    ({panel} = open());
    await settle();
    t.eq(panel.msg.textContent, L.fail, "broken picture: friendly message");
    t.eq(Object.keys(q.loading).length, 0, "broken picture: not stuck loading");
    win.broken.delete("dino"); win.taint = true;
    ({panel} = open());
    await settle();
    t.eq(panel.msg.textContent, L.fail, "unreadable picture: friendly message");
    t.ok(!q.layers.dino, "unreadable picture: no half-made layer");
    win.taint = false;
    ({panel} = open());
    await settle();
    t.ok(q.layers.dino && panel.msg.textContent === "", "tries again and works");
    t.click("back");
    for (const k of Object.keys(q.layers)) delete q.layers[k];
  }

  // ---- saved pictures show a star in the picker
  t.ctx().save("pic-dino", "data:image/png;base64,AAAA");
  t.click("back");
  h = t.render();
  t.ok(h.includes(`${t.LPQ.HERO_NAMES[lang].dino}, ${L.hasPic}`), "saved hero is marked in the picker");
  t.ok(!t.done(), "no bolt for colouring");
};
