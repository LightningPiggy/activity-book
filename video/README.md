# The intro video

`Lightning Piggy - Colour, Puzzle & Learn intro.mp4` (in the project folder): 104 seconds, 1920 x 1080, 30 frames a
second, H.264, with a voice-over and music (AAC). Lightning Piggy introduces the activity book (the PDF), then
Lightning Piggy Quests (the online quests).

| Seconds | Scene |
| --- | --- |
| 0-8.5 | Hello: Piggy hops in, friends peek in, "Colour, Puzzle & Learn!" |
| 8.5-15.5 | The book: the cover and its pages fan out; 58 pages, print at home, ages 6 to 14 |
| 15.5-22.5 | Colouring: Hodlnaut and Satoshi coloured in from their line art, beside two colouring pages |
| 22.5-30.5 | Puzzles: maze, word search, sudoku, crossword pages, each lit up as it's named |
| 30.5-39 | Learning: sats maths (coins dropping), Satoshi's codes (SAVE YOUR SATS decoding), the privacy page and a nym |
| 39-45.5 | Make it yours: invent a hero, the savings tracker, the Smart Saver certificate |
| 45.5-50.5 | Four languages: the English, Danish, German and Spanish covers |
| 50.5-56 | Now online: the cover turns into a phone |
| 56-64.5 | Lightning Piggy Quests: the quest map scrolls by; 31 quests, phone, tablet, computer, EN · DA · DE · ES |
| 64.5-80 | Quick looks at the real quests: maze, colouring, crossword, privacy |
| 80-87 | Bolts count up to 26 of 26, and the certificate appears |
| 87-94 | Private by design: no accounts, no tracking, stays on your device |
| 94-104 | The book and the quests together, everyone hops; "Bitcoin savings for the next generation", lightningpiggy.com |

## Files

- `intro.html`: draws every frame on a canvas. The words of the voice-over are `LINES` at the top; the scenes are
  `SCENES`. Its comment lists its URL options (`?t=`, `?play`, `?stills=`, `?save`, `?cues`).
- `serve.py`: serves the project folder on http://127.0.0.1:8768 and saves the frames, stills and cues it's sent.
- `render.mjs`: opens `intro.html` in headless Brave and waits until it has saved what was asked.
- `capture.mjs`: takes the phone screenshots of the real quests (`../online`) into `assets/quests/`.
- `sound.py`: the voice-over, little sounds and music, from `work/cues.json`. The voice reads a script written for
  the ear (`SPOKEN`), not the lines in `intro.html`; made-up words are said from a spelling it reads well (`SAY_AS`).
- `voice.py`: the voice, Kokoro (https://huggingface.co/hexgrad/Kokoro-82M), an open source voice model (Apache 2.0)
  that runs on this computer, with its voice "af_heart". It needs the video's own Python, `video/venv` (below).
- `clarity.py`, `transcribe.swift`: how clearly each spoken word comes through, by macOS's on-device speech
  recogniser: `clarity.py voice`, `mix`, `hard [dB]` (music louder, small speaker) or `raw VOICE SPEED "line"`.
  Each line is cut with 50 ms before it, so a first "And" can be missed by the check, not by a listener.
  `instruments.py`: the music's instruments, made from sine waves and noise (nothing to license).
- `encode.swift`, `mux.swift`: frames to MP4, then picture and sound together (macOS's AVFoundation).
- `sheet.py`: contact sheets of the stills, to look at.
- `faststart.py`: moves the MP4's index in front of its media, for the web (after `cover.py`).
- `captions.py`: the website's captions (WebVTT) of what the voice says, from `work/said.json`: `work/captions.vtt`.
- `cover.py`: puts the thumbnail (`intro.html?thumb`) into the MP4 as its cover picture, which Finder and players show.
- `assets/`: the book pages (rendered from the PDF), quest screenshots, the logo and mascot.

## Making it again

From the project folder. Brave is needed, and the book built first (`generator/`: `setup.sh`, then `book.py`), as
`intro.html` draws the heroes coloured in and as line art from the generator's `cache/`:

    uv venv --python 3.12 video/venv              # the voice's own Python, once (Kokoro needs 3.10 to 3.12)
    uv pip install --python video/venv/bin/python kokoro numpy \
      "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"
    node video/capture.mjs                       # only if the quests changed
    node video/render.mjs cues                   # the sound's cues
    video/venv/bin/python video/sound.py         # work/sound.m4a (the first time, the voice model is fetched)
    video/venv/bin/python video/clarity.py mix   # every word heard? (aim: 100%)
    node video/render.mjs save                   # every frame into video/work/frames/ (a few minutes)
    cd video && swiftc -O encode.swift -o work/encode && swiftc -O mux.swift -o work/mux
    work/encode work/frames work/video.mp4 8 105.5     # 1.5 s title card + the 104 s film
    work/mux work/video.mp4 work/sound.m4a "../Lightning Piggy - Colour, Puzzle & Learn intro.mp4"
    cd .. && node video/render.mjs thumb       # the cover picture: video/work/thumbnail.png
    sips -s format jpeg -s formatOptions 90 video/work/thumbnail.png --out video/work/thumbnail.jpg
    python3 video/cover.py "Lightning Piggy - Colour, Puzzle & Learn intro.mp4" video/work/thumbnail.jpg
    cp video/work/thumbnail.png "Lightning Piggy - Colour, Puzzle & Learn intro thumbnail.png"

The website's copy (lightningpiggy.com/community/educators/) is smaller, about 18 MB, with its index moved to the front
so it starts playing at once:

    cd video && work/encode work/frames work/web.mp4 1.1 105.5 && work/mux work/web.mp4 work/sound.m4a work/web-sound.mp4
    cd .. && python3 video/cover.py video/work/web-sound.mp4 video/work/thumbnail.jpg
    python3 video/faststart.py video/work/web-sound.mp4 lightning-piggy-activity-book.mp4
    python3 video/captions.py                  # its captions: video/work/captions.vtt -> lightning-piggy-activity-book.vtt

When only the sound changes, the pictures needn't be made again: `work/mux` takes the picture from any MP4 as it is,
so `work/mux work/video.mp4 work/sound.m4a ...` (the full-size film) and `work/mux <the website's MP4> work/sound.m4a
work/web-sound.mp4`, then cover.py on both and faststart.py on the website's, and the captions again.

After changing `LINES` or the timings in `intro.html`, run the cues and sound steps again too. To check a few
moments first: `node video/render.mjs "stills=5,30,60"` then `generator/venv/bin/python video/sheet.py`.
