# Writing a quest for Lightning Piggy Quests

The online quests are the activities of the Lightning Piggy activity book (generator/book.py builds the PDF;
generator/lang_da.py holds its Danish text) turned into exercises smart savers aged 6-14 do in a browser.

Each quest is one file, `quests/<id>.js`, that calls `LPQ.register({...})`, plus a test,
`dev/tests/<id>.test.mjs`. `core.js` runs the page (quest map, header, language, bolts, certificate).
Look at `quests/privacy.js`, `quests/quiz.js`, `quests/codes.js` and `quests/words.js` as worked examples.

Do not edit `core.js`, `index.html`, other quests' files or the images. If a quest needs something from the core,
ask for it in an issue instead.

## The registration

```js
LPQ.register({
  id: "mazes",          // same as the file name; used as the page's #hash
  group: "puzzles",     // "story" | "puzzles" | "maths" | "bitcoin" | "create"
  hero: "craig",        // img/hero/<hero>.webp, shown on the map card and beside the quest
  bolt: true,           // earns a lightning bolt when the quest calls ctx.award(); creative quests use false
  css: `...`,           // optional CSS for this quest only. Prefix every class with something quest-specific
  text: {en: {...}, da: {...}},  // MUST have title, sub (one short line for the map card), side (one or two
                        // sentences from the hero, shown beside the quest). en and da need the same keys and
                        // the same list lengths (the harness checks). Values may be functions for plurals/numbers.
  init(ctx) { return {...} },    // the quest's starting state: plain JSON only (no Sets, Maps, functions)
  render(ctx) { return "html" }, // html for the main column. Called after every click. The <h2> title is yours.
  click(act, el, ctx) {},        // called for a click on any element inside the quest with data-act="...".
                                 // el.dataset has its data-* values. Change ctx.s, then the core calls
                                 // render() again. Return false to skip the re-render.
  input(el, ctx) {},             // input events inside the quest (text boxes, ranges). Update the DOM directly
                                 // so focus is kept; return true only if you want a full re-render.
  key(e, ctx) {},                // keydown while the quest is open (e.g. arrow keys in a maze). Return true to re-render.
  mount(root, ctx) {},           // runs after each render with the quest's panel element: draw on canvases,
                                 // bind pointer events. Use it only for what plain html + data-act cannot do.
});
```

Wrap helper functions in an IIFE `(function () { ... })();` so nothing leaks into the global scope.
Write plain modern JavaScript, no libraries, no imports, no network requests of any kind.

## ctx

| | |
|---|---|
| `ctx.s` | this quest's state object (from init). Mutate it in click/input. Kept while the page is open. |
| `ctx.L` | `text[lang]` for this quest. `ctx.G` shared text: `G.right`, `G.tryAgain`, `G.again`, `G.check`, `G.reset` |
| `ctx.lang` | `"en"`, `"da"`, `"de"` or `"es"`. State that depends on language (generated words, etc.) must notice when it changes. |
| `ctx.names` | hero display names by key, in the current language |
| `ctx.esc(s)` | escape text for html. Escape everything you put in html that is not a literal tag. |
| `ctx.fb(ok, head, why)` | a green or red feedback box |
| `ctx.dots(n, results, current)` | a row of progress dots |
| `ctx.num(n)` | number in the current language: 21,000 / 21.000; decimals 0.5 / 0,5 |
| `ctx.rng(seed)` | seeded random number function returning 0..1; `ctx.shuffle(arr, r)` |
| `ctx.hero(key, kind, cls)` | `<img>` of a hero: kind "hero" (colour, default), "line" (black/white line art) or "sil" (silhouette) |
| `ctx.img(path, alt, cls)` | any `<img>` |
| `ctx.award()` | give this quest's bolt (safe to call many times; returns true the first time) |
| `ctx.done()` | whether the bolt is already earned |
| `ctx.reset()` | replace the state with a fresh init() and return it |
| `ctx.save(k, v)` / `ctx.load(k, d)` | keep small JSON in this browser (for the create quests: goals, checklists). Keep everything this way, never in `localStorage` directly: the core's keys all start `lpq-`, so the footer's "Clear everything on this device" button removes them |
| `ctx.pad(name, {w, h, bg, label})` | html for a drawing pad with colours, brush size, eraser, undo and clear. The core binds it and keeps the drawing in this browser. `bg` is an optional image URL (a data: URL is fine) drawn under the drawing. |
| `ctx.nym()` | the player's nym, if they typed one |
| `ctx.rerender()` | re-render from inside mount/async code |

## Shared styles you can use

