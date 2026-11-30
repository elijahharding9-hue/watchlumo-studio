"""Synthesised SFX + light music bed for the pigeon short."""
import numpy as np, wave
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(7)

def env_ar(n, a, r):
    e = np.ones(n)
    na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    nr = max(1, int(r * SR)); e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e

def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype="band", fs=SR, output="sos"), x)

def lp(x, f):
    return sosfilt(butter(2, f, btype="low", fs=SR, output="sos"), x)

def hp(x, f):
    return sosfilt(butter(2, f, btype="high", fs=SR, output="sos"), x)

def whoosh(dur=0.32, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); out = np.zeros(n)
    blk = 512
    for i in range(0, n, blk):
        p = i / n
        f = 500 + (2600 if up else -0) * (p if up else 1 - p)
        out[i:i + blk] = bp(x[max(0, i - 2048):i + blk], f * 0.6, min(f * 1.6, 18000))[-len(out[i:i + blk]):]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * e * 0.9

def pop():
    n = int(0.07 * SR); t = np.arange(n) / SR
    f = 500 + 1300 * (t / 0.07) ** 0.5
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 55)
    s[:60] += rng.standard_normal(60) * np.linspace(0.5, 0, 60)
    return s * 0.8

def coo():
    # two-part "oo-ROOO" throaty coo
    dur = 0.95; n = int(dur * SR); t = np.arange(n) / SR
    f0 = np.interp(t, [0, 0.18, 0.25, 0.45, 0.95], [300, 330, 360, 420, 320])
    f0 = f0 * (1 + 0.025 * np.sin(2 * np.pi * 7 * t))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    s = sum(np.sin(k * ph) / k ** 1.6 for k in range(1, 7))
    amp = np.interp(t, [0, 0.04, 0.16, 0.22, 0.3, 0.6, 0.95], [0, 0.7, 0.6, 0.15, 1.0, 0.8, 0])
    s = lp(s * amp, 1400)
    s += lp(rng.standard_normal(n), 900) * amp * 0.05
    return s / np.abs(s).max() * 0.7

def flaps(nf=7, rate=11):
    n = int((nf / rate + 0.2) * SR); out = np.zeros(n)
    for i in range(nf):
        k = int(0.07 * SR); t = np.arange(k) / SR
        b = bp(rng.standard_normal(k), 150, 1800) * (1 - np.exp(-t * 300)) * np.exp(-t * 45)
        st = int(i / rate * SR); out[st:st + k] += b * (1 - i / (nf + 3))
    return out / np.abs(out).max() * 0.8

def boom():
    dur = 1.3; n = int(dur * SR); t = np.arange(n) / SR
    f = 45 + 55 * np.exp(-t * 9)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6)
    s = np.tanh(s * 2.2) / np.tanh(2.2)
    s[:200] += rng.standard_normal(200) * np.linspace(0.6, 0, 200)
    return lp(s, 900) * 0.95

def ding(f=1320, dur=1.2, vol=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    parts = [(1, 1, 3.2), (2.0, 0.35, 4.5), (2.76, 0.25, 6), (5.4, 0.12, 9)]
    s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in parts)
    s *= 1 - np.exp(-t * 900)
    return s / np.abs(s).max() * vol

def bloop_q():
    dur = 0.32; n = int(dur * SR); t = np.arange(n) / SR
    f = 320 + 520 * (t / dur) ** 1.5
    f *= 1 + 0.04 * np.sin(2 * np.pi * 18 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return s * env_ar(n, 0.01, 0.12) * 0.45

def wah():
    out = []
    for f0, d in ((233, 0.22), (185, 0.45)):
        n = int(d * SR); t = np.arange(n) / SR
        f = f0 * (1 + 0.03 * np.sin(2 * np.pi * 6 * t)) * (1 - 0.06 * t / d)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = sum(np.sin(k * ph) / k for k in range(1, 9))
        out.append(lp(s, 1200) * env_ar(n, 0.02, 0.1))
    s = np.concatenate(out)
    return s / np.abs(s).max() * 0.4

def zip_up(dur=0.55):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 250 * (8 ** (t / dur))
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR)
    return lp(s, 5000) * env_ar(n, 0.02, 0.08) * 0.22

