import sys, os, numpy as np, wave
os.environ.setdefault("FJOB", "/home/claude/same5")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import same5 as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.07)
pl(boom(), B.at("gone"), 0.3); pl(ding(660, 0.8, 0.5), B.at("replaced"), 0.2)
pl(pop(), B.at("a name"), 0.25); pl(ding(440, 1.6, 0.6), B.at("the exact same"), 0.22)
for k in range(2): pl(pop(), B.SH["choice"] + 0.2 + k * 0.25, 0.2)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/same5/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
