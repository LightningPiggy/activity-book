#!/usr/bin/env python3
"""The intro video's sound, from the cues intro.html?cues saves (work/cues.json: every line of the voice-over, each
part of the film, and the little sounds, at their seconds): the voice-over, said by macOS's own `say`; little sounds
(hops, landings, pops as things appear, bells for each bolt, chimes, a soft whoosh between scenes); and music, happy
and calm, made here from sine waves and noise with the instruments in instruments.py: nothing to
license. -> work/sound.wav and work/sound.m4a (AAC), for mux.swift.

    python3 video/sound.py [--voice "Joelle (Enhanced)"] [--rate 160]

Clear speech: the voice is a little slower (160 words a minute, faster only for a line that must), cleaned up below
90 Hz and given more presence (2-6 kHz, where the consonants are). While it speaks, the music and the little sounds
are turned well down, and more again in the speech range (0.7-5 kHz), so bells and chimes never cover words.
Made-up words are said from a spelling the voice reads well (SAY_AS); the screen keeps the real ones. The voice says
a shorter script written for the ear (SPOKEN), not the written lines.

The music: 104 beats a minute in C major (C, Am, F, G); a ukulele, a pad, bass and soft drums; bells when the book
opens, online and at the end; it ends on a last chord as the last words are said ("end" in the cues) and rings out.
"""
import argparse, json, os, subprocess, tempfile, wave
import numpy as np
from instruments import SR, TAIL, band, bass, bell, hz, kick, pad, pluck, read_wav, shaker, times, compress, clap

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")
CUES = json.load(open(os.path.join(WORK, "cues.json")))
LENGTH = CUES["length"]
N = int(SR * LENGTH)
MAX_RATE = 200
rng = np.random.default_rng(12)
AT = lambda kind: [c for c in CUES["cues"] if c["kind"] == kind]


class Track:
    """A stereo track, and what's sent to the room (a soft reverb)."""
    def __init__(self):
        self.dry = np.zeros((2, N))
        self.wet = np.zeros((2, N))

    def add(self, x, t, pan=0.0, gain=1.0, send=0.0):
        i = int(round(t * SR))
        if i >= N or i < 0:
            return
        x = x[:N - i] * TAIL(len(x[:N - i]))
        lr = (np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4))
        for c in (0, 1):
            self.dry[c, i:i + len(x)] += gain * lr[c] * x
            if send:
                self.wet[c, i:i + len(x)] += send * gain * lr[c] * x

    def out(self, room=0.12):
        t = times(1.6)
        ir = np.stack([band(rng.uniform(-1, 1, len(t)), 200, 7000) * np.exp(-t / 0.24) for _ in range(2)])
        ir[:, :int(0.012 * SR)] = 0
        size = 1 << int(np.ceil(np.log2(N + len(t))))
        y = self.dry.copy()
        for c in (0, 1):
            y[c] += room * np.fft.irfft(np.fft.rfft(self.wet[c], size) * np.fft.rfft(ir[c], size), size)[:N]
        return y


# ---------------------------------------------------------------- the voice-over

SAY_AS = {"Hodlnaut": "Hoddle-naut", "nym": "nim"}    # how the voice should read these words

# How each line is read aloud. The written lines (intro.html) read like a page; spoken, their lists and colons came
# out with a stiff rhythm, and some words came out blurred. So the voice says a script written for the ear, and
# tested with clarity.py (macOS's speech recogniser): short sentences, no swallowed little words ("colour in",
# "and", "or"), no words the voice blurs ("sudoku" -> "pseudo", "earns" -> "turns", "them all" -> "them well").
# The film shows no captions, so only the sound changes; the website's captions (captions.py) show what the voice says.
SPOKEN = {
    "Hello! It's me, Lightning Piggy!": "Hey! I'm Lightning Piggy!",
    "I've made something new for you: a book to colour, puzzle and learn.":
        "I've made a new book for you, full of fun things to do.",
    "The Lightning Piggy activity book: fifty-eight pages to print at home, for ages six to fourteen.":
        "My activity book, for smart savers aged six to fourteen. You can print it at home!",
    "Colour all the Lightning heroes, from Hodlnaut the space cat to Satoshi the owl.":
        "Colour all my hero friends: Satoshi the owl, and Hodlnaut the space kitty.",
    "Find your way through mazes, hunt for hidden words, and crack a hero sudoku and a crossword.":
        "Find your way through mazes. Do word searches. Then crack a number puzzle and a crossword!",
    "Learn how sats add up, break Satoshi's secret codes, and find out why a cypherpunk keeps private things private.":
        "Add up your little sats. Crack secret codes. Discover why some things should stay private.",
    "Then invent your own hero, track your savings, and earn your Smart Saver certificate.":
        "Then make up your own hero, and get your Smart Saver certificate!",
    "In English, Danish, German and Spanish!": "It comes in English, Danish, German and Spanish.",
    "Lightning Piggy Quests: thirty-one quests to play on a phone, a tablet or a computer.":
        "Lightning Piggy Quests! Thirty-one quests to play on your phone, your tablet and your computer.",
    "Guide Piggy through the maze,": "Now guide Piggy through the maze.",
    "fill your favourite hero with colour,": "Colour your favourite hero!",
    "solve the crossword,": "Solve the crossword.",
    "and decide what's safe to share online.": "And learn what's safe to share online.",
    "Every quest you finish earns a lightning bolt. Collect them all for your certificate!":
        "Finish a quest to win a lightning bolt. Then collect every single one!",
    "No accounts, and no tracking: your nym, your bolts and your drawings stay on your own device.":
        "No accounts, and no tracking. Everything stays on your own device.",
    "Print the book, play the quests, and learn about bitcoin together.":
        "So print the book, and play every quest together!",
}


