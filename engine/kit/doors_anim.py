"""Every Door: full animated render. Usage: python3 doors_anim.py <frame0> <frame1> <out.mp4>   |   python3 doors_anim.py sfx <out.wav>"""
import sys, math, random, contextlib, subprocess
import numpy as np, cv2, cairocffi as cairo
import doors3, doors4, fx, side
from doors3 import render, W, H
from bro import label

FPS = 30
END = 54.2
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

@contextlib.contextmanager
def patch(*trips):
    olds = [(m, n, getattr(m, n)) for m, n, _ in trips]
    for m, n, f in trips: setattr(m, n, f)
    try: yield
    finally:
        for m, n, o in olds: setattr(m, n, o)

# ---------------- animated versions of shots ----------------
def a_d1(c, L, t, k):           # steps up the stairs, one tread at a time, tired
    doors3.night_stairs(c, t)
    sw, sh = 54 * 2.2 * 1.9, 46 * 2.2
    p = k * 2.0; st_i = 1 + min(1, int(p)); f = p - int(p)
    lift = max(0, math.sin(min(1, f / 0.35) * math.pi)) * 30 if f < 0.35 else 0
    x = -60 + st_i * sw + sw * (0.3 + 0.4 * ease(f)); gy = 1880 - (st_i + 1) * sh
    def w(cc):
        doors3.shadow(cc, x, gy, 120)
        side.draw(cc, "kid", doors3.PJ, x, t * 0.7, "walk", "tired", gy - lift)
    L.append(w)
    L.append(lambda cc: doors3.react(cc, x + 90, gy - 900, "zzz", 0.5, 0.9))
    L.append(("fg", lambda cc: doors3.P.banister(cc, -60, 1880, 2.2, 4, "right", spindle="#9aa0c4", wood="#4f3a32", run=1.9)))
    return "JUST TRYING TO GO TO BED", "BED"

def opening(mod, name, k0, k1, k):
    orig = getattr(mod, name)
    def f(*a, **kw):
        kw["open_k"] = k0 + (k1 - k0) * ease(k); return orig(*a, **kw)
    return f

def a_d2a(c, L, t, k):
    with patch((doors3, "portal_door", opening(doors3, "portal_door", 0.04, 0.4, k * 1.3))): return doors3.d2a_v2(c, L, t, k)

def a_d3a(c, L, t, k):
    with patch((doors3, "beach_hut", opening(doors3, "beach_hut", 0.0, 0.4, (k - 0.3) * 1.6))): return doors3.d3a_v3(c, L, t, k)

def a_d4(c, L, t, k):
    o_text, o_react = doors3.outline_text, doors3.react
    def txt(cc, s, *a, **kw):
        if s == "x2":
            if t < 22.2: return
            s = "x1" if t < 23.1 else "x2"
        return o_text(cc, s, *a, **kw)
    def rc(cc, x, y, kind, kk, *a):
        if t < 20.95: return
        return o_react(cc, x, y, kind, min(0.5, (t - 20.95) / 0.3 * 0.5), *a)
    with patch((doors3, "outline_text", txt), (doors3, "react", rc)): return doors3.d4_v2(c, L, t, k)

def a_d4c(c, L, t, k):
    o = fx.confetti
    with patch((fx, "confetti", lambda cc, w, h, tt, t0, *a, **kw: o(cc, w, h, tt, 25.1, *a, **kw))): return doors4.d4c(c, L, t, k)

def a_d6c(c, L, t, k):
    with patch((doors4, "portal_door", opening(doors4, "portal_door", 0.12, 0.35, k * 1.4))): return doors4.d6c(c, L, t, k)

def a_d10(c, L, t, k):
    o = doors4.outline_text
    def txt(cc, s, x, y, size, *a, **kw):
        if s.startswith("JAAAKE"):
            if t < 49.35: return
            q = min(1, (t - 49.35) / 0.25); size = size * (0.4 + 0.6 * q + 0.15 * math.sin(q * math.pi))
            x += 8 * math.sin(t * 40); y += 6 * math.cos(t * 37)
        return o(cc, s, x, y, size, *a, **kw)
    with patch((doors4, "outline_text", txt)): return doors4.d10n(c, L, t, k)

import pieces
def _noclock(fn):
    def f(c, L, t, k):
        with patch((pieces, "wall_clock", lambda *a, **kw: None)): return fn(c, L, t, k)
    return f
a_d7 = _noclock(doors4.d7n); a_d8b = _noclock(doors4.d8b)

def a_d11(c, L, t, k):
    return doors4.d11n(c, L, t, k)

