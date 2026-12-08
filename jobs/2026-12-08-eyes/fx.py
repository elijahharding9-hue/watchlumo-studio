import sys, os, numpy as np, wave
os.environ.setdefault("EDIR", "/home/claude/eyes")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import eyes as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in B.SHOTS[1:]:
    if s[1] is not B.s_work: pl(whoosh(0.3), s[0] - 0.12, 0.07)
for h in B.HITS: pl(boom(), h, 0.3)
for ph in ("close your left", "stare at the", "move your phone"): pl(pop(), B.at(ph) + 0.1, 0.2)
k = B.at("watch the dot") + 1.6
for j in range(4): pl(ding(880, 0.25, 0.3), k + j * 1.0, 0.08)   # soft tick during the test
pl(ding(), B.at("did it work") + 0.1, 0.25)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/eyes/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