def say(text, voice, rate, tmp):
    text = SPOKEN.get(text, text)
    for w, how in SAY_AS.items():
        text = text.replace(w, how)
    path = os.path.join(tmp, "line.wav")
    subprocess.run(["say", "-v", voice, "-r", str(rate), "--file-format=WAVE", "--data-format=LEI16@48000",
                    "-o", path, text], check=True)
    x = read_wav(path)
    loud = np.nonzero(np.abs(x) > 0.004)[0]
    return x[max(0, loud[0] - 240): loud[-1] + 2400] if len(loud) else x


SAID = []     # each line as it was said: start, length, words (-> work/said.json, for clarity.py)


def voice_over(voice, rate):
    track = np.zeros(N)
    lines = AT("say")
    print(f"Voice-over ({voice}):")
    late = []
    with tempfile.TemporaryDirectory() as tmp:
        for k, c in enumerate(lines):
            at, text = c["t"], c["words"]
            room = (lines[k + 1]["t"] if k + 1 < len(lines) else LENGTH - 0.8) - at - 0.2
            r = rate
            x = say(text, voice, r, tmp)
            while len(x) / SR > room and r < MAX_RATE:
                r = min(MAX_RATE, r + 8)
                x = say(text, voice, r, tmp)
            fits = len(x) / SR <= room
            if not fits:
                late.append(text)
            print(f"  {at:6.2f} s  {len(x) / SR:5.2f} of {room:5.2f} s  {r} wpm  {'' if fits else 'TOO LONG  '}{SPOKEN.get(text, text)[:72]}")
            i = int(at * SR)
            track[i:i + len(x)] += (x * TAIL(len(x)))[:N - i]
            SAID.append({"t": at, "length": round(len(x) / SR, 3), "words": SPOKEN.get(text, text)})
    if late:
        print("These lines run into the next one:", *late, sep="\n  ")
    track = band(track, 90)                                          # no rumble
    track = track + 0.45 * band(track, 2000, 6000)                   # presence: about +3 dB for the consonants
    return compress(track / np.abs(track).max())


# ---------------------------------------------------------------- the little sounds

def boop(f, dur=0.16):
    """A hop: a soft, round note gliding up."""
    t = times(dur)
    glide = f * (1 + 0.7 * (1 - np.exp(-t / 0.05)))
    x = np.sin(2 * np.pi * np.cumsum(glide) / SR) + 0.18 * np.sin(4 * np.pi * np.cumsum(glide) / SR)
    return x * (1 - np.exp(-t / 0.004)) * np.exp(-t / 0.06)


def pat():
    """A landing: a low, soft thump."""
    t = times(0.18)
    f = 95 + 60 * np.exp(-t / 0.02)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05)
    return x + 0.12 * band(rng.uniform(-1, 1, len(t)), 300, 2500) * np.exp(-t / 0.012)


def bubble(f=620):
    """Something popping up: a quick bubble, the pitch rising."""
    t = times(0.12)
    glide = f * (0.7 + 0.6 * (1 - np.exp(-t / 0.03)))
    return np.sin(2 * np.pi * np.cumsum(glide) / SR) * (1 - np.exp(-t / 0.002)) * np.exp(-t / 0.035)


def marimba(f, dur=0.7):
    t = times(dur)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.32) + 0.28 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.07) \
        + 0.08 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.02)
    return x * (1 - np.exp(-t / 0.0015))


