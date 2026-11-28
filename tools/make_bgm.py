"""Generates a 64 s ambient bed for the Git explainer.

Deterministic, no external samples: a soft four-chord pad, a low drone, and a light
tick every two seconds marking the chapter rhythm. Output: 44.1 kHz mono WAV.
"""
import math
import wave
import sys

import numpy as np

SR = 44100
DUR = 64.0
N = int(SR * DUR)
t = np.arange(N) / SR

# A minor pad: Am - F - C - G, one chord every 8 s (8 bars over the film)
CHORDS = [
    (220.00, 261.63, 329.63),   # Am
    (174.61, 220.00, 261.63),   # F
    (261.63, 329.63, 392.00),   # C
    (196.00, 246.94, 293.66),   # G
]

pad = np.zeros(N)
seg = 8.0
for i in range(8):
    chord = CHORDS[i % 4]
    t0 = i * seg
    idx0 = int(t0 * SR)
    idx1 = min(int((t0 + seg) * SR), N)
    n = idx1 - idx0
    if n <= 0:
        continue
    tl = np.arange(n) / SR
    # slow attack / release envelope so chords breathe into each other
    env = np.minimum(1.0, tl / 2.2) * np.minimum(1.0, np.maximum(0.0, (seg - tl) / 2.6))
    env = np.clip(env, 0.0, 1.0) ** 1.3
    block = np.zeros(n)
    for k, f in enumerate(chord):
        detune = 1.0 + 0.0015 * (k - 1)
        for harm, amp in ((1.0, 0.55), (2.0, 0.12), (3.0, 0.045)):
            block += amp * np.sin(2 * math.pi * f * detune * harm * tl + (k + harm) * 0.7)
    pad[idx0:idx1] += block * env

pad *= 0.16

# low drone at A1, very quiet, keeps the bottom of the mix even
drone = 0.035 * np.sin(2 * math.pi * 55.0 * t) * (0.75 + 0.25 * np.sin(2 * math.pi * t / 16.0))

# chapter ticks: a soft filtered click every 2 s, skipping the first half second
rng = np.random.default_rng(20261128)
ticks = np.zeros(N)
step = 2.0
for k in range(1, int(DUR / step)):
    t0 = k * step
    n = int(0.05 * SR)
    idx = int(t0 * SR)
    if idx + n >= N:
        break
    burst = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.008 * SR))
    # one-pole low pass so it reads as a wooden tick, not noise
    alpha = 0.22
    sm = np.zeros(n)
    acc = 0.0
    for i in range(n):
        acc += alpha * (burst[i] - acc)
        sm[i] = acc
    ticks[idx:idx + n] += sm * (0.10 if k % 4 else 0.16)

mix = pad + drone + ticks

# gentle master fade in/out
fade = np.ones(N)
fi = int(1.2 * SR)
fo = int(2.0 * SR)
fade[:fi] = np.linspace(0.0, 1.0, fi) ** 1.5
fade[-fo:] = np.linspace(1.0, 0.0, fo) ** 1.5
mix *= fade

peak = float(np.max(np.abs(mix)))
if peak > 0:
    mix = mix / peak * 0.55  # about -5 dBFS peak, mixed down again in the film

pcm = (mix * 32767.0).astype("<i2")
out = sys.argv[1] if len(sys.argv) > 1 else "bgm.wav"
with wave.open(out, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", out, "peak", round(peak, 3), "samples", N)
