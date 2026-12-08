import sys, os, numpy as np, wave
os.environ.setdefault("ADIR", "/home/claude/am3")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import am3 as B
from sfx import whoosh, boom, pop, lp, bp, SR
n = int((B.END + 0.5) * SR); t_ = np.arange(n) / SR; rng = np.random.default_rng(3)
buf = 0.05 * np.sin(2 * np.pi * 48 * t_) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * t_))   # low drone
buf += 0.012 * lp(rng.standard_normal(n), 400)   # room tone
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
def thump(f=55, d=0.18):
    k = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * k) * np.exp(-k * 22)
def creak(d=0.9):
    k = np.arange(int(d * SR)) / SR; f = 300 + 120 * np.sin(2 * np.pi * 3 * k); return 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-k * 2) * (1 + 0.5 * rng.standard_normal(len(k)) * 0.2)
def tap(): k = np.arange(int(0.05 * SR)) / SR; return bp(rng.standard_normal(len(k)), 800, 3000) * np.exp(-k * 80)
pl(creak(), B.at("back door open") + 0.4, 0.12)
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.05)
for ph in ("ten minutes", "twenty", "thirty"): pl(pop(), B.at(ph) + 0.08, 0.2)
p0 = B.at("and i heard"); 
for k in range(int((B.at("i smiled") - p0) / 0.13)): pl(tap(), p0 + 0.3 + k * 0.13, 0.15 + 0.25 * k / 25)   # paws getting closer
for k in range(10): pl(thump(), B.at("until it came") + k * 0.42 * (1 - k * 0.04), 0.35)   # heartbeat
for h in B.HITS: pl(boom(), h, 0.55); pl(whoosh(0.6), h - 0.2, 0.2)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/am3/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
