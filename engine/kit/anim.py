"""Movement layer for kit characters: breathing, blinks, smooth pose changes with
anticipation + overshoot, jumps with squash & stretch, reaction pops, shakes.
Use: actor(ctx, kind, st, x, fy, sc, track, t)  where track = list of keys
   (t, dict(exp=..., pose=dict(L=(a1,a2,front), R=...), jump=height, hop=amp, shake=amp, lean=deg, wave=amp))"""
import math
from bro import person, back, ease

REST = dict(L=(6, 4, False), R=(6, 4, False))

def _arm(a, b, k):
    if a is None: a = (6, 4, False)
    if b is None: b = (6, 4, False)
    out = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, b[2] if k > 0.5 else a[2])
    if len(b) > 3 and k > 0.5: out = out + (b[3],)
    elif len(a) > 3 and k <= 0.5: out = out + (a[3],)
    return out

def _key_at(track, t):
    prev = track[0]
    for kk in track:
        if kk[0] <= t: prev = kk
    i = track.index(prev)
    before = track[i - 1] if i > 0 else prev
    return before, prev

def actor(c, kind, st, x, fy, sc, track, t, seed=0):
    before, cur = _key_at(track, t)
    kt = t - cur[0]
    P0 = dict(REST, **(before[1].get("pose") or {})); P1 = dict(REST, **(cur[1].get("pose") or {}))
    TR = 0.28                                           # pose change time
    k = back(min(1, kt / TR), 1.4) if kt < TR else 1.0   # overshoot then settle
    pose = {side: _arm(P0.get(side), P1.get(side), k) for side in ("L", "R")}
    for key in ("legs", "walkph"):
        if key in P1: pose[key] = P1[key]
    d = cur[1]
    exp = d.get("exp", "idle")
    # breathing + idle sway (always on, so nobody is ever frozen)
    breath = math.sin((t + seed) * 2.4)
    sy = 1 + 0.012 * breath; sx = 1 - 0.006 * breath
    dx = 4 * math.sin((t + seed) * 0.9); dy = 0.0; rot = 0.0
    # reaction pop when a new key lands (anticipation squash, then stretch)
    if kt < 0.12:   sx *= 1 + 0.05 * (kt / 0.12); sy *= 1 - 0.05 * (kt / 0.12)
    elif kt < 0.3:  q = (kt - 0.12) / 0.18; sx *= 1.05 - 0.09 * q; sy *= 0.95 + 0.1 * q
    elif kt < 0.45: q = (kt - 0.3) / 0.15; sx *= 0.96 + 0.04 * q; sy *= 1.05 - 0.05 * q
    if d.get("jump"):
        jt = (kt - 0.1) / 0.6
        if 0 < jt < 1:
            dy -= d["jump"] * 4 * jt * (1 - jt); sy *= 1.06; sx *= 0.95
        elif 1 <= jt < 1.25:
            q = (jt - 1) / 0.25; sy *= 0.9 + 0.1 * q; sx *= 1.08 - 0.08 * q
    if d.get("hop"):
        ph = (kt * 3.2) % 1; dy -= d["hop"] * 4 * ph * (1 - ph)
        if ph < 0.12 or ph > 0.9: sy *= 0.95; sx *= 1.04
    if d.get("shake"): dx += d["shake"] * math.sin(t * 55); rot += 0.6 * math.sin(t * 40)
    if d.get("lean"): rot += d["lean"] * ease(min(1, kt / 0.3))
    if d.get("wave"):
        for side in ("L", "R"):
            a = pose[side]; pose[side] = (a[0] + d["wave"] * math.sin(t * 9 + (0 if side == "L" else 1.6)), a[1]) + tuple(a[2:])
    # blinks every ~2.7s (not while shocked/scared, those eyes are wide on purpose)
    if exp in ("idle", "happy", "unsure", "smug") and ((t + seed * 1.3) % 2.7) < 0.11 and kt > 0.3:
        exp = "sleep"
    c.save(); c.translate(x + dx, fy + dy); c.rotate(math.radians(rot)); c.scale(sx, sy)
    person(c, kind, st, 0, 0, sc, exp, d.get("view", "front"), pose)
    c.restore()

def shadow(c, x, fy, w, lift=0.0):
    a = 0.22 * max(0.25, 1 - lift / 300)
    c.save(); c.translate(x, fy + 6); c.scale(w * (1 - min(0.5, lift / 600)), 18)
    c.arc(0, 0, 1, 0, 6.3); c.set_source_rgba(0, 0, 0, a); c.fill(); c.restore()
