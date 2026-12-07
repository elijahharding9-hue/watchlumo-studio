"""Sound bed for The Score Pt1: night city hum, tense pulse, card hits. No music."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx, score1 as Sc
SR = sfx.SR; rng = np.random.default_rng(6); dur = Sc.END; n = int(dur * SR); buf = np.zeros(n); t = np.arange(n) / SR
def noise(m, lo, hi): return sfx.bp(rng.standard_normal(m), lo, hi)
def tone(f, d, v): m = int(d * SR); return np.sin(2 * np.pi * f * np.arange(m) / SR) * sfx.env_ar(m, 0.005, 0.05) * v
buf += noise(n, 80, 700) * 0.03 + np.sin(2 * np.pi * 55 * t) * 0.02   # low night-city hum
for k in np.arange(0.0, dur, 0.85): sfx.place(buf, k, np.sin(2 * np.pi * 48 * np.arange(int(0.25 * SR)) / SR) * np.exp(-np.arange(int(0.25 * SR)) / SR * 14) * 0.18, 1.0)   # heartbeat-ish pulse
T = {s["p"]: s["t"] for s in Sc.SHOTS}
for s in Sc.SHOTS[1:]: sfx.place(buf, s["t"] - 0.1, sfx.whoosh(0.28) * 0.15, 1.0)
for k in ("your mom's about", "or she loses the", "you've got forty three", "or option b"): sfx.place(buf, T[k] + 0.05, sfx.boom() * 0.4, 1.0)
for k in ("it's monday and", "for bad behaviour", "and all twelve", "from the bank", "ten thousand dollars", "option a", "the risk is low", "the risk is high"): sfx.place(buf, T[k] + 0.1, sfx.pop() * 0.35, 1.0)
a = T["for bad behaviour"]
for j in range(5): sfx.place(buf, a + 0.25 + j * 0.25, tone(220, 0.12, 0.12), 1.0)
a = T["and all twelve"]
for j in range(12): sfx.place(buf, a + 0.2 + j * 0.2, tone(880, 0.06, 0.06), 1.0)
sfx.place(buf, T["see what you could"] + 1.2, tone(330, 0.3, 0.15), 1.0)
a = T["but it pays two"]
for j in range(20): sfx.place(buf, a + j * 0.07, noise(int(0.03 * SR), 2000, 7000) * 0.2, 1.0)
for k in ("so what are you", "so what would you"): sfx.place(buf, T[k] + 0.1, sfx.ding(660, 1.2, 0.15), 1.0)
a = T["comment a or b"]
for j in range(6): sfx.place(buf, a + 0.25 * j, sfx.pop() * 0.25, 1.0)
sfx.write(sys.argv[1], buf); print("ok")