def whoosh(dur=0.7):
    t = times(dur)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return band(rng.uniform(-1, 1, len(t)), 600, 4500) * env


PENTA = [72, 74, 76, 79, 81, 84, 86, 88, 91, 93, 96, 98, 100, 103, 105]   # C major's five notes, going up


def effects():
    fx = Track()
    for c in AT("hop"):
        fx.add(boop(330), c["t"], c["pan"] * 0.6, 0.2, 0.15)
    for c in AT("land"):
        fx.add(pat(), c["t"], c["pan"] * 0.5, 0.26)
        if c.get("note") is not None:
            fx.add(marimba(hz(PENTA[c["note"] + 2])), c["t"], c["pan"] * 0.6, 0.16, 0.3)
    for c in AT("pop"):
        if c.get("note") is not None:                         # the bolts, one bell each, going up
            fx.add(bell(hz(PENTA[round(c["note"] * (len(PENTA) - 1) / 20)]), 0.9), c["t"], -0.3 + 0.035 * c["note"], 0.09, 0.4)
        else:
            fx.add(bubble(560 + 140 * rng.random()), c["t"], c.get("pan", 0) * 0.5, 0.18, 0.2)
    for c in AT("chime"):
        notes = [88, 91] if c.get("small") else [88, 91, 96, 100]
        for k, m in enumerate(notes):
            fx.add(bell(hz(m), 1.2), c["t"] + 0.065 * k, c["pan"] * 0.5 + 0.15 * (k - 1.5), 0.07, 0.5)
    for c in AT("whoosh"):
        fx.add(whoosh(), c["t"] - 0.25, 0.0, 0.06, 0.4)
    return fx.out(0.1)


# ---------------------------------------------------------------- the music

