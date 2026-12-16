#!/usr/bin/env python3
"""The intro video's captions (WebVTT), for the website's copy: what the voice says and when, from work/said.json
(written by sound.py) and the title card's length (work/cues.json), so they follow the sound whenever it's made again.

    python3 video/captions.py [out.vtt]          # default: video/work/captions.vtt

Each spoken line is split between its sentences. A caption is one sentence, or two short ones (one a caption line);
the next one starts where the voice starts again after a pause (work/voice.wav), else at its share of the line's
time. A sentence longer than a caption line (LINE characters) goes over two lines, broken after a comma or colon
where both halves fit, else at the space nearest its middle.
"""
import array
import json
import os
import re
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")
LINE = 44                      # characters a caption line, at most (about the usual 42)
OPENING = "[Cheerful music]"   # the music after the (silent) title card, before the first words
PAUSE = 0.06                   # seconds of silence between two sentences, at least


def stamp(t):
    m, s = divmod(max(0.0, t), 60)
    return f"{int(m // 60):02d}:{int(m % 60):02d}:{s:06.3f}"


def wrap(sentences):
    text = " ".join(sentences)
    if len(text) <= LINE:
        return text
    if len(sentences) == 2:
        return "\n".join(sentences)
    mid = len(text) // 2
    spaces = [i for i, c in enumerate(text) if c == " "]
    fits = [i for i in spaces if max(i, len(text) - i - 1) <= LINE]
    marks = [i for i in fits if text[i - 1] in ",:;"]
    cut = min(marks or fits or spaces, key=lambda i: abs(i - mid))
    return text[:cut] + "\n" + text[cut + 1:]


def voice():
    """The voice alone (work/voice.wav, the film's times), one channel, and its rate."""
    w = wave.open(os.path.join(WORK, "voice.wav"))
    assert w.getsampwidth() == 2, "voice.wav: 16-bit expected"
    x = array.array("h", w.readframes(w.getnframes()))
    return x[::w.getnchannels()], w.getframerate()


def restarts(x, sr, a, b):
    """Where the voice starts again after each pause between a and b (seconds)."""
    out, quiet, i0, i1 = [], 0, int(a * sr), min(len(x), int(b * sr))
    for i in range(i0, i1):
        if x[i] == 0:
            quiet += 1
        else:
            if quiet >= PAUSE * sr:
                out.append(i / sr)
            quiet = 0
    return out


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WORK, "captions.vtt")
    said = json.load(open(os.path.join(WORK, "said.json")))
    card = json.load(open(os.path.join(WORK, "cues.json"))).get("card", 0)
    x, sr = voice()
    cues = [(card, card + said[0]["t"] - 0.1, OPENING)]
    for s in said:
        start, length = card + s["t"], s["length"]
        groups = []
        for p in re.split(r"(?<=[.!?])\s+", s["words"].strip()):
            last = groups[-1] if groups else None
            if last and len(last) == 1 and len(last[0]) <= LINE and len(p) <= LINE:
                last.append(p)
            else:
                groups.append([p])
        total = sum(len(" ".join(g)) for g in groups)
        gaps = restarts(x, sr, s["t"], s["t"] + length)
        at, done = start, 0
        for k, g in enumerate(groups):
            done += len(" ".join(g))
            end = start + length * done / total
            if k + 1 < len(groups) and gaps:
                end = card + min(gaps, key=lambda r: abs(card + r - end))
            cues.append((at, end, wrap(g)))
            at = end
    # each caption stays up a little after the words, until the next one or 0.8 s, whichever comes first
    lines = ["WEBVTT", ""]
    for k, (a, b, text) in enumerate(cues):
        nxt = cues[k + 1][0] if k + 1 < len(cues) else b + 0.8
        lines += [f"{stamp(a)} --> {stamp(min(b + 0.8, nxt))}", text, ""]
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"{out}: {len(cues)} captions")


if __name__ == "__main__":
    main()
