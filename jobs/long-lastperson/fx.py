import sys, os, numpy as np, wave
sys.path.insert(0, "/home/claude/watchlumo-studio/engine"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import lastlong as L
from sfx import whoosh, boom, ding, pop, SR
buf = np.zeros(int((L.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
for s in L.SHOTS[1:]: pl(whoosh(0.3), s[0] - 0.12, 0.06)
for ph in ("one fails the", "now the pumps", "then one night through", "a splash", "their capsule can"): pl(boom(), L.at(ph) + 0.2, 0.3)
for ph in ("except you", "more stars than", "you know what", "hello who is", "four parachutes opening", "you're not the"): pl(ding(), L.at(ph) + 0.2, 0.22)
for ph in ("no cars", "no voices", "no one every", "you knock on"): pl(pop(), L.at(ph) + 0.1, 0.2)
np.clip(buf, -1, 1, out=buf); st = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/lplong/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("fx ok")
