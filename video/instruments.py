#!/usr/bin/env python3
"""The music's instruments, made from sine waves and noise (no samples, nothing to license), and two helpers
sound.py uses: read_wav (a 48 kHz WAVE file as samples) and compress (a voice evened out). Imported by sound.py;
the random generator is seeded, so the music is the same every time.
"""
import wave
import numpy as np

SR = 48000
rng = np.random.default_rng(21)


def read_wav(path):
    with wave.open(path) as w:
        assert w.getsampwidth() == 2 and w.getframerate() == SR, path
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768
        return x.reshape(-1, w.getnchannels()).mean(axis=1)


def compress(x, thr=-16.0, ratio=3.0, hop=240):
    """The voice evened out: above thr (dB under its peak), its level rises a third as fast; then
    back to a peak of 1."""
    n = len(x) // hop * hop
    level = 20 * np.log10(np.maximum(np.abs(x[:n]).reshape(-1, hop).max(axis=1), 1e-6))
    want = np.where(level > thr, (thr - level) * (1 - 1 / ratio), 0.0)
    g, out = 0.0, np.empty_like(want)
    for i, w in enumerate(want):                             # quick to turn down (5 ms), slower up (120 ms)
        g += (w - g) * (1.0 if w < g else 0.04)
        out[i] = g
    gain = np.interp(np.arange(len(x)), np.arange(len(out)) * hop + hop / 2, 10 ** (out / 20))
    y = x * gain
    return y / np.abs(y).max()


# ---------------------------------------------------------------- the music's instruments

def times(dur):
    return np.arange(int(dur * SR)) / SR


def TAIL(n, fade=int(0.005 * SR)):
    """1, then down to 0 over the last 5 ms (and up from 0 over the first 1 ms): no clicks."""
    return np.minimum(1, np.minimum(np.arange(n) + 1, np.arange(n)[::-1] + 1) / np.array([48, fade]).reshape(2, 1)).min(axis=0) if n else np.ones(0)


def band(x, lo=None, hi=None):
    """x, its frequencies below lo and above hi turned down (gently, 24 dB an octave)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo:
        m /= 1 + (lo / np.maximum(f, 1)) ** 4
    if hi:
        m /= 1 + (f / hi) ** 4
    return np.fft.irfft(X * m, len(x))


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def pluck(f, dur):
    """A nylon string plucked: its harmonics, the higher ones dying sooner; damped after dur."""
    t = times(dur + 0.08)
    x = np.zeros_like(t)
    for k in range(1, min(14, int(9000 / f)) + 1):
        a = abs(np.sin(k * np.pi * 0.2)) / k ** 1.05
        x += a * np.sin(2 * np.pi * f * k * (1 + 0.00005 * k * k) * t + rng.uniform(0, 2 * np.pi)) * np.exp(-(1.6 + 0.9 * k ** 1.3) * t)
    x *= (1 - np.exp(-t / 0.002)) * (1 - np.clip((t - dur) / 0.06, 0, 1))
    return x * 0.5


def bell(f, dur=1.8):
    """A glockenspiel bar: its partials (1, 2.76, 5.40, 8.93), the higher ones short."""
    t = times(dur)
    x = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / tau)
            for r, a, tau in [(1, 1.0, 0.9), (2.76, 0.32, 0.35), (5.40, 0.14, 0.15), (8.93, 0.06, 0.07)])
    return x * (1 - np.exp(-t / 0.0008)) * (1 - np.clip((t - dur + 0.2) / 0.2, 0, 1))


def pad(notes, dur, detune=0.0):
    t = times(dur)
    x = np.zeros_like(t)
    for m in notes:
        f = hz(m) * 2 ** (detune / 1200)
        x += sum(a * np.sin(2 * np.pi * f * k * t) for k, a in [(1, 1.0), (2, 0.28), (3, 0.12), (4, 0.05)])
    env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.7)
    return x * env / len(notes)


def bass(f, dur):
    t = times(dur + 0.04)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    env = (1 - np.exp(-t / 0.004)) * (0.7 + 0.3 * np.exp(-t / 0.15)) * (1 - np.clip((t - dur) / 0.04, 0, 1))
    return np.tanh(1.4 * x * env) * 0.8


def kick():
    t = times(0.4)
    f = 47 + 110 * np.exp(-t / 0.032)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.17)
    return x + 0.15 * rng.uniform(-1, 1, len(t)) * np.exp(-t / 0.003)


def clap():
    t = times(0.35)
    n = band(rng.uniform(-1, 1, len(t)), 900, 5000)
    env = sum(np.exp(-np.maximum(t - d, 0) / 0.008) * (t >= d) for d in (0, 0.011, 0.022)) * 0.5 + np.exp(-t / 0.1) * (t >= 0.022)
    return n * env * 1.6 + 0.25 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04)


def shaker():
    t = times(0.09)
    return band(rng.uniform(-1, 1, len(t)), 6000) * (1 - np.exp(-t / 0.004)) * np.exp(-t / 0.024)


def crash(dur=2.8):
    t = times(dur)
    return band(rng.uniform(-1, 1, len(t)), 3500, 14000) * np.exp(-t / 0.8) * (1 - np.exp(-t / 0.002))


def riser(dur):
    t = times(dur)
    return band(rng.uniform(-1, 1, len(t)), 1500, 9000) * (t / dur) ** 2.5
