import sys, os, numpy as np, wave
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import juliane as J
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((J.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in J.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.09)
pl(boom(), J.at("then lightning") + 0.4, 0.45); pl(boom(), J.at("it breaks") + 0.05, 0.4); pl(boom(), J.at("she wakes") + 0.7, 0.2)
pl(ding(), J.at("and she lived") + 0.1, 0.25); pl(ding(), J.at("she finds a") + 0.1, 0.2); pl(ding(1568), J.at("she was the") + 0.2, 0.25)
for w in ("broken collarbone", "one shoe", "her glasses", "find water", "her name is"): pl(pop(), J.at(w) + 0.1, 0.25)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/jul/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
