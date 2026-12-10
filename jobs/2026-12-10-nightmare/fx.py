import sys, numpy as np, wave
sys.path.insert(0, "/home/claude/v3d"); sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib")
import nmcomp as B
from sfx import boom, pop, SR
buf = np.zeros(int((B.END + 0.5) * SR))
def pl(x, t, v):
    i = int(max(0, t) * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * v
def buzz(d=0.5):   # phone vibration
    t = np.arange(int(d * SR)) / SR; y = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.5 * (np.sin(2 * np.pi * 9 * t) > -0.2); return np.convolve(y, np.ones(30) / 30, "same")
def drone(d):
    t = np.arange(int(d * SR)) / SR; y = 0.6 * np.sin(2 * np.pi * 55 * t) + 0.3 * np.sin(2 * np.pi * 82.5 * t + np.sin(t * 0.7)) + 0.15 * np.sin(2 * np.pi * 110.7 * t)
    return y * np.minimum(1, t / 2) * np.minimum(1, (d - t) / 1.5)
def sting(d=1.6):
    t = np.arange(int(d * SR)) / SR; y = sum(np.sin(2 * np.pi * f * t) for f in (311, 330, 466, 494)) / 4; return y * np.exp(-t * 2.2)
pl(drone(B.OUTRO), 0, 0.10)
for ph in ("it's two forty", "two fifty one", "two fifty eight"): pl(buzz(), B.at(ph) - 0.15, 0.22); pl(buzz(), B.at(ph) + 0.55, 0.22)
pl(pop(), B.at("delivered"), 0.15)
pl(boom(), B.at("but the porch") + 0.9, 0.25)
pl(boom(), B.at("the camera's been"), 0.28)
pl(pop(), B.at("then your mom") + 1.3, 0.2); pl(sting(), B.at("we don't have") , 0.28)
pl(boom(), B.at("what do you"), 0.35)
for s0, f in B.STARTS[1:]: pl(np.random.default_rng(1).standard_normal(int(0.08 * SR)) * np.linspace(1, 0, int(0.08 * SR)), s0, 0.03)
np.clip(buf, -1, 1, out=buf); s = (np.stack([buf, buf], 1) * 32767).astype(np.int16)
with wave.open("/home/claude/nm/fx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
print("fx ok")
