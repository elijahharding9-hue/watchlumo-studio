"""MIX RULE: under narration, duck this whole bed ~8-10 dB (sidechain) so the voice always wins.
Sound design for the Days Later street scene (style_hh.py). Everything synced to the animation's own timings.
Usage: python3 sound_hh.py OUT.wav DURATION"""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib"))
import sfx
SR = sfx.SR
rng = np.random.default_rng(3)
def step(vol=1.0):   # a soft shoe tap on paving
    n = int(0.09 * SR); t = np.arange(n) / SR
    s = sfx.bp(rng.standard_normal(n), 250, 2200) * np.exp(-t * 60)
    s += np.sin(2 * np.pi * 110 * t) * np.exp(-t * 45) * 0.5
    return s / np.abs(s).max() * 0.35 * vol
def engine_hum(dur, f=48):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * 0.5 + np.sin(2 * np.pi * f * 2.02 * t) * 0.25 + sfx.lp(rng.standard_normal(n), 300) * 0.4
    return s * 0.08
def beep(f=2300, dur=0.08):   # crossing signal
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * sfx.env_ar(n, 0.004, 0.03) * 0.012   # soft sine, barely there
def error_tone():   # phone 'no connection' blip: two falling notes
    out = []
    for f in (880, 587):
        n = int(0.14 * SR); t = np.arange(n) / SR
        out.append(np.sin(2 * np.pi * f * t) * sfx.env_ar(n, 0.005, 0.06) * 0.22)
    return np.concatenate(out)
def paper(dur):
    n = int(dur * SR); s = sfx.bp(rng.standard_normal(n), 1500, 7000)
    am = np.abs(np.sin(np.arange(n) / SR * 2 * math.pi * 4.5)) ** 3
    return s * am * 0.05
def build(dur):
    n = int(dur * SR); buf = np.zeros(n)
    buf += sfx.city(dur)[:n] * 1.4   # ambience bed
    eh = engine_hum(dur); buf += eh[:n]
    # footsteps: front walkers step at phase ph = 7.5 t + seed (a foot lands each half cycle)
    for seed, vol in ((0.0, 0.9), (2.1, 0.6), (4.2, 0.4), (5, 0.5), (6, 0.35), (7, 0.3)):
        t = 0.0
        while t < dur:
            ph = 7.5 * t + seed
            if math.sin(ph) * math.sin(ph + 7.5 / 30) < 0: sfx.place(buf, t, step(vol), 1.0); t += 0.2
            else: t += 1 / 60
    for k in range(int(dur / 1.0)): sfx.place(buf, 0.1 + k * 1.0, beep(1600), 1.0)   # crossing ticking (red for cars)
    for i_, Z in enumerate((6.0, 6.6, 7.1, 7.6)):   # pigeons take off when the walker is ~2 m away
        t0 = (13.0 - (Z + 2.2)) / 1.3 + i_ * 0.12
        if t0 < dur: sfx.place(buf, t0, sfx.flaps(6, 13), 0.35)
    sfx.place(buf, 0.25, error_tone(), 1.0); sfx.place(buf, 2.6, error_tone(), 0.8)
    pp = paper(dur); buf += pp[:n]
    fade = int(0.25 * SR); buf[:fade] *= np.linspace(0, 1, fade); buf[-fade:] *= np.linspace(1, 0, fade)
    return buf / max(1e-6, np.abs(buf).max()) * 0.8
if __name__ == "__main__":
    out, dur = sys.argv[1], float(sys.argv[2]); sfx.write(out, build(dur)); print("ok", out)
