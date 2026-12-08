import sys, os, numpy as np, wave
os.environ.setdefault("LJOB", "/home/claude/lie")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import lie as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
def buzz(d=0.5):   # electric red-glow hum with flicker
    k = np.arange(int(d * SR)) / SR; s = np.sign(np.sin(2 * np.pi * 110 * k)) * 0.5 + np.sin(2 * np.pi * 220 * k) * 0.5
    return s * np.exp(-k * 3) * (0.6 + 0.4 * (np.sin(2 * np.pi * 20 * k) > 0))
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.07)
for k, r in enumerate(B.REDS): pl(buzz(0.7 if k < 4 else 1.2), r, 0.16 if k < 4 else 0.22)
pl(boom(), B.at("bright red"), 0.3)
pl(ding(), B.at("so would you") + 0.1, 0.2)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/lie/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
