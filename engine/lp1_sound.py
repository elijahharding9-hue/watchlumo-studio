"""Sound bed for Last Person Pt1 (no music)."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx, lp1 as L
SR = sfx.SR; rng = np.random.default_rng(4); dur = L.END; n = int(dur * SR); buf = np.zeros(n); t = np.arange(n) / SR
def noise(m, lo, hi): return sfx.bp(rng.standard_normal(m), lo, hi)
def tone(f, d, v, a=0.005, r=0.05): m = int(d * SR); return np.sin(2 * np.pi * f * np.arange(m) / SR) * sfx.env_ar(m, a, r) * v
buf += noise(n, 120, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)) * 0.045
T = {s["p"]: s["t"] for s in L.SHOTS}
def span(a, b, x):
    i0 = int(a * SR); m = min(len(x), int((b - a) * SR), n - i0); buf[i0:i0 + m] += x[:m]
def nxt(p): i = [s["p"] for s in L.SHOTS].index(p); return L.SHOTS[i + 1]["t"] if i + 1 < len(L.SHOTS) else dur
for s in L.SHOTS[1:]: sfx.place(buf, s["t"] - 0.1, sfx.whoosh(0.28) * 0.15, 1.0)
sfx.place(buf, 0.05, sfx.boom() * 0.5, 1.0)
sfx.place(buf, T["and they're just gone"] + 0.1, sfx.boom() * 0.45, 1.0)
for k in ("cars in the road", "a bus with its"):
    a, b = T[k], nxt(k); m = int((b - a) * SR); tt = np.arange(m) / SR
    span(a, b, (np.sin(2 * np.pi * 46 * tt) * 0.5 + sfx.lp(rng.standard_normal(m), 250) * 0.5) * 0.12)
for k in ("phones on the pavement", "still ringing"):
    a, b = T[k], nxt(k); x = a + 0.1
    while x < b - 0.3:
        for j in range(6): sfx.place(buf, x + j * 0.06, tone(1300 if j % 2 else 1600, 0.05, 0.08), 1.0)
        x += 1.2
a, b = T["forty times"], nxt("but no response")
for k in range(int((b - a) / 0.8)):
    for j, f in enumerate((880, 587)): sfx.place(buf, a + 0.3 + k * 0.8 + j * 0.14, tone(f, 0.13, 0.12), 1.0)
for k in ("so you run all", "so you panic and", "the streets are empty", "so you go to the supermarket"):
    a, b = T[k], nxt(k); x = a + 0.1; gap = 0.2 if "run" in k or "panic" in k else 0.42
    while x < b - 0.1:
        m = int(0.07 * SR); sfx.place(buf, x, noise(m, 250, 2500) * np.exp(-np.arange(m) / SR * 60) * 0.45, 1.0); x += gap
a = T["the front door's unlocked"]; m = int(1.4 * SR); tt = np.arange(m) / SR
sfx.place(buf, a + 0.1, np.sin(2 * np.pi * (300 + 120 * np.sin(tt * 3)) * tt) * np.exp(-tt * 1.5) * 0.06, 1.0)   # door creak
sfx.place(buf, T["her keys are on"] + 0.2, noise(int(0.3 * SR), 3000, 9000) * np.exp(-np.arange(int(0.3 * SR)) / SR * 12) * 0.2, 1.0)
a, b = T["the tv's still on"], nxt("the tv's still on"); span(a, b, noise(int((b - a) * SR), 300, 3000) * 0.05)
sfx.place(buf, T["but she's not there"] + 0.1, sfx.ding(440, 1.6, 0.12), 1.0)
for k in ("to the police station",): sfx.place(buf, T[k] + 0.2, sfx.boom() * 0.25, 1.0)
a, b = T["radios crackling"], nxt("radios crackling"); span(a, b, noise(int((b - a) * SR), 600, 5000) * 0.12)
a = T["every cell door"]; m = int(0.9 * SR); tt = np.arange(m) / SR; sfx.place(buf, a + 0.2, np.sin(2 * np.pi * (180 - 40 * tt) * tt) * np.exp(-tt * 3) * 0.12, 1.0)
sfx.place(buf, T["so you stay in"] + 0.2, sfx.sparkle() * 0.3, 1.0)
sfx.place(buf, T["so who cares"] + 0.7, tone(1760, 0.12, 0.15), 1.0)
sfx.place(buf, T["this bed costs"] + 0.3, sfx.boom() * 0.2, 1.0)
a, b = T["nobody to pay"], nxt("nobody to pay"); x = a + 0.3
while x < b: sfx.place(buf, x, tone(2400, 0.08, 0.08), 1.0); x += 0.7
sfx.place(buf, T["ice cream for breakfast"] + 0.2, sfx.pop() * 0.4, 1.0)
a = T["every light in the"]
for k in range(5): sfx.place(buf, a + 1.2 + k * 0.35, sfx.boom() * (0.12 + 0.05 * k), 1.0)
end = L.WORDS[-1][2] + 0.6; sfx.place(buf, end + 0.4, sfx.boom() * 0.5, 1.0)
sfx.write(sys.argv[1], buf); print("ok")
