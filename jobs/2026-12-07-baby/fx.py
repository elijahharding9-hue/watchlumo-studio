import sys, os, numpy as np, wave
os.environ.setdefault("BDIR", "/home/claude/baby")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import baby as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.09)
pl(whoosh(0.6), 0.0, 0.2)
for h in B.HITS: pl(boom(), h, 0.4); pl(pop(), h + 0.05, 0.3)
pl(pop(), B.wt("twice"), 0.3); pl(pop(), B.at("joseph figlock is") + 0.3, 0.2)
pl(ding(), B.at("but they both") + 0.3, 0.25); pl(ding(), B.at("and again they") + 0.5, 0.25); pl(pop(), B.at("it even made") + 0.35, 0.25)
pl(whoosh(0.5), B.at("and a baby rolls") + 0.4, 0.2); pl(whoosh(0.5), B.at("it drops"), 0.2); pl(whoosh(0.5), B.at("four floors and"), 0.2)
pl(ding(1568), B.at("so would you") + 0.2, 0.22)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/baby/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
