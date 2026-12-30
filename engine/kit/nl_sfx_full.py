"""Sound for the full 'nobody can lie' episode (no music). Real recordings where we have them; fire crackle, siren,
chime and heartbeat are synthesised (none in the library)."""
import sys
import numpy as np
sys.path.insert(0, '/home/claude/v3')
import hyb
SR = hyb.SR
END = 71.7
R = np.random.default_rng(7)
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
def syn(t, fn, g): E.append((t, fn, g))


def env(n, a=.02, r=.3):
    e = np.ones(n, np.float32); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lowpass(x, k):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y


def crackle(dur, level_fn):
    n = int(dur * SR); out = np.zeros(n, np.float32)
    rum = np.convolve(R.standard_normal(n).astype(np.float32), np.ones(400) / 400, "same") * 3.0     # low roar
    out += rum * .5
    t = 0.0
    while t < dur:                                                                                    # pops and snaps
        t += R.exponential(.035); i = int(t * SR)
        if i >= n - 2000: break
        L = int(R.uniform(80, 900)); burst = R.standard_normal(L).astype(np.float32) * np.exp(-np.linspace(0, 6, L)) * R.uniform(.2, 1.0)
        out[i:i + L] += burst
    lv = np.array([level_fn(i / SR) for i in range(0, n, 480)], np.float32); lv = np.repeat(lv, 480)[:n]
    return out * lv * env(n, .4, .6)


def siren(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = np.where((tt % 1.3) < .65, 960.0, 770.0); ph = 2 * np.pi * np.cumsum(f) / SR
    s = (np.sin(ph) + .3 * np.sin(2 * ph)).astype(np.float32)
    s = np.convolve(s, np.ones(24) / 24, "same")
    dist = np.interp(tt, [0, dur * .6, dur], [.5, 1.0, .35]).astype(np.float32)
    return s * dist * env(n, 1.5, 2.0)


def chime(rev=False):
    n = int(1.6 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, k in ((1318.5, 3.0), (1760, 3.6), (2637, 4.5), (3520, 6.0)))
    s = (s / 3).astype(np.float32) * env(n, .005, .4)
    return s[::-1].copy() if rev else s


def heartbeat(beats=2):
    one = int(.9 * SR); out = np.zeros(one * beats, np.float32); tt = np.arange(int(.12 * SR)) / SR
    th = (np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 30)).astype(np.float32)
    for b in range(beats):
        for off in (0, .22):
            i = b * one + int(off * SR); out[i:i + len(th)] += th * (1 if off == 0 else .7)
    return out


# ---- 0-20.4: the tester section (same cues as nl_sfx2)
ev(0.0, "walking foley", .10, 0, 2.2); ev(0.0, "ambience - air conditioner", .04, 0, 3.3); ev(3.35, "ambience - air conditioner", .035, 0, 3.95)
for t in (2.2, 3.35, 5.45, 9.2, 11.55, 11.95, 14.15, 16.75, 18.15): ev(t - .05, "woosh 22", .11)
ev(7.2, "woosh 22", .16)
for t in (3.55, 5.5, 12.0, 12.9, 13.45, 14.5): ev(t, "clicky button 3", .07)
ev(5.95, "slap 1", .09); ev(6.1, "el ooh", .05)
for t in (9.32, 10.04, 11.25): ev(t, "punch soft thud 1", .1)
ev(13.1, "ding 1", .1); ev(7.3, "ambience - car sedan idling", .04, 0, 4.65)
ev(11.6, "clothing movement 1", .07); ev(18.5, "clothing movement 1", .08); ev(19.6, "el snicker", .03)

# ---- 20.4 onward
for t in (20.4, 21.6, 22.85, 25.7, 27.7, 29.5, 31.0, 34.39, 37.4, 39.5, 41.6, 43.4, 45.75, 46.69, 48.85, 51.2, 52.26, 54.0, 56.15, 57.8,
          59.4, 60.4, 61.8, 63.65, 65.45, 68.25, 69.95):
    ev(t - .05, "woosh 22", .09)
ev(20.4, "ambience - air conditioner", .03, 0, 3.75); ev(21.15, "clothing movement 2", .06); ev(23.62, "clicky button 1", .06)
ev(24.05, "woosh 10", .12); syn(24.1, chime, .05)                                                           # into the flashback
ev(24.15, "ambience - air conditioner", .03, 0, 8.45)
ev(25.97, "clicky button 3", .07); ev(28.62, "el ooh", .1); ev(28.7, "chair squeak 10", .05)
ev(30.25, "small object placed on table 1", .08); ev(31.05, "gulp 1", .07)
ev(32.5, "woosh 12", .12); syn(32.5, lambda: chime(True), .04)                                             # back to now
ev(32.6, "ambience - car sedan idling", .03, 0, 1.79); ev(33.05, "clothing movement 1", .06); ev(33.25, "clicky button 1", .05)
FIRE_LV = lambda tt: (.25 if tt < 2.1 else (1.0 if tt < 27.0 else .55))                                   # quiet, burst, quieter after the catch
syn(34.39, lambda: crackle(END - 34.39, FIRE_LV), .05)
syn(34.9, lambda: siren(27.0), .018)
ev(34.39, "venus wind", .05, 0, 37.3)
ev(36.45, "boom distant", .3); ev(36.4, "woosh 20", .16)
ev(41.65, "metal clang 1", .04); ev(41.7, "clothes ruffle 1", .06)
ev(43.83, "clicky button 3", .08); ev(44.42, "woosh 14", .14); ev(45.86, "clicky button 3", .07)
for t in (48.89, 49.37, 50.33): ev(t, "clicky button 3", .07)
syn(51.25, lambda: heartbeat(2), .3)
ev(52.3, "clothes ruffle 1", .08); ev(52.8, "clothes ruffle 2", .08); ev(53.3, "clothes ruffle 1", .07)
for k, t in enumerate((52.35, 52.8, 53.25, 53.7)): ev(t, f"footstep dirt {k + 1}", .07)
ev(56.22, "clicky button 3", .08); ev(57.85, "clicky button 3", .07)
ev(59.45, "clothing movement 2", .07); ev(59.7, "woosh 18", .16)
ev(60.78, "punch soft thud 2", .16); ev(60.8, "rubber wobble 1", .1); ev(60.82, "balloon bounce 1", .05); ev(61.15, "el ooh", .08)
ev(63.71, "clicky button 3", .06)
syn(70.55, chime, .035)
hyb.mix_sfx(E, END, "/tmp/nl_fx_full.wav"); print("fx ok", len(E))
