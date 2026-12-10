import sys, numpy as np, wave
sys.path.insert(0, "/home/claude/v3d"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import shcomp as B
from sfx import boom, pop, ding, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
def pad(d, fs, a=2.0):
    t = np.arange(int(d * SR)) / SR; y = sum(np.sin(2 * np.pi * f * t + np.sin(t * 0.3 * (k + 1))) for k, f in enumerate(fs)) / len(fs)
    return y * np.minimum(1, t / a) * np.minimum(1, (d - t) / a)
def heart(d):
    t = np.arange(int(d * SR)) / SR; y = np.zeros_like(t)
    for b in np.arange(0, d, 0.75):
        for o in (0, 0.18): m = (t >= b + o); y += m * np.sin(2 * np.pi * 50 * (t - b - o)) * np.exp(-(t - b - o) * 25) * (t < b + o + 0.25)
    return y
pl(pad(B.at("this morning"), (110, 164.8, 220)), 0, 0.07)
pl(pad(B.at("at sunset") - B.at("this morning"), (130.8, 196, 261.6)), B.at("this morning"), 0.06)
pl(pad(B.END - B.at("at sunset"), (98, 146.8, 196, 293.7), 3), B.at("at sunset"), 0.08)
pl(heart(2.4), B.at("my chest went"), 0.5)
for ph in ("in my town", "it means you've", "never ever", "by lunch", "still warm", "no shadow", "my shadow was"): pl(boom(), B.at(ph), 0.22)
pl(ding(), B.at("my shadow was") + 0.6, 0.2)
for ph in ("one rule", "just her coffee", "this morning", "we got pancakes", "we went fishing"): pl(pop(), B.at(ph), 0.14)
rng = np.random.default_rng(1)
for s0, f in B.STARTS[1:]: pl(rng.standard_normal(int(0.08 * SR)) * np.linspace(1, 0, int(0.08 * SR)), s0, 0.03)
np.clip(buf, -1, 1, out=buf); s = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/sh/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
print("fx ok")
