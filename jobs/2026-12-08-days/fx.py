import sys, os, numpy as np, wave
os.environ.setdefault("LJOB", "/home/claude/lie"); os.environ.setdefault("DJOB", "/home/claude/days")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import days as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
def tick(): k = np.arange(int(0.03 * SR)) / SR; return np.sin(2 * np.pi * 2200 * k) * np.exp(-k * 120)
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.07)
for k in range(4): pl(pop(), B.SH["floats"] + k * 0.3, 0.2)
for ph in ("at breakfast", "at school", "your teacher", "your dog"): pl(pop(), B.at(ph) + 0.35, 0.2)
t0, t1 = B.SH["one"], B.at("one")
tt = t0
while tt < t1: pl(tick(), tt, 0.25); tt += max(0.05, 0.25 * (1 - (tt - t0) / max(0.1, t1 - t0)))
pl(boom(), t1, 0.45); pl(ding(220, 2.0, 0.6), B.at("one day left"), 0.25)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/days/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