# (start, shot fn, camera move, flash-in)
SHOTS = [
    (0.00, doors3.d0, "push", False),
    (2.90, a_d1, "pan_r", False),
    (6.00, a_d2a, "push", False),
    (7.60, doors3.d2b_v2, "pull", True),
    (12.80, a_d3a, "pan_l", False),
    (15.30, doors3.d3b_v2, "push", True),
    (20.30, a_d4, "tilt_up", False),
    (23.65, doors4.d4b, "push", True),
    (25.20, a_d4c, "pull", False),
    (27.80, doors4.d5n, "tilt_down", False),
    (30.40, doors4.d6n, "push", False),
    (33.00, doors4.d6b, "pan_r", False),
    (34.70, a_d6c, "push", False),
    (36.05, a_d7, "pull", True),
    (39.30, doors4.d8n, "push", False),
    (42.30, a_d8b, "pan_l", False),
    (44.80, doors4.d9n, "push", False),
    (46.80, a_d10, "pull", True),
    (51.10, a_d11, "push", False),
]

def shot_at(t):
    for i in range(len(SHOTS) - 1, -1, -1):
        if t >= SHOTS[i][0]:
            t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            return i, SHOTS[i], (t - SHOTS[i][0]) / (t1 - SHOTS[i][0]), t - SHOTS[i][0]
    return 0, SHOTS[0], 0, 0

def camera(img, move, k):
    e = ease(k)
    z, dx, dy = 1.0, 0.0, 0.0
    if move == "push": z = 1.0 + 0.09 * e
    elif move == "pull": z = 1.09 - 0.09 * e
    elif move == "pan_r": z = 1.07; dx = -35 + 70 * e
    elif move == "pan_l": z = 1.07; dx = 35 - 70 * e
    elif move == "tilt_up": z = 1.07; dy = 60 - 120 * e
    elif move == "tilt_down": z = 1.07; dy = -60 + 120 * e
    mx, my = W * (z - 1) / 2, H * (z - 1) / 2
    dx = max(-mx, min(mx, dx)); dy = max(-my, min(my, dy))
    M = np.float32([[z, 0, -mx + dx], [0, z, -my + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def frame(i):
    t = i / FPS
    idx, (t0, fn, move, flash), k, lt = shot_at(t)
    img, cap = render(fn, t, k)
    img = camera(np.ascontiguousarray(img), move, k)
    if idx == 2 and False: pass
    if flash and lt < 0.2:
        a = 1 - lt / 0.2; img = cv2.addWeighted(img, 1 - a * 0.85, np.full_like(img, 255), a * 0.85, 0)
    img = np.ascontiguousarray(img)
    if cap and cap[0]:
        s = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        label(cairo.Context(s), cap[0], cap[1], 1.0 if idx == 0 else min(1, lt / 0.25)); s.flush()
    return img

# ---------------- sound effects ----------------
def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, *_r in SHOTS[1:]: place(buf, t0 - 0.12, whoosh(0.35), 0.10)      # quiet whooshes on every cut
    for t0, *_r in SHOTS: place(buf, t0 + 0.02, pop(), 0.22)                   # label pops
    place(buf, 2.2, pop(), 0.25)                                               # "?" pops
    place(buf, 6.3, whoosh(1.0), 0.08)                                         # door creak of light
    place(buf, 7.62, thud(), 0.45); place(buf, 7.7, whoosh(1.4), 0.12)          # splash into Hawaii
    place(buf, 12.85, ding(1568, 0.5), 0.25)                                   # morning
    place(buf, 15.35, thud(), 0.4); place(buf, 15.5, whoosh(1.6), 0.12)         # onto the snow
    place(buf, 20.95, ding(1760, 0.7), 0.35)                                   # lightbulb
    place(buf, 22.2, pop(), 0.35); place(buf, 23.1, pop(), 0.4)                 # x1, x2
    place(buf, 23.7, thud(), 0.5)                                              # land back home
    place(buf, 25.25, ding(2093, 0.6), 0.25); place(buf, 25.35, ding(2637, 0.6), 0.2)
    place(buf, 36.1, whoosh(0.6), 0.14)                                        # slide into the seat
    for j in range(14): place(buf, 38.4 + j * 0.06, ding(1900, 0.12), 0.12)     # school bell
    place(buf, 39.35, ding(330, 0.7), 0.3)                                     # uh-oh
    place(buf, 45.2, whoosh(1.0), 0.12)                                        # water rushing out
    place(buf, 46.82, thud(), 0.45); place(buf, 46.9, whoosh(1.4), 0.12)        # Mom splashes into Hawaii
    place(buf, 49.35, thud(), 0.5); place(buf, 49.4, pop(), 0.35)               # JAAAKE
    place(buf, 51.15, ding(1320, 0.9), 0.3)                                    # end card
    return buf[:int(END * SR)]

if __name__ == "__main__":
    if sys.argv[1] == "sfx":
        from bro import write_wav
        write_wav(sys.argv[2], make_sfx()); sys.exit()
    if sys.argv[1] == "still":
        for a in sys.argv[2:]:
            tt = float(a); cv2.imwrite(f"/tmp/st_{a}.png", cv2.resize(frame(int(tt * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
