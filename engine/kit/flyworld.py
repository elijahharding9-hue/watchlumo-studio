"""Fly-through world for WatchLumo what-ifs (LEARNINGS rule 74): detailed sets laid side by side, ONE continuous camera
(whip-pans along the rooms, push-ins to close-ups, pull-backs), no hard cuts except the loop. Grown-up cast + thin outlines +
film grade come from the gold-standard engine (qtonight). A video supplies: SETS, actors(c, t, i), CAMK, labels, title."""
import sys, math, json
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
import qtonight as Q                      # patches styles.Art to thin soft outlines; gives act/POSE/HERO/grade/karaoke/tag
import ctcam as CC
from locations import loc, FG

W, H, FPS = 1080, 1920, 30
SETW = 1300                               # 1080 set + 220 wall between sets (what you fly past on a whip-pan)
Q.flash_k = lambda t: 0.0
act, POSE, HERO = Q.act, Q.POSE, Q.HERO


def SX(i, x=540.0): return i * SETW + x
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u, s=1.7): u = max(0.0, min(1.0, u)) - 1; return 1 + u * u * ((s + 1) * u + s)
def cl(u): return max(0.0, min(1.0, u))
def pop(t, t0, d=.3): return back((t - t0) / d) if t > t0 else 0.0


class Cam:
    """keys: [(t, x, y, z)] world coords. Eased move between consecutive keys (a key repeated = hold with a slow drift)."""
    def __init__(s, keys): s.k = sorted(keys)
    def raw(s, t):
        k = s.k
        if t <= k[0][0]: return k[0][1:]
        for a, b in zip(k, k[1:]):
            if a[0] <= t < b[0]:
                u = ease((t - a[0]) / max(1e-3, b[0] - a[0])); return tuple(p + (q - p) * u for p, q in zip(a[1:], b[1:]))
        return k[-1][1:]
    def __call__(s, t):
        x, y, z = s.raw(t); z = max(1.0, z)
        y = min(max(y, 960 / z), 1920 - 960 / z)              # never show above/below the sets
        return x + 2.5 * math.sin(t * .9), y + 2.5 * math.sin(t * 1.1), z


def phrases(WORDS):
    out, cur = [], []
    for i, (w, a, b) in enumerate(WORDS):
        cur.append(i); nxt = WORDS[i + 1][0] if i + 1 < len(WORDS) else ""
        if w[-1] in ".,?!…\"" or len(cur) >= 3 or (len(cur) == 2 and len(nxt) > 8): out.append((cur[0], cur[-1])); cur = []
    if cur: out.append((cur[0], cur[-1]))
    return out


class Film:
    def __init__(s, SETS, actors, cam, WORDS, END, labels=None, title=None, fg=True, loop_at=None, cut_at=()):
        s.SETS, s.actors, s.cam, s.WORDS, s.END, s.labels, s.title, s.fg = SETS, actors, cam, WORDS, END, labels, title, fg
        s.CAP = phrases(WORDS); s.loop_at = loop_at if loop_at is not None else END - .3; s.cut_at = cut_at

    def world(s, t, v):
        x, y, z = v
        img = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(img); c.set_line_join(1)
        c.set_source_rgb(.12, .11, .15); c.paint()
        c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-x, -y)
        lo, hi = x - W / 2 / z - 50, x + W / 2 / z + 50
        for i, st in enumerate(s.SETS):
            x0 = i * SETW
            if x0 + SETW < lo or x0 > hi: continue
            c.save(); c.translate(x0, 0); c.rectangle(0, 0, W, H); c.clip()
            if isinstance(st, str): loc(c, st, t)
            else: st(c, t)
            s.actors(c, t, i)
            if s.fg and isinstance(st, str): FG(c, st, t)
            c.restore()
            g = cairo.LinearGradient(x0 + W, 0, x0 + SETW, 0); g.add_color_stop_rgb(0, .18, .16, .22); g.add_color_stop_rgb(.5, .26, .23, .3); g.add_color_stop_rgb(1, .18, .16, .22)
            c.set_source(g); c.rectangle(x0 + W, -200, SETW - W, H + 400); c.fill()
        img.flush(); return np.ndarray((H, W, 4), np.uint8, buffer=img.get_data()).copy()

    def frame(s, i):
        t = i / FPS; tt = 0.0 if t >= s.loop_at else t                 # the loop: last beat cuts back to frame 1
        v = s.cam(tt); img = s.world(tt, v)
        if tt > 0:
            p = s.cam(max(0, tt - 1 / FPS)); sp = math.hypot((v[0] - p[0]) * v[2], (v[1] - p[1]) * v[2]) + 250 * abs(v[2] - p[2])
            if sp > 30: k = int(min(90, sp * .9)); img = cv2.blur(img, (k, 1)) if abs(v[0] - p[0]) >= abs(v[1] - p[1]) else cv2.blur(img, (1, k))
        for tc in s.cut_at:
            if abs(tt - tc) < .09: img = Q.zoom_blur(np.ascontiguousarray(img), 1 - abs(tt - tc) / .09)
        img = Q.grade(np.ascontiguousarray(img), tt)
        sf = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf)
        if s.labels: s.labels(c, tt)
        if tt < 1.6 and s.title: s.title(c, tt)
        elif tt > 0:
            c.save(); c.translate(-40, 0); Q.karaoke(c, t, s.WORDS, s.CAP, s.END, y=1440, maxw=740); c.restore()
        sf.flush(); return img

    def sheet(s, ts, out):
        ims = [cv2.resize(s.frame(int(float(x) * FPS))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, str(x), (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 0), 5); cv2.putText(im, str(x), (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2)
        while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 8]) for i in range(0, len(ims), 8)]))

    def render(s, name, out): CC.render(s.frame, s.END, name, out, None)


def sfx(WORDS, END, cam, pops=(), dings=(), thuds=()):
    """whoosh when the camera flies between sets (~0.10), pops on bubbles, dings on reveals, thuds on impacts."""
    from bro import whoosh, pop as popfx, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR)); last = -9
    for i in range(1, int(END * FPS)):
        t = i / FPS; a, b = cam.raw(t - 1 / FPS), cam.raw(t)
        if abs(b[0] - a[0]) * b[2] > 35 and t - last > .5: place(buf, t - .1, whoosh(.35), .10); last = t
    for t in pops: place(buf, t, popfx(), .18)
    for t in dings: place(buf, t, ding(1760, .7), .25)
    for t in thuds: place(buf, t, thud(), .35)
    return buf[:int(END * SR)]
