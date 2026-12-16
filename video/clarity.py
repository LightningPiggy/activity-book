#!/usr/bin/env python3
"""How clearly the voice-over comes through: every line is cut from a track and handed to macOS's own on-device
speech recogniser (transcribe.swift, Speech framework's SpeechTranscriber); what it hears is set against what was
said (work/said.json, written by sound.py). A word it misses, or only just catches, is a word a child may miss too.

    python3 video/clarity.py voice        # the voice track alone (work/voice.wav)
    python3 video/clarity.py mix          # the finished sound, music and all (work/sound.wav)
    python3 video/clarity.py hard [dB]    # a stress test: the music and little sounds dB louder (default 10), all
                                          # heard through a small speaker (300-3400 Hz, like a phone call)
    video/venv/bin/python video/clarity.py raw af_heart 1.0 ["a line" ...]   # the voice's own output, no processing
    video/venv/bin/python video/clarity.py raw af_heart 1.0 "Lightning Piggee||Lightning Piggy"   # spelling||meaning

A word counts as clear when it is heard right with confidence of at least SURE. Made-up words (Hodlnaut) aren't
scored: the recogniser can't know them.
"""
import difflib, json, os, re, subprocess, sys, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work")
SR = 48000
SURE = 0.6
SKIP = {"hodlnaut", "hoddle", "naut"}
NUM = {"6": "six", "14": "fourteen", "24": "twenty four", "49": "forty nine", "31": "thirty one", "58": "fifty eight", "4": "four"}


def tool():
    exe = os.path.join(WORK, "transcribe")
    src = os.path.join(HERE, "transcribe.swift")
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
        subprocess.run(["swiftc", "-O", "-parse-as-library", src, "-o", exe], check=True)
    return exe


US = {"colour": "color", "favourite": "favorite"}       # the recogniser writes American spelling


def words(text):
    text = text.lower().replace("-", " ").replace("’", "'")
    text = re.sub(r"[a-z]+", lambda m: US.get(m.group(), m.group()), text)
    text = re.sub(r"\d+", lambda m: NUM.get(m.group(), m.group()), text)
    return re.findall(r"[a-z']+", text)


def transcribe(paths):
    out = subprocess.run([tool(), *paths], capture_output=True, text=True, check=True).stdout
    heard, cur = {}, None
    for line in out.splitlines():
        if line.startswith("## "):
            cur = line[3:]
            heard[cur] = []
        elif cur and line.count("\t") >= 3:
            a, b, c, w = line.split("\t", 3)
            for x in words(w):
                heard[cur].append((x, float(c)))
    return heard


def score(said, heard):
    want = [w for w in words(said) if w not in SKIP]
    got = [w for w, _ in heard if w not in SKIP]
    conf = [c for w, c in heard if w not in SKIP]
    sm = difflib.SequenceMatcher(None, want, got, autojunk=False)
    clear, problems = 0, []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                if conf[j1 + k] >= SURE:
                    clear += 1
                else:
                    problems.append(f"{want[i1 + k]}? ({conf[j1 + k]:.2f})")
        elif op in ("replace", "delete"):
            problems.append(f"{' '.join(want[i1:i2])} -> {' '.join(got[j1:j2]) or '(nothing)'}")
        elif op == "insert":
            problems.append(f"+ {' '.join(got[j1:j2])}")
    return clear, len(want), problems


def read(path):
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, w.getnchannels()).mean(axis=1)


def small_speaker(x):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = 1 / (1 + (300 / np.maximum(f, 1)) ** 4) / (1 + (f / 3400) ** 4)
    return np.fft.irfft(X * m, len(x))


def cut(track, lines, tmp, louder=None):
    if louder is None:
        x = read(track)
    else:
        mix, bed = read(os.path.join(WORK, "sound.wav")), read(os.path.join(WORK, "bed.wav"))
        x = small_speaker((mix - bed) + bed * 10 ** (louder / 20))      # the voice as in the mix, the bed louder
        x = x / np.abs(x).max() * 0.9 * 32767
    paths = []
    for k, l in enumerate(lines):
        a, b = int((l["t"] - 0.05) * SR), int((l["t"] + l["length"] + 0.2) * SR)
        p = os.path.join(tmp, f"line{k:02d}.wav")
        with wave.open(p, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes(x[max(0, a):b].astype("<i2").tobytes())
        paths.append(p)
    return paths


def raw(voice, speed, texts, tmp):
    sys.path.insert(0, HERE)
    from sound import SAY_AS
    from voice import speak
    paths = []
    for k, t in enumerate(texts):
        for w, how in SAY_AS.items():
            t = t.replace(w, how)
        p = os.path.join(tmp, f"raw{k:02d}.wav")
        x = speak(t, voice, speed)
        with wave.open(p, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
        paths.append(p)
    return paths


def report(lines, paths):
    heard = transcribe(paths)
    total = sure = 0
    for l, p in zip(lines, paths):
        h = heard.get(p, [])
        clear, n, problems = score(l["words"], h)
        total += n; sure += clear
        mark = "ok " if not problems else "-- "
        print(f"{mark}{l.get('t', 0):6.1f}  {clear:2d}/{n:2d}  {l['words']}" + (f"  [{l['length']:.2f} s]" if "length" in l else ""))
        if problems:
            print(f"            heard: {' '.join(w for w, _ in h)}")
            print(f"            {'; '.join(problems)}")
    print(f"\n{sure} of {total} words clear ({100 * sure / max(total, 1):.0f}%)")
    return sure, total


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "mix"
    lines = json.load(open(os.path.join(WORK, "said.json")))
    with tempfile.TemporaryDirectory() as tmp:
        if mode == "raw":
            voice, speed = sys.argv[2], float(sys.argv[3])
            texts = sys.argv[4:] or [l["words"] for l in lines]
            pairs = [t.split("||") if "||" in t else (t, t) for t in texts]     # "what the voice reads||what it means"
            lines = [{"t": 0, "words": want} for _, want in pairs]
            paths = raw(voice, speed, [said for said, _ in pairs], tmp)
            for l, p in zip(lines, paths):
                with wave.open(p) as w:
                    l["length"] = w.getnframes() / w.getframerate()
            report(lines, paths)
        else:
            track = os.path.join(WORK, "voice.wav" if mode == "voice" else "sound.wav")
            louder = float(sys.argv[2]) if mode == "hard" and len(sys.argv) > 2 else (10.0 if mode == "hard" else None)
            report(lines, cut(track, lines, tmp, louder))


if __name__ == "__main__":
    main()