`.lead` intro paragraph, `.sub` purple section heading (h3), `.muted`, `.row` (wrapping flex row),
`.btn` (+ `.go` gold, `.small`, `.on`), `.seg` (segmented buttons; mark the chosen one `aria-pressed="true"`),
`.card` (dashed yellow card), `.opts` + `.opt` (+ `.right` / `.wrong`) answer choices, `.q` question text,
`.ans` small answer input (+ `.ok` / `.no`), `.txt` full-width text input, `.score` big result text,
`.feedback`, `.dots`, `.tip` (pink tip box), `.warn` (red safety box).
CSS variables: `--pink --purple --gold --ink --muted --line --panel --soft --gold-soft --pink-soft --good --good-bg --bad --bad-bg`.
Use them so the dark theme works. The book's fonts are "Luckiest Guy" (titles) and Andika (text).

## Images (all in img/, relative paths)

- `img/hero/<key>.webp` colour pictures, about 260px
- `img/line/<key>.png` black-and-white line art, about 720px tall, white background (for colouring)
- `img/sil/<key>.webp` dark silhouettes (for matching shadows)
- `img/card/<name>.webp` wallet card art: lightning-bee, lightning-whale, wise-owl, lightning-cat

Keys: piggy hodlnaut schifty craig rabbit satoshi hal torogoz chicken dino dog badger lion llama penguin
squirrel kiki rufus toby ubel mcpiggy love.
Other pictures (coins, bolts, stars, trees, scenes) are drawn with inline SVG.

## Rules

- All four languages, complete: `text.en`, `text.da`, `text.de`, `text.es` (LPQ.LANGS), with the same keys and list
  lengths. English is British English, as in the book. Danish, German and Spanish use the book's own translations:
  generator/lang_da.py, lang_de.py, lang_es.py (TR maps the book's English to that language; SRC has the translated
  word lists, crossword words and clues, codes and puzzle letters). Players are spoken to informally (du / du / tú).
  Hero names stay as they are, except the White Rabbit: Den Hvide Kanin, Das Weiße Kaninchen, El Conejo Blanco.
  Numbers: ctx.num (English 21,000 and 0.5; the others 21.000 and 0,5).
- Answers must be correct. Take facts and answers from the book (generator/book.py, `answers_text()`),
  and check sums with code. Accept typed numbers with or without thousands separators, in both languages
  (21000, 21,000, 21.000; 0.0021 and 0,0021).
- Ages 6-14: short sentences, explain why after an answer, never make a player feel stupid. Keep the
  book's privacy ethos: nyms not names, nothing personal asked for, nothing sent anywhere.
- Players use phones and tablets: tap targets at least 44px, nothing wider than a 360px screen
  (use minmax(0,1fr) grids, wrapping rows, max-width:100%), no hover-only actions, no drag-only actions
  (offer tap-tap instead), keyboard works too, visible focus.
- Puzzles that can be generated should offer a "new puzzle" button with a fresh seed, and every generated
  puzzle must be solvable (unique solution where the book's puzzle is unique, like sudoku).
- Give the bolt (ctx.award()) when the player finishes the quest's main task.
- `quests/*.js`, `core.js` and `index.html` are published on lightningpiggy.com with their comments. In them, never
  name this project's files or folders (generator/, book.py, lang_*.py, dev/, QUESTS.md, setup.sh) or the book
  generator's functions and constants (page_*, answers_text(), CW_CLUES, CHORES, PARTS, FLOW, ...): say "the
  book's" or use the quest's own names (L.parts) instead. Nor the design tool ("claude", in any case, even inside a
  word), apart from the three leftovers make-site-copy.py takes out (its STRIP list). make-site-copy.py stops if
  the copy names one. It also writes the commit the copy is made from into the copy's COPY.md, so commit the
  quests (and push them) before making the copy.

## Testing

`node dev/harness.mjs <id>` checks registration, that da/de/es text has the same shape as en, rendering in every language
(no "undefined", "NaN" or "[object" in the html) and runs `dev/tests/<id>.test.mjs`.
A test exports `default async (t, lang) => {...}` and runs once per language (en, da, de, es). Helpers on `t`:
`t.ok(cond, msg)`, `t.eq(a, b, msg)`, `t.render()` (returns html, checks it), `t.click(act, data)`,
`t.acts(html, act)` (data-* of every element with that data-act), `t.state()`, `t.ctx()`, `t.done()`,
`t.reset()`, `t.LPQ` (the core; `t.LPQ.byId.<id>` is your quest definition, so export pure helpers on it
to test them, as `codes.js` exports `shift` and `words.js` exports `makeWS`).
A test must solve the quest the way a player would (through clicks) and check that the bolt is awarded,
and check every generated puzzle it makes is valid. The harness must print `ok   <id>`.
