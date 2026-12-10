import sys, os, numpy as np, wave
os.environ.setdefault("DWJOB", "/home/claude/dw")
sys.path.insert(0, "/home/claude/v3d"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import dw as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR)); st = dict(B.STARTS)
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
def howl(d=2.4):
    n = int(d * SR); t = np.arange(n) / SR; f = 420 + 300 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7 + 8 * np.sin(2 * np.pi * 5.5 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR; y = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    env = np.minimum(1, t / 0.35) * np.minimum(1, (d - t) / 0.8); y *= env
    k = np.ones(40) / 40; return np.convolve(y, k, "same") * 0.5
def wind(d):
    n = int(d * SR); y = np.random.default_rng(3).standard_normal(n); k = np.ones(300) / 300; y = np.convolve(y, k, "same")
    t = np.arange(n) / SR; y *= (0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * t)); y *= np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6); return y / (np.abs(y).max() + 1e-9)
for n, s0 in B.STARTS[1:]: pl(whoosh(0.35), s0 - 0.2, 0.06)
for a, b in (("hook", "how"), ("pack", "end")): pl(wind(st[b] - st[a]), st[a], 0.05)
pl(wind(B.END - st["end"]), st["end"], 0.05)
pl(boom(), 0.0, 0.32)                                   # frame-1 hit
pl(howl(), B.at("the last one") + 0.3, 0.16)            # the howl
pl(pop(), B.at("so how do") + 0.2, 0.2)                 # ??? pops
pl(ding(660, 0.9, 0.5), B.at("like a cheat"), 0.16)
pl(ding(880, 1.2, 0.5), B.at("and it worked"), 0.2)
pl(pop(), B.at("and one of") + 0.3, 0.2)                # name tag
pl(boom(), B.at("kept somewhere secret"), 0.18)
pl(boom(), B.at("woolly mammoth"), 0.22)
pl(pop(), st["end"] + 0.1, 0.2); pl(pop(), B.at("how jurassic park"), 0.22)
np.clip(buf, -1, 1, out=buf); s = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/dw/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
print("fx ok")
