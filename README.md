# Lightning Piggy: Colour, Puzzle & Learn

The Lightning Piggy activity book and its online quests, for smart savers aged 6-14: colouring, puzzles and
learning about saving, sats and Bitcoin with the Lightning Piggy heroes. In English, Danish, German and Spanish.
Free to print and share.

- **The book**: 58 A4 pages to print at home, a PDF in each language, on
  [lightningpiggy.com/community/educators](https://lightningpiggy.com/community/educators/), with its intro video.
- **Lightning Piggy Quests**: 31 quests in the browser, on phones, tablets and computers, at
  [lightningpiggy.com/quests](https://lightningpiggy.com/quests/). No accounts, nothing sent anywhere: the nym, bolts,
  answers and drawings stay on the device.

The book, the quests and the video share their text, translations and art, so they live together here. The PDFs and
the video aren't kept in this repository: they're built from it, and the website serves its own copies.

## What's here

- `generator/`: builds the book with Python and ReportLab. Once, `./setup.sh` fetches the heroes' artwork from
  LightningPiggy's own repositories (website, LightningPiggyApp, lightning-piggy-mobile) and makes a Python
  environment. Then `./venv/bin/python book.py` builds the English book, `./venv/bin/python build_lang.py da` (or
  `de`, `es`) a translated one, and `./venv/bin/python check_answers.py` (`--lang da`, ...) checks every answer page
  against its puzzles. Its README says more.
- `online/`: the quests. `index.html` and `core.js` run the page; each quest is a file in `quests/`, with its
  test in `dev/tests/`. `node online/dev/harness.mjs` runs every quest in every language (or name some:
  `node online/dev/harness.mjs mazes map`). `QUESTS.md` says how to write a quest.
  `python3 online/make-site-copy.py "<website checkout>/public/quests"` copies them into the website
  (LightningPiggy/website), with a COPY.md naming the commit the copy was made from.
- `video/`: the intro video, drawn frame by frame by `intro.html`, with a voice-over by Kokoro, an open source voice model
  (Apache 2.0, `voice.py`), and music made from sine waves and noise (`sound.py`). Its README says how to make it again.

## Licence

The code and the book's words: GPL-3.0 (`LICENSE`), as the Lightning Piggy website.

The pictures come from LightningPiggy's own repositories, under their licences (`generator/setup.sh` fetches them
for the book; `online/img/` and `video/assets/` hold pictures made from them):

- [LightningPiggy/website](https://github.com/LightningPiggy/website) (GPL-3.0): the Lightning Piggy mascot and
  logo, and the heroes Hodlnaut, Schifty, Craig, the White Rabbit, Satoshi, Hal and Torogoz.
- [LightningPiggy/LightningPiggyApp](https://github.com/LightningPiggy/LightningPiggyApp) (MIT): the heroes
  Lightning Chicken, Dino, Dog, Honey Badger, Lion, Llama, Penguin and Squirrel, McPiggy, Lightning Piggy Love,
  and Kiki, Rufus, Toby and Ubel Owl.
- [LightningPiggy/lightning-piggy-mobile](https://github.com/LightningPiggy/lightning-piggy-mobile) (MIT): the bee,
  the whale, the wise owl and the cat on the wallet cards.

Their MIT notices are in `NOTICE`. Kiki, Rufus, Toby and Ubel Owl are Ubel Owl Studios' characters, from their
series Kiki & Rufus.

The fonts keep their own licences, next to them in `fonts/`: Luckiest Guy under the Apache License 2.0 and Andika
under the SIL Open Font License 1.1.
