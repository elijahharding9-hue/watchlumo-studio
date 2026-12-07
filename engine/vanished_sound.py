"""Sound bed for the Vanished Short (no music)."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx, vanished as V
SR = sfx.SR; rng = np.random.default_rng(2); dur = V.END; n = int(dur * SR); buf = np.zeros(n)
def noise(m, lo, hi): return sfx.bp(rng.standard_normal(m), lo, hi)
t = np.arange(n) / SR
buf += noise(n, 120, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t)) * 0.05   # empty-city wind
T = {s["p"]: s["t"] for s in V.SHOTS}
for s in V.SHOTS[1:]: sfx.place(buf, s["t"] - 0.1, sfx.whoosh(0.28) * 0.18, 1.0)
sfx.place(buf, T["and eight billion"] + 0.05, sfx.boom() * 0.55, 1.0)
a = T["traffic lights still"]
for k in range(3): sfx.place(buf, a + 1.4 * k + 1.3, noise(int(0.04 * SR), 1500, 6000) * np.exp(-np.arange(int(0.04 * SR)) / SR * 120) * 0.6, 1.0)
a, b = T["a bus sits"], T["your phone says"]; m = int((b - a) * SR); tt = np.arange(m) / SR
hum = (np.sin(2 * np.pi * 46 * tt) * 0.5 + np.sin(2 * np.pi * 92 * tt) * 0.25 + sfx.lp(rng.standard_normal(m), 250) * 0.5) * 0.12 * np.minimum(1, tt / 0.2) * np.minimum(1, (m / SR - tt) / 0.2)
buf[int(a * SR):int(a * SR) + m] += hum
a, b = T["your phone says"], T["on the third night"]
for k in range(int((b - a) / 0.8)):
    for j, f in enumerate((880, 587)):
        mm = int(0.13 * SR); sfx.place(buf, a + 0.3 + k * 0.8 + j * 0.14, np.sin(2 * np.pi * f * np.arange(mm) / SR) * sfx.env_ar(mm, 0.005, 0.05) * 0.14, 1.0)
a = T["the power dies"]; m = int(1.2 * SR); tt = np.arange(m) / SR
sfx.place(buf, a + 0.05, sfx.boom() * 0.4, 1.0); sfx.place(buf, a, np.sin(2 * np.pi * (120 - 80 * tt) * tt) * np.exp(-tt * 2.5) * 0.25, 1.0)
sfx.place(buf, T["and you see more"] + 0.2, sfx.ding(1320, 1.6, 0.18), 1.0)
a, b = T["you run"], T["and it's a parrot"]
k = a + 0.1
while k < b - 0.15:
    mm = int(0.07 * SR); sfx.place(buf, k, noise(mm, 250, 2500) * np.exp(-np.arange(mm) / SR * 60) * 0.5, 1.0); k += 0.22
for key in ("and it's a parrot", "shouting hello at"): sfx.place(buf, T[key] + 0.35, sfx.squeak() * 0.35, 1.0)
sfx.write(sys.argv[1], buf); print("ok")
