"""Sound for Episode 1 v2 (no music): real recordings, incl. 7 ElevenLabs effects (fire, siren, cheer, gasp, murmur, burst, net landing)."""
import sys
import numpy as np
sys.path.insert(0, '/home/claude/v3')
import hyb
SR = hyb.SR
END = 71.7
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
def syn(t, fn, g): E.append((t, fn, g))


def tile(name, dur, fade=1.0):
    x = hyb.snd(name); n = int(dur * SR); xf = int(.5 * SR); out = np.zeros(n + len(x), np.float32); i = 0
    while i < n:
        seg = x.copy(); seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
        out[i:i + len(seg)] += seg; i += len(seg) - xf
    out = out[:n]; f = int(fade * SR); out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f); return out


def level(x, pts):                                                        # piecewise gain over time (seconds from start)
    tt = np.arange(len(x)) / SR; return x * np.interp(tt, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)


# cold open: the fire
syn(0.0, lambda: level(tile("nl fire", 1.3, .15), [(0, 1), (.9, 1), (1.3, 0)]), .22)
ev(0.9, "woosh 22", .16)                                                  # whip into the hallway
# 0.95-20.4 (tester section)
ev(0.95, "walking foley", .10, 0, 1.25); ev(0.95, "ambience - air conditioner", .04, 0, 2.4); ev(3.35, "ambience - air conditioner", .035, 0, 3.95)
for t in (2.2, 3.35, 5.45, 9.2, 11.55, 11.95, 16.75, 18.15): ev(t - .05, "woosh 22", .11)
ev(7.2, "woosh 22", .16); ev(14.05, "woosh 22", .16)
for t in (3.55, 5.5, 12.0, 12.9, 13.45): ev(t, "clicky button 3", .07)
ev(5.95, "slap 1", .09); ev(6.1, "el ooh", .05)
for t in (9.32, 10.04, 11.25): ev(t, "punch soft thud 1", .1)
ev(13.1, "ding 1", .1); ev(7.3, "ambience - car sedan idling", .04, 0, 4.65)
ev(11.6, "clothing movement 1", .07); ev(18.5, "clothing movement 1", .08); ev(19.6, "el snicker", .03)
# 20.4 onward
ev(20.3, "woosh 22", .16)
for t in (21.6, 22.85, 25.7, 27.7, 29.5, 31.0, 36.3, 37.4, 39.5, 41.6, 43.4, 45.75, 46.69, 48.85, 51.2, 54.0, 56.15, 57.8, 59.4, 61.35, 63.65, 65.45, 68.25, 69.95):
    ev(t - .05, "woosh 22", .09)
ev(20.4, "ambience - air conditioner", .03, 0, 3.75); ev(21.1, "clothing movement 2", .06); ev(23.62, "clicky button 1", .06)
ev(24.05, "woosh 10", .12)
ev(24.15, "ambience - air conditioner", .03, 0, 8.45)
ev(28.6, "nl gasp", .22); ev(28.7, "chair squeak 10", .04)
ev(30.25, "small object placed on table 1", .08); ev(31.05, "gulp 1", .07)
ev(32.5, "woosh 12", .12); ev(32.6, "ambience - car sedan idling", .03, 0, 1.79); ev(33.0, "clothing movement 1", .06); ev(33.25, "clicky button 1", .05)
ev(34.3, "woosh 22", .16)                                                 # whip into the night
FIRE = [(0, .25), (2.0, .3), (2.2, 1.0), (24.0, 1.0), (26.5, .55), (37.3, .45)]   # times from 34.39
syn(34.39, lambda: level(tile("nl fire", END - 34.39, 1.0), FIRE), .2)
syn(34.6, lambda: level(tile("nl siren", 27.0, 2.0), [(0, .6), (10, 1.0), (27, .5)]), .07)
ev(36.4, "nl burst", .32)
syn(37.4, lambda: tile("nl murmur", 9.4, 1.0), .07)                       # worried crowd under the rescue
ev(41.65, "metal clang 1", .04); ev(41.7, "clothes ruffle 1", .06)
ev(43.83, "clicky button 3", .08); ev(44.42, "woosh 14", .14)
syn(46.69, lambda: tile("nl murmur", 2.2, .4), .1)
syn(51.25, lambda: (lambda one: np.concatenate([one, one]))(hyb.snd("punch soft thud 1")[:int(.9 * SR)] * .9), .12)
ev(52.2, "woosh 22", .16)                                                 # whip into the push
syn(52.26, lambda: tile("nl murmur", 3.9, .5), .09)
ev(52.3, "clothes ruffle 1", .08); ev(52.8, "clothes ruffle 2", .08); ev(53.3, "clothes ruffle 1", .07)
for k, t in enumerate((52.35, 52.8, 53.25, 53.7)): ev(t, f"footstep dirt {k + 1}", .07)
ev(59.45, "clothing movement 2", .07); ev(59.76, "woosh 18", .2); ev(59.8, "woosh 20", .12)
ev(60.76, "nl netland", .35); ev(60.78, "punch soft thud 2", .12)
ev(61.3, "nl cheer", .3)
ev(61.7, "woosh 22", .14)                                                 # whip into the aftermath
syn(61.8, lambda: tile("nl murmur", 9.9, 1.5), .04)
syn(70.55, lambda: (lambda tt: (sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, k in ((1318.5, 3.0), (1760, 3.6), (2637, 4.5))) / 3).astype(np.float32))(np.arange(int(1.4 * SR)) / SR), .03)
hyb.mix_sfx(E, END, "/tmp/nl_fx_full2.wav"); print("fx ok", len(E))
