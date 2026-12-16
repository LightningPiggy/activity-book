# Lightning Piggy book generator

Builds `Lightning Piggy - Colour, Puzzle & Learn Book.pdf` (58 A4 pages) in the folder above this one.

## Build

```sh
./setup.sh                 # once: downloads just the needed artwork (~15 MB) into repos/ and creates venv/
./venv/bin/python book.py  # writes the PDF to the parent folder
```

Optional: `./venv/bin/python book.py other.pdf` writes somewhere else.
After changing the hero art or `lineart.py`, delete `cache/` so the colouring outlines are redrawn.

Pictures go into the PDFs by their pixels: near its imports, `book.py` wraps ReportLab's `drawImage` so a picture
given by its file name is read as an `ImageReader`. Without it, ReportLab names each picture after a hash of its
full path on this computer, and that would sit in every PDF. Keep the wrapper; `check_answers.py` checks it.

## Files

| File | What it does |
|------|--------------|
| `book.py` | Every page of the book: layout, texts, story, puzzles, answers. The page order is in `build()` at the bottom. |
| `lineart.py` | Turns the hero artwork into black-and-white colouring outlines. |
| `puzzles.py` | Generates the mazes, word searches, sudoku and crossword (seeded, so the same every build). |
| `dev_page.py` | Tries out a new page on its own, in every language, before it goes into `book.py`: `./venv/bin/python dev_page.py <id> all` (see its docstring; the newer pages were built this way in `new/<id>/`). |
| `preview.py` | Renders pages to PNG for checking: `./venv/bin/python preview.py "../Lightning Piggy - Colour, Puzzle & Learn Book.pdf" previews` |
| `fonts/` | Luckiest Guy (Apache License 2.0, `LICENSE-Apache-2.0.txt`) and Andika (SIL Open Font License 1.1, `OFL.txt`): free to embed and share. |

## Common edits (all in `book.py`)

- **Texts and facts:** the strings passed to `colouring_page(...)` in `build()`, and `STORY` for the origin story.
- **Word search words:** the word lists in `build()`; change the seed number to reshuffle.
- **Crossword:** `CW_CLUES`. **Quiz:** `QUIZ`. **Chores and prices:** `CHORES`.
- **Mazes:** `page_maze(c, name, columns, rows, seed, level, ...)`.
- **Answers** are computed from the puzzles, so they stay correct after edits. Keep the hand-written answer texts in `answers_text()` in step with any maths or code you change.

Artwork comes from github.com/LightningPiggy (website, LightningPiggyApp and lightning-piggy-mobile).


## Danish edition

The Danish book, "Lightning Piggy - Farvelæg, løs og lær (dansk).pdf", is built from the same `book.py`:

```bash
./venv/bin/python build_da.py
./venv/bin/python check_answers.py --da
```

- `lang_da.py` holds the Danish text. `TR` maps each English string in `book.py` to Danish. `SRC` swaps
  bits of code: f-strings, the Danish word lists, crossword words and clues, and the secret code messages.
- `build_da.py` writes a Danish copy of `book.py` to `cache/book_da_gen.py` and runs it. When you add or
  change text in `book.py`, it lists any English text that has no Danish translation yet, so add those to `TR`.
- If it stops with "this code in book.py has changed", update the matching entry in `SRC`.


## The newer pages

These pages were added in December 2026. Their code is in `book.py` (marked `# ---------- new page: <id>`), and their translations are at the end of each `lang_*.py`:
- For Grown-ups & Teachers
- Swap Shop: The Trading Chain
- Now or Later?
- What Makes Good Money? / Only 21 Million
- Piggy's Secret Seal
- Spot the Scam!
- Who Finds the Block?
- Build a Block

Each page has a `check_<id>()` function that `check_answers.py` runs. Their answers are on "Answers (part 4)".
`home_talk()` draws the TALK ABOUT IT AT HOME box.
