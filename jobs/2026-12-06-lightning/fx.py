import sys, os, numpy as np, wave
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import roy as R
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((R.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in R.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.09)
pl(boom(), 0.0, 0.45)
for ph, d in (("strike one", 0.05), ("strike two", 0.05), ("strike three", 0.05), ("strike four", 0.05), ("strike six", 0.05), ("strike seven", 0.05), ("the bolt burns", 0.05), ("and his hair", 0.05), ("and it gets", 0.1), ("it still catches", 0.05), ("his hair is", 0.05), ("even his wife", 0.6), ("it comes through", 0.5), ("he's standing", 0.45)): pl(boom(), R.at(ph) + d, 0.3)
for w in ("his eyebrows", "so roy hits", "his name is"): pl(pop(), R.at(w) + 0.4, 0.25)
pl(ding(), R.at("and survived") + 0.1, 0.25); pl(ding(1568), R.at("would you stand") + 0.2, 0.25)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/roy/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
