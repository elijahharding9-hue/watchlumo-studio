"""Days Later Ep1 sound bed: per-shot ambience picked from what each shot draws (no music). Then ep1 mix ducks it under the voice.
python3 ep1_sound.py OUT.wav"""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib"))
import sfx, ep1
SR = sfx.SR; rng = np.random.default_rng(5)
def names(f):
    if not hasattr(f, "__code__"): return set()
    out = set(f.__code__.co_names) | {str(c) for c in f.__code__.co_consts}
    for c in f.__code__.co_consts:
        if hasattr(c, "co_names"): out |= set(c.co_names) | {str(k) for k in c.co_consts}
    return out
def noise(n, lo, hi): return sfx.bp(rng.standard_normal(n), lo, hi)
def wind(n, v=0.05):
    t = np.arange(n) / SR; am = 0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + rng.uniform(0, 6)) * np.sin(2 * np.pi * 0.31 * t)
    return noise(n, 120, 900) * am * v
def room(n): return noise(n, 60, 400) * 0.02
def rain(n): return noise(n, 800, 9000) * 0.09 + noise(n, 100, 600) * 0.05
def fire(n):
    b = noise(n, 200, 1500) * 0.03
    for k in range(int(n / SR * 9)):
        i = rng.integers(0, max(1, n - 800)); m = int(rng.integers(80, 600)); b[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / 90) * rng.uniform(0.05, 0.2)
    return b
def static(n, taps=False, t0=0.0):
    s = noise(n, 400, 6000) * 0.05
    if taps:
        for k, tt in enumerate((0.0, 0.4, 0.6, 1.0, 2.6, 3.0, 3.2, 3.6)):
            i = int((tt + 0.3) * SR); m = int(0.12 * SR)
            if i + m < n: s[i:i + m] += np.sin(2 * np.pi * 700 * np.arange(m) / SR) * 0.18
    return s
def sea(n):
    t = np.arange(n) / SR; return noise(n, 80, 1200) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.12 * t)) * 0.07
def thunder():
    m = int(2.5 * SR); return sfx.lp(rng.standard_normal(m), 160) * np.exp(-np.arange(m) / SR * 1.6) * 0.9
def build():
    dur = ep1.END; n = int(dur * SR); buf = np.zeros(n)
    sh = ep1.SHOTS
    for i, s in enumerate(sh):
        a, b = s["t"], (sh[i + 1]["t"] if i + 1 < len(sh) else dur); i0, i1 = int(a * SR), int(b * SR); m = i1 - i0
        nm = names(s["base"]) | names(s["anim"])
        if "highway_storm" in nm: x = rain(m) + wind(m, 0.08)
        elif "fire_glow" in nm: x = fire(m) + room(m)
        elif "ins_dial" in nm: x = static(m, taps="True" in nm)
        elif "ins_ship" in nm: x = sea(m)
        elif "street_base" in nm or "rooftop" in nm: x = wind(m, 0.06 if "snow" in nm else 0.035)
        elif "ins_title" in nm: x = wind(m, 0.02)
        else: x = room(m)
        if "radio_big" in nm and "fire_glow" not in nm: x = x + static(m) * 0.5
        if "snowfall" in nm: x = x + wind(m, 0.04)
        fade = min(int(0.08 * SR), m // 2); x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
        buf[i0:i0 + m] += x[:len(buf) - i0]
        if i > 0: sfx.place(buf, a - 0.12, sfx.whoosh(0.3) * 0.12, 1.0)
        if s["chapter"]: sfx.place(buf, a + 0.05, sfx.ding(880, 1.0, 0.15), 1.0)
        if "ins_phone" in nm or "ins_calls" in nm:
            for k in range(int((b - a) / 0.9)): sfx.place(buf, a + 0.3 + k * 0.9, np.concatenate([np.sin(2 * np.pi * f * np.arange(int(0.14 * SR)) / SR) * sfx.env_ar(int(0.14 * SR), 0.005, 0.06) * 0.12 for f in (880, 587)]), 1.0)
        if "clock_close" in nm:
            for k in range(int(b - a) + 1): sfx.place(buf, a + k + 0.02, noise(int(0.03 * SR), 2000, 8000) * np.exp(-np.arange(int(0.03 * SR)) / SR * 200) * 0.5, 1.0)
        if "notebook" in nm and "pov" not in nm: x2 = noise(int((b - a) * SR), 1500, 7000) * (np.abs(np.sin(np.arange(int((b - a) * SR)) / SR * 2 * math.pi * 3)) ** 2) * 0.05; buf[i0:i0 + len(x2)] += x2[:len(buf) - i0]
        if "overhead_phones" in nm:
            for k in range(int((b - a) / 0.6)): sfx.place(buf, a + 0.2 + k * 0.6, np.sin(2 * np.pi * 180 * np.arange(int(0.18 * SR)) / SR) * (np.sin(2 * np.pi * 30 * np.arange(int(0.18 * SR)) / SR) > 0) * 0.06, 1.0)
        if "black_end" in nm: sfx.place(buf, a + 0.45, sfx.boom() * 0.25, 1.0)
        if "lightning" in s["p"]: sfx.place(buf, a + 0.05, thunder(), 1.0)
        if "parrot" in nm and ("talk" in nm or "True" in nm): sfx.place(buf, a + 0.4, sfx.squeak() * 0.25, 1.0)
        if "walkers_right" in nm or "side_walker" in nm:
            t = a + 0.1
            while t < b - 0.1: sfx.place(buf, t, noise(int(0.08 * SR), 250, 2200) * np.exp(-np.arange(int(0.08 * SR)) / SR * 60) * 0.25, 1.0); t += 0.28
    return buf
if __name__ == "__main__":
    sfx.write(sys.argv[1], build()); print("ok", sys.argv[1])
