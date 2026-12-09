import sys, os, numpy as np, wave
os.environ.setdefault("FJOB", "/home/claude/swap")
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import swap as B
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in B.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.07)
pl(ding(660, 0.8, 0.5), B.at("buy"), 0.15); pl(boom(), B.at("winner"), 0.3); pl(ding(880, 0.8, 0.5), B.at("winner") + 0.5, 0.18)
pl(pop(), B.at("cancel"), 0.3); pl(ding(520, 1.2, 0.5), B.at("tomorrow"), 0.15)
for k in range(5): pl(pop(), B.SH["choice"] + k * 0.08, 0.12)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/swap/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