def sparkle():
    out = np.zeros(int(0.9 * SR))
    for i, f in enumerate((1568, 2093, 2637, 3136, 4186)):
        d = ding(f, 0.6, 0.25); st = int(i * 0.06 * SR); out[st:st + len(d)] += d
    return out

def squeak():
    out = np.zeros(int(0.4 * SR))
    for st0 in (0, 0.17):
        n = int(0.12 * SR); t = np.arange(n) / SR
        f = 1100 + 700 * np.sin(np.pi * t / 0.12)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ar(n, 0.01, 0.04)
        st = int(st0 * SR); out[st:st + n] += s
    return out * 0.3

def city(dur):
    n = int(dur * SR)
    b = np.cumsum(rng.standard_normal(n)); b -= np.convolve(b, np.ones(4000) / 4000, "same")
    b = lp(b, 500); b /= np.abs(b).max()
    hum = hp(lp(rng.standard_normal(n), 2500), 300) * 0.15
    t = np.arange(n) / SR
    swell = 0.6 + 0.4 * np.sin(2 * np.pi * t / 4.3) ** 2
    return (b * 0.8 + hum) * swell * 0.12

def pluck(f, dur=0.5, bright=0.5):
    n = int(dur * SR); N = int(SR / f)
    buf = rng.uniform(-1, 1, N); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % N]
        buf[i % N] = (buf[i % N] + buf[(i + 1) % N]) * 0.5 * (0.994 if bright else 0.99)
    return out * env_ar(n, 0.002, 0.08)

def music(dur, bpm=104):
    beat = 60 / bpm; n = int(dur * SR); out = np.zeros(n)
    # curious, light pattern in D minor pentatonic-ish
    notes = {"D4": 293.66, "F4": 349.23, "G4": 392.0, "A4": 440.0, "C5": 523.25, "D5": 587.33, "A3": 220.0, "D3": 146.83, "F3": 174.61, "C3": 130.81}
    pat = ["D5", None, "A4", "C5", None, "A4", "G4", None, "F4", None, "G4", "A4", None, None, "D4", None]
    bass = ["D3", "D3", "F3", "C3"]
    cache = {}
    step = beat / 2; i = 0; t = 0.0
    while t < dur:
        nm = pat[i % len(pat)]
        if nm:
            if nm not in cache: cache[nm] = pluck(notes[nm], 0.45)
            s = cache[nm]; st = int(t * SR); e = min(n, st + len(s)); out[st:e] += s[:e - st] * 0.35
        if i % 8 == 0:
            bn = bass[(i // 8) % len(bass)]
            k = int(beat * 3.5 * SR); tt = np.arange(k) / SR
            s = np.sin(2 * np.pi * notes[bn] * tt) * np.exp(-tt * 1.6) * 0.5
            st = int(t * SR); e = min(n, st + k); out[st:e] += s[:e - st]
        if i % 4 == 2:  # soft shaker tick
            k = int(0.04 * SR); s = hp(rng.standard_normal(k), 6000) * np.exp(-np.arange(k) / SR * 120) * 0.08
            st = int(t * SR); e = min(n, st + k); out[st:e] += s[:e - st]
        i += 1; t += step
    fade = int(1.2 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out / np.abs(out).max() * 0.5

def place(buf, t, s, vol=1.0):
    st = int(t * SR)
    if st < 0: s = s[-st:]; st = 0
    e = min(len(buf), st + len(s)); buf[st:e] += s[:e - st] * vol

def write(path, x):
    x = np.clip(x, -1, 1)
    st = (np.stack([x, x], 1) * 32000).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
