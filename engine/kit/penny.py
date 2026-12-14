"""$1 Million Now... or a Penny That Doubles? (A/B choice). Built from the kit.
python3 penny.py sheet | still t.. | video"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import (W, H, FPS, H_, OLC, ME, person, text, rrect, label, zoomto, bedroom, back, ease, MOVES, counter, bubble, bill,
                 money_rain, shades, whoosh, pop, ding, cash, thud, env, place, write_wav, SR, ticks)
from styles import Art
from wardrobe import random_casual
from moods import mood
import pieces as P

GAP_AT, GAP = 12.3, 2.6          # silence inserted into the voice for the 5..1 countdown
def T(v): return v if v < GAP_AT else v + GAP
END = T(46.0) + 1.6
BLUE, RED = "#2b7bd6", "#e23b3b"
FRIENDS = [random_casual("kid", s, ME) for s in (21, 34, 47)]

def penny_on(day): return 0.01 * 2 ** (day - 1)
def money_s(v):
    return f"${v:,.2f}" if v < 100000 else f"${v:,.0f}"

def envelope(c, x, y, s, letter, col, k=1.0, open_=0.0, inner=None):
    if k <= 0: return
    sc = s * (back(min(1, k / 0.3)) if k < 0.3 else 1.0)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A = Art(c, 8, OLC)
    if inner and open_ > 0: inner(c, open_)
    A.poly([(-200, -130), (200, -130), (200, 130), (-200, 130)], H_("#fbf7ee"))
    A.poly([(-200, 130), (0, 10), (200, 130)], H_("#ece4d2"))
    fl = 1 - 2 * min(1, open_ * 2)       # flap folds open
    A.poly([(-200, -130), (0, -130 + 140 * fl), (200, -130)], H_("#ece4d2"))
    A.ell(0, 20, 62, 62, H_(col)); text(c, letter, 0, 50, 90, (1, 1, 1))
    c.restore()

def penny(c, x, y, r=40, ang=0.0):
    c.save(); c.translate(x, y); c.scale(math.cos(ang) * 0.9 + 0.1 if ang else 1, 1)
    A = Art(c, 5, OLC); A.ell(0, 0, r, r, H_("#c8783a")); A.ell(0, 0, r * 0.72, r * 0.72, H_("#d98d4a"), ol=False)
    text(c, "1¢", 0, r * 0.32, r * 0.9, H_("#7a3f18")); c.restore()

def ab_badge(c, letter, col, x=110, y=420, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    A = Art(c, 7, OLC); A.ell(0, 0, 80, 80, H_(col)); text(c, letter, 0, 38, 110, (1, 1, 1)); c.restore()

def calendar(c, x, y, day, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    A = Art(c, 7, OLC); A.poly([(-150, -170), (150, -170), (150, 170), (-150, 170)], H_("#ffffff"))
    A.poly([(-150, -170), (150, -170), (150, -80), (-150, -80)], H_(RED))
    text(c, "DAY", 0, -110, 52, (1, 1, 1)); text(c, str(day), 0, 90, 170, OLC); c.restore()

def bars(c, a_val, b_val, k=1.0, x0=200, base=1650, top_h=900, max_v=1_000_000):
    """Bar chart: A's million vs B's pile."""
    A = Art(c, 7, OLC)
    for i, (v, col, lab) in enumerate(((a_val, BLUE, "A"), (b_val, RED, "B"))):
        x = x0 + i * 420; h = max(6, top_h * min(1.2, v / max_v)) * k
        A.poly([(x, base - h), (x + 260, base - h), (x + 260, base), (x, base)], H_(col))
        text(c, lab, x + 130, base + 120, 110, H_(col))
        text(c, money_s(v), x + 130, base - h - 30, 54, OLC)

def kidroom(c): bedroom(c, poster=True)

def sky_street(c):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    P.house(c, 220, 1300, 1.5, "#2bb5a5"); P.house(c, 880, 1300, 1.5, "#ffb020"); P.tree(c, 560, 1300, 1.4)
    A = Art(c, 6, OLC); A.poly([(0, 1300), (W, 1300), (W, H), (0, H)], H_("#c9c3b8"), ol=False)

# ---------------- shots ----------------
def S_hook(c, t, k):
    kidroom(c)
    person(c, "kid", ME, 540, 1880, 1.0, "shocked", "front", dict(L=(100, 150, False), R=(100, 150, False)))
    envelope(c, 270, 1060, 1.2, "A", BLUE, 1.0); envelope(c, 810, 1060, 1.2, "B", RED, 1.0)
    text_c(c, "$1,000,000", 270, 820, 70, BLUE); text_c(c, "1¢ x2 A DAY", 810, 820, 70, RED)
    return dict(label=(0.0, "WHICH ENVELOPE?", "ENVELOPE?"))

def text_c(c, s, x, y, size, col):
    """Bold text with a navy outline (readable on anything)."""
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - e[2] / 2 - e[0], y); c.text_path(s); c.set_source_rgb(*OLC); c.set_line_width(12); c.stroke_preserve()
    c.set_source_rgb(*H_(col)); c.fill(); c.new_path()

def S_a(c, t, k):
    kidroom(c)
    zoomto(c, 1.3, 540, 1250)
    def inner(cc, o):
        for i in range(6):
            bill(cc, -120 + i * 48, -140 - 260 * o + 30 * math.sin(i), -0.3 + i * 0.12, 1.1)
    envelope(c, 540, 1300, 1.4, "A", BLUE, 1.0, open_=min(1, (t - 2.6) / 0.8), inner=inner)
    if t > 3.4: money_rain(c, t, 16, seed=5, speed=500)
    ab_badge(c, "A", BLUE, 140, 520)
    return dict(counter=(540, 780, 1000000 if t > 3.36 else 0, 1.1))

def S_b(c, t, k):
    kidroom(c)
    zoomto(c, 1.3, 540, 1250)
    o = min(1, (t - 5.6) / 0.6)
    envelope(c, 540, 1380, 1.4, "B", RED, 1.0, open_=o)
    if t > 6.1:
        pk = min(1, (t - 6.1) / 0.5); penny(c, 540, 1240 - 260 * ease(pk), 90, ang=0)
    if t > 7.33:
        text_c(c, "x2", 760, 1030, 140 * min(1, (t - 7.33) / 0.2), RED)
    if t > 8.64:
        text_c(c, "30 DAYS", 540, 860, 110 * min(1, (t - 8.64) / 0.2), "#ffd23f")
    ab_badge(c, "B", RED, 140, 520)
    return {}

def split(c, t, kk=1.0):
    A = Art(c, 0, OLC)
    c.set_source_rgb(*H_("#cfe3ff")); c.rectangle(0, 0, W / 2, H); c.fill()
    c.set_source_rgb(*H_("#ffd6d6")); c.rectangle(W / 2, 0, W / 2, H); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(10); c.move_to(W / 2, 0); c.line_to(W / 2, H); c.stroke()
    text_c(c, "A", 270, 620, 260, BLUE); text_c(c, "B", 810, 620, 260, RED)
    text_c(c, "$1,000,000", 270, 780, 66, "#ffffff"); text_c(c, "1¢ DOUBLED", 810, 780, 66, "#ffffff"); text_c(c, "30 DAYS", 810, 860, 56, "#ffffff")

def S_choose(c, t, k):
    split(c, t)
    person(c, "kid", ME, 540, 1900, 1.0, "unsure", "front", dict(L=(30, 128, False), R=(30, 128, False)))
    return dict(label=(T(10.08), "5 SECONDS", "5"))

def S_count(c, t, k):
    split(c, t)
    person(c, "kid", ME, 540, 1960, 0.85, "scared", "front")
    n = 5 - int((t - GAP_AT) / (GAP / 5))
    n = max(1, n); ph = ((t - GAP_AT) / (GAP / 5)) % 1
    def post(c2):
        c2.save(); c2.translate(540, 1060); s = 1.6 - 0.5 * ease(ph); c2.scale(s, s)
        A = Art(c2, 10, OLC); A.ell(0, 0, 170, 170, H_("#ffd23f")); c2.restore()
        text_c(c2, str(n), 540, 1060 + 95 * s, 260 * s, "#1d1b33")
    return dict(post=post, label=(GAP_AT, "A OR B?", "OR"))

def S_arich(c, t, k):
    kidroom(c)
    money_rain(c, t, 36, seed=8, speed=700)
    person(c, "kid", ME, 540, 2100, 1.6, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    ab_badge(c, "A", BLUE, 140, 520)
    return dict(counter=(540, 600, 1000000, 1.3), label=(T(14.88), "MILLIONAIRE BY LUNCH", "LUNCH"))

def S_stuff(c, t, k):
    sky_street(c)
    if t >= T(17.2):
        c.save(); c.translate(560, 1610); s = back(min(1, (t - T(17.2)) / 0.3)); c.scale(s, s); P.car(c, 0, 0, 2.4, "#e23b3b"); c.restore()
    person(c, "kid", ME, 220, 1900, 1.0, "happy", "front", dict(R=(100, 150, False)))
    if t >= T(16.48):   # new phone in his hand
        A = Art(c, 5, OLC); hx, hy = 220 + 195, 1900 - 720
        A.shape(lambda cc: rrect(cc, hx - 40, hy - 70, hx + 40, hy + 70, 14), H_("#15161c")); A.poly([(hx - 30, hy - 56), (hx + 30, hy - 56), (hx + 30, hy + 56), (hx - 30, hy + 56)], H_("#7fd3ff"), ol=False)
    if t >= T(18.0):    # everything: bags + boxes pop in
        for i, (x, col) in enumerate(((760, "#ff6fb0"), (880, "#ffd23f"), (980, "#7b5cff"), (660, "#2bb5a5"))):
            kk = (t - T(18.0) - i * 0.12) / 0.25
            if kk > 0:
                c.save(); c.translate(x, 1880); s = back(min(1, kk)); c.scale(s, s)
                A = Art(c, 6, OLC); A.poly([(-60, -150), (60, -150), (70, 0), (-70, 0)], H_(col)); A.limb([(-30, -150), (-20, -200), (20, -200), (30, -150)], 8, OLC); c.restore()
    ab_badge(c, "A", BLUE, 140, 520)
    lbl = "NEW PHONE" if t < T(17.2) else ("NEW CAR" if t < T(18.0) else "NEW EVERYTHING")
    lt = T(16.24) if t < T(17.2) else (T(17.2) if t < T(18.0) else T(18.0))
    return dict(label=(lt, lbl, lbl.split()[1]))

def S_bpick(c, t, k):
    kidroom(c)
    zoomto(c, 2.0, 520, 1180)
    person(c, "kid", ME, 520, 1840, 1.0, "smug", "front", dict(R=(100, 150, False)))
    penny(c, 520 + 200, 1840 - 760, 46)
    return dict(post=lambda c2: ab_badge(c2, "B", RED, 140, 520))

def S_day(c, t, k, d0, d1, t0, t1):
    c.set_source_rgb(*H_("#fff3e0")); c.paint()
    kk = min(1, max(0, (t - t0) / (t1 - t0)))
    day = int(round(d0 + (d1 - d0) * ease(kk)))
    calendar(c, 540, 1050, day, 1.6)
    v = penny_on(day)
    return dict(hud=(540, 1600, money_s(v), 1.3), post=lambda c2: ab_badge(c2, "B", RED, 140, 520))

def S_day1(c, t, k):
    ex = S_day(c, t, k, 1, 1, T(20.72), T(21.52))
    penny(c, 860, 600, 70); return ex
def S_day10(c, t, k): return S_day(c, t, k, 2, 10, T(22.4), T(23.4))

def S_laugh(c, t, k):
    sky_street(c)
    for i, (x, st) in enumerate(zip((150, 400, 900), FRIENDS)):
        bob = 12 * abs(math.sin(t * 9 + i))
        person(c, "kid", st, x, 1900 - bob, 0.95, "happy", "front", dict(R=(88, 90, False)) if i != 1 else dict(L=(60, 140, True), R=(60, 140, True)))
    person(c, "kid", ME, 660, 1900, 0.95, "sad", "front")
    for i, (bx, by) in enumerate(((150, 950), (420, 880), (920, 930))):
        bubble(c, bx, by, "HAHA", (t - T(24.8) - i * 0.15) / 0.5, 56, (0, 1))
    return dict(hud=(660, 520, "$5.12", 0.9), post=lambda c2: ab_badge(c2, "B", RED, 140, 360))

def S_day20(c, t, k):
    c.set_source_rgb(*H_("#fff3e0")); c.paint()
    kk = min(1, max(0, (t - T(26.4)) / 1.0)); day = int(round(10 + 10 * ease(kk)))
    calendar(c, 840, 620, day, 0.9)
    bars(c, 1_000_000, penny_on(day))
    person(c, "kid", ME, 120, 1950, 0.6, "unsure", "front")
    return dict(label=(T(28.72), "NOWHERE CLOSE", "NOWHERE"), post=lambda c2: ab_badge(c2, "B", RED, 140, 520))

def S_day25(c, t, k):
    c.set_source_rgb(*H_("#fff3e0")); c.paint()
    kk = min(1, max(0, (t - T(30.4)) / 1.2)); day = int(round(20 + 5 * ease(kk)))
    calendar(c, 840, 620, day, 0.9)
    bars(c, 1_000_000, penny_on(day))
    person(c, "kid", ME, 120, 1950, 0.6, "shocked" if day >= 25 else "unsure", "front")
    return dict(post=lambda c2: ab_badge(c2, "B", RED, 140, 520))

def S_day29(c, t, k):
    sky_street(c)
    for i, (x, st) in enumerate(zip((170, 440, 900), FRIENDS)):
        person(c, "kid", st, x, 1900, 0.95, "shocked", "front", dict(L=(130, 175, False), R=(130, 175, False)))
    person(c, "kid", ME, 670, 1900, 0.95, "happy", "front", dict(L=(42, -55, False), R=(42, -55, False)))
    shades(c, "kid", 670, 1900, 0.95)
    kk = min(1, max(0, (t - T(34.3)) / 1.0)); day = int(round(25 + 4 * ease(kk)))
    return dict(hud=(540, 560, money_s(penny_on(day)), 1.2), label=(T(34.3), f"DAY {day}", str(day)), post_b=True)

def S_day30(c, t, k):
    kidroom(c)
    money_rain(c, t, 60, seed=11, speed=950)
    person(c, "kid", ME, 540, 2150, 1.75, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    v = penny_on(29) if t < T(38.76) else penny_on(30)
    return dict(counter=(540, 640, money_s(v), 1.35), label=(T(37.92), "DAY 30", "30"))

def S_five(c, t, k):
    c.set_source_rgb(*H_("#fff3e0")); c.paint()
    kk = min(1, max(0, (t - T(41.3)) / 1.0))
    bars(c, 1_000_000, 1_000_000 + (penny_on(30) - 1_000_000) * ease(kk), top_h=1050, max_v=5_400_000, base=1650)
    return dict(label=(T(41.68), "5x MORE", "5x"))

def S_ask(c, t, k):
    split(c, t)
    def post(c2):
        s = 1 + 0.06 * math.sin(t * 6)
        c2.save(); c2.translate(540, 1300); c2.scale(s, s)
        A = Art(c2, 10, OLC); A.shape(lambda cc: rrect(cc, -420, -150, 420, 150, 60), H_("#1f2a5a")); c2.restore()
        text_c(c2, "A or B?", 540, 1300 + 50 * s, 150 * s, "#ffffff")
        # arrow down to the comments
        c2.save(); c2.translate(540, 1620 + 25 * math.sin(t * 7))
        A2 = Art(c2, 8, OLC); A2.poly([(-50, -100), (50, -100), (50, 0), (110, 0), (0, 110), (-110, 0), (-50, 0)], H_("#ffd23f")); c2.restore()
    return dict(post=post, label=(T(43.92), "BE HONEST", "HONEST"))

SHOTS = [
    (0.00, 2.25, S_hook, "push"), (2.25, 5.35, S_a, "tilt_up"), (5.35, 9.62, S_b, "pull"), (9.62, GAP_AT, S_choose, "push"),
    (GAP_AT, T(12.42), S_count, "crash"),
    (T(12.42), T(16.2), S_arich, "pan_r"), (T(16.2), T(18.92), S_stuff, "pan_l"),
    (T(18.92), T(20.68), S_bpick, "push"), (T(20.68), T(22.52), S_day1, "slow"), (T(22.52), T(24.52), S_day10, "pull"),
    (T(24.52), T(26.36), S_laugh, "dutch"), (T(26.36), T(30.3), S_day20, "tilt_down"), (T(30.3), T(34.12), S_day25, "push"),
    (T(34.12), T(37.24), S_day29, "pan_r"), (T(37.24), T(41.24), S_day30, "crash"), (T(41.24), T(43.5), S_five, "tilt_up"),
    (T(43.5), END, S_ask, "slow"),
]

def frame_at(t):
    for (t0, t1, fn, move) in SHOTS:
        if t0 <= t < t1: break
    k = (t - t0) / (t1 - t0)
    s0, s1, x0, x1, y0, y1, r0, r1 = MOVES[move]; e = k ** 2.5 if move == "crash" else ease(k)
    s, dx, dy, rot = s0 + (s1 - s0) * e, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, r0 + (r1 - r0) * e
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.rotate(math.radians(rot)); c.scale(s, s); c.translate(-W / 2, -H / 2)
    ex = fn(c, t, k) or {}
    if ex.get("counter"):
        cx, cy, v, sc = ex["counter"]; counter(c, cx, cy, v, 1.0, sc)
    c.restore(); surf.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data()).copy()
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    if ex.get("hud"):
        x, y, v, sc = ex["hud"]; counter(c2, x, y, v, 1.0, sc)
    if ex.get("post_b"): ab_badge(c2, "B", RED, 140, 360)
    if ex.get("post"): ex["post"](c2)
    if ex.get("label") and t >= ex["label"][0]:
        lt, w_, kw = ex["label"]; label(c2, w_, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    s2.flush()
    return img

def tick():
    n = int(0.08 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * tt) * env(n, 0.001, 0.015)
def laugh():
    out = np.zeros(int(1.2 * SR))
    for i in range(6):
        n = int(0.12 * SR); tt = np.arange(n) / SR; f = 420 + 60 * (i % 2)
        s_ = np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 30 * tt)) * env(n, 0.005, 0.05)
        j = int(i * 0.17 * SR); out[j:j + n] += s_ * 0.5
    return out
def make_fx():
    np.random.seed(7); fx = np.zeros(int((END + 1) * SR))
    for (t0, *_r) in SHOTS[1:]: place(fx, t0 - 0.15, whoosh(), 0.10)
    place(fx, 0.0, pop(), 0.3); place(fx, 0.15, pop(), 0.3)
    place(fx, 2.6, whoosh(0.3), 0.08); place(fx, 3.36, cash(), 0.5)
    place(fx, 6.1, ding(2400, 0.4), 0.35); place(fx, 7.33, pop(), 0.35); place(fx, 8.64, pop(), 0.35)
    for i in range(5): place(fx, GAP_AT + i * GAP / 5, tick(), 0.7); place(fx, GAP_AT + i * GAP / 5, thud() * 0.3, 0.3)
    place(fx, T(12.42), ding(1568), 0.4)
    place(fx, T(16.24), pop(), 0.3); place(fx, T(17.2), pop(), 0.3); place(fx, T(18.0), ticks(0.5, 10), 0.3)
    place(fx, T(21.6), ding(2400, 0.4), 0.3); place(fx, T(22.4), ticks(1.0, 9), 0.25)
    place(fx, T(24.8), laugh(), 0.45)
    place(fx, T(26.4), ticks(1.0, 10), 0.25); place(fx, T(30.4), ticks(1.2, 4), 0.3); place(fx, T(34.3), ticks(1.0, 4), 0.3)
    place(fx, T(38.76), cash(), 0.6); place(fx, T(41.3), ticks(1.0, 12), 0.25); place(fx, T(43.92), pop(), 0.3)
    return fx[:int(END * SR)]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if mode == "sheet":
        ts = sys.argv[2:] and list(map(float, sys.argv[2:])) or [x for (t0, t1, *_r) in SHOTS for x in (t0 + 0.4 * (t1 - t0), t1 - 0.1)]
        tiles = []
        for t in ts:
            f = cv2.resize(frame_at(t)[:, :, :3], (216, 384)); cv2.putText(f, f"{t:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2); tiles.append(f)
        while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite("/home/claude/penny_sheet.png", np.vstack([np.hstack(tiles[i:i + 7]) for i in range(0, len(tiles), 7)]))
    elif mode == "video":
        write_wav("/home/claude/penny_fx.wav", make_fx())
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/penny_video.mp4"], stdin=subprocess.PIPE)
        for f in range(int(END * FPS)): p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("frames done")