BEAT = 60 / 104
BAR = 4 * BEAT
END = AT("end")[0]["t"]                       # the last words: the last chord
FINAL = int(END // BAR)                       # its bar; the bars start BAR apart before it
T0 = END - FINAL * BAR
UKE = {"C": [67, 60, 64, 72], "Am": [69, 60, 64, 69], "F": [69, 60, 65, 69], "G": [67, 62, 67, 71]}
ROOT = {"C": 48, "Am": 45, "F": 41, "G": 43}
PAD = {"C": [60, 64, 67], "Am": [60, 64, 69], "F": [60, 65, 69], "G": [59, 62, 67]}
TUNE = [
    {"C": [(0, 1, 76), (1, 1, 79), (2, 2, 76)], "Am": [(0, 1, 72), (1, 1, 76), (2, 2, 81)],
     "F": [(0, 1, 77), (1, 1, 76), (2, 1, 74), (3, 1, 72)], "G": [(0, 1, 74), (1, 1, 71), (2, 2, 79)]},
    {"C": [(0, .5, 79), (.5, .5, 81), (1, 1, 79), (2, 2, 76)], "Am": [(0, 1, 76), (1, 1, 72), (2, 2, 69)],
     "F": [(0, 1, 72), (1, 1, 74), (2, 1, 77), (3, 1, 76)], "G": [(0, 2, 74), (2, 1, 71), (3, 1, 74)]},
]
STRUM = [(0, "D", 0.9), (3, "U", 0.5), (4, "D", 0.7), (6, "U", 0.5)]
BELLS = {"book", "quests", "bolts", "end"}        # parts with the bell tune
QUIET = {"hello", "online", "private"}             # parts with only the gentle strum


def section(t):
    name = "hello"
    for c in AT("part"):
        if c["t"] <= t:
            name = c["name"]
    return name


def music():
    m = Track()
    for k, n in enumerate([72, 76, 79, 84]):                          # the start: bells going up
        m.add(bell(hz(n), 2.4), 0.1 + 0.2 * k, 0.3, 0.15, 0.5)
    for d in (-4, 4):
        m.add(pad(PAD["C"], T0 + 0.8), 0.0, -0.6 if d < 0 else 0.6, 0.2, 0.4)
    for bar in range(FINAL + 1):
        t0 = T0 + bar * BAR
        if t0 < -0.01:
            continue
        name = "C" if bar >= FINAL else ["C", "Am", "F", "G"][bar % 4]
        part = section(t0 + 0.1)
        if bar == FINAL:                                              # the last chord, let ring
            for k, n in enumerate(UKE["C"]):
                m.add(pluck(hz(n), 3.4), t0 + 0.02 * k, -0.3 + 0.2 * k, 0.5, 0.3)
            for k, n in enumerate([84, 88, 91, 96]):
                m.add(bell(hz(n), 3.0), t0 + 0.09 * k, 0.3, 0.2, 0.5)
            m.add(bass(hz(36), 3.0), t0, 0.0, 0.45)
            m.add(kick(), t0, 0.0, 0.4)
            for d in (-4, 4):
                m.add(pad(PAD["C"] + [72], LENGTH - t0, d), t0, -0.6 if d < 0 else 0.6, 0.18, 0.4)
            break
        soft = part in QUIET
        for k, (e, way, v) in enumerate(STRUM):
            if soft and e:
                continue
            nxt = STRUM[k + 1][0] if k + 1 < len(STRUM) else 8
            dur = (nxt - e) * BEAT / 2 + 0.05
            strings = UKE[name] if way == "D" else UKE[name][::-1][:3]
            for j, n in enumerate(strings):
                m.add(pluck(hz(n), dur), t0 + e * BEAT / 2 + 0.014 * j, -0.35 + 0.23 * j, 0.34 * v, 0.25)
        for d in (-5, 5):
            m.add(pad(PAD[name], BAR + 0.3, d), t0, -0.7 if d < 0 else 0.7, 0.12, 0.4)
        if not soft:
            r = ROOT[name]
            for b, ln, n in [(0, 1.5, r), (2, 1.5, r + 7), (3.5, 0.5, r + 12)]:
                m.add(bass(hz(n), ln * BEAT - 0.03), t0 + b * BEAT, 0.0, 0.34)
            for b in (0, 2):
                m.add(kick(), t0 + b * BEAT, 0.0, 0.32)
            if part in ("clips", "bolts"):
                for b in (1, 3):
                    m.add(clap(), t0 + b * BEAT, 0.2, 0.12, 0.3)
            for e in range(8):
                m.add(shaker(), t0 + e * BEAT / 2, -0.4, 0.07 if e % 2 else 0.045)
        if part in BELLS:
            for b, ln, n in TUNE[bar % 2][name]:
                m.add(bell(hz(n), max(0.9, ln * BEAT + 0.6)), t0 + b * BEAT, 0.35, 0.2, 0.45)
    end = np.clip((LENGTH - times(LENGTH)) / 2.0, 0, 1)
    return m.out() * end


# ---------------------------------------------------------------- together

def mix(voice, mus, fx):
    hop = int(0.01 * SR)
    frames = np.abs(voice[:len(voice) // hop * hop]).reshape(-1, hop).max(axis=1) > 0.02
    talk = np.zeros(len(frames))
    level = 0.0
    for i in range(len(frames)):                                      # the music turned down while the voice speaks
        on = frames[i:i + 12].any()
        level += (1 - level) * 0.25 if on else -level * 0.025
        talk[i] = level
    talk = np.repeat(talk, hop)
    talk = np.concatenate([talk, np.full(N - len(talk), talk[-1])])
    mus = mus / np.sqrt(np.mean(mus ** 2)) * 0.09
    fx = fx / np.abs(fx).max() * 0.4
    bed = mus * (1 - 0.72 * talk) + fx * (1 - 0.6 * talk)           # about -11 dB music, -8 dB little sounds
    for c in (0, 1):                                                 # and a further -8 dB where speech lives
        bed[c] -= 0.6 * talk * band(bed[c], 700, 5000)
    out = bed + voice * 0.9
    k = 0.89 / np.abs(out).max()
    write_wav(os.path.join(WORK, "bed.wav"), bed * k)                 # music and little sounds, as in the mix
    return out * k


def write_wav(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x.T, -1, 1) * 32767).astype("<i2").tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="Joelle (Enhanced)")
    ap.add_argument("--rate", type=int, default=160)
    a = ap.parse_args()
    voice = voice_over(a.voice, a.rate)
    json.dump(SAID, open(os.path.join(WORK, "said.json"), "w"), indent=1)
    write_wav(os.path.join(WORK, "voice.wav"), np.stack([voice, voice]))
    print("Little sounds, music...")
    out = mix(voice, music(), effects())
    wav = os.path.join(WORK, "sound.wav")
    write_wav(wav, out)
    # the film's sound, after the title card's quiet (sound.wav itself keeps the film's own times, for clarity.py)
    card = os.path.join(WORK, "sound-card.wav")
    write_wav(card, np.concatenate([np.zeros((2, int(CUES.get("card", 0) * SR))), out], axis=1))
    m4a = os.path.join(WORK, "sound.m4a")
    subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "192000", card, m4a], check=True)
    print(f"{wav}\n{m4a}")


if __name__ == "__main__":
    main()
