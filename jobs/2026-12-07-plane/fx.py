import sys, os, numpy as np, wave
os.environ.setdefault("PDIR", "/home/claude/plane")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import plane as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.08)
for h in B.HITS: pl(boom(), h, 0.35); pl(pop(), h + 0.04, 0.3)
for ph in ("his name was", "the wings", "the seats", "even the propeller", "then guinness"): pl(pop(), B.at(ph) + 0.15, 0.22)
pl(ding(), B.at("the whole plane") + 0.9, 0.25); pl(ding(1568), B.at("what's the weirdest") + 0.2, 0.22)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/plane/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
