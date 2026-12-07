import sys, os, numpy as np, wave
os.environ.setdefault("BHJOB", "/home/claude/bh")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import blackhole as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR)); t_ = np.arange(len(buf)) / SR
buf += 0.05 * np.sin(2 * np.pi * 42 * t_) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t_))   # low black-hole drone
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.09)
pl(whoosh(0.8), 0.0, 0.2)
for ph, v in (("one second", 0.25), ("five seconds", 0.35), ("and explodes", 0.5), ("blow it apart", 0.45)): pl(boom(), B.at(ph) + 0.06, v)
for ph in ("but it weighs", "it may look", "so what would"): pl(pop(), B.at(ph) + 0.3, 0.22)
pl(ding(), B.at("and here's the") + 0.2, 0.22)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/bh/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
