"""The voice-over's voice: Kokoro (https://huggingface.co/hexgrad/Kokoro-82M), an open source voice model (Apache
2.0) that runs on this computer, with its voice "af_heart". Needs the video's own Python (video/venv, see the README);
the model is fetched from Hugging Face the first time.

    speak("Hey! I'm Lightning Piggy!")             # -> the words said, 48 kHz, mono, -1..1
    speak("...", speed=1.1)                         # a little faster
    speak("...and [Hodlnaut](/hˈɑdᵊlnɔt/)...")      # a word said from its sounds (Kokoro's own markup)
"""
import numpy as np

SR = 48000          # the video's rate; Kokoro's own is 24 kHz
VOICE = "af_heart"
_pipe = None


def speak(text, voice=VOICE, speed=1.0):
    """text said by the voice, at SR, as one take (not split into sentences, so a line keeps its own flow)."""
    global _pipe
    if _pipe is None:
        from kokoro import KPipeline
        _pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
    x = np.concatenate([np.asarray(a, dtype=float) for _, _, a in _pipe(text, voice=voice, speed=speed, split_pattern=None)])
    return np.fft.irfft(np.fft.rfft(x), 2 * len(x)) * 2      # 24 -> 48 kHz: the same sound, twice the samples
