"""Precompute the waveform and a 16-band spectrum of the song for index.html.

Baked into the page so the visuals react to the music even when it's opened
from file:// (where Web Audio can't read the track).

    python3 tools/analyze.py teenage-dream.m4a   # paste output into the #audio-data script in index.html
"""
import json
import subprocess
import sys

import numpy as np

SR, FPS, BANDS, BARS = 22050, 15, 16, 140
ALPHA = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"  # 64 levels, one char each


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def waveform(x):
    rms = np.array([np.sqrt(np.mean(c ** 2)) for c in np.array_split(x, BARS)])
    return np.round(rms / rms.max(), 3).tolist()


def spectrum(x):
    hop, win = SR // FPS, 2048
    edges = np.geomspace(40, 11000, BANDS + 1)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    idx = [(freqs >= lo) & (freqs < hi) for lo, hi in zip(edges, edges[1:])]
    window = np.hanning(win)
    frames = []
    for start in range(0, len(x) - win, hop):
        mag = np.abs(np.fft.rfft(x[start:start + win] * window))
        frames.append([mag[m].mean() for m in idx])
    s = np.log1p(np.array(frames) * 10)
    lo, hi = np.percentile(s, 5, axis=0), np.percentile(s, 99, axis=0)  # per-band normalise
    s = np.clip((s - lo) / (hi - lo), 0, 1)
    return "".join(ALPHA[int(v * 63)] for v in s.ravel())


if __name__ == "__main__":
    x = decode(sys.argv[1])
    spec = spectrum(x)
    assert len(spec) % BANDS == 0 and set(spec) <= set(ALPHA)
    json.dump({"fps": FPS, "bands": BANDS, "wave": waveform(x), "spec": spec}, sys.stdout)
