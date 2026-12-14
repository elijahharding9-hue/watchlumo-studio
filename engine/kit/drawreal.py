"""What If Everything You Drew Came to Life? Built from the kit + crayon drawings.
python3 drawreal.py sheet | still t.. | video"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import (W, H, FPS, H_, OLC, ME, MUM, person, text, rrect, label, zoomto, bedroom, back, ease, MOVES,
                 whoosh, pop, ding, thud, env, place, write_wav, SR, bill as _bill)
from styles import Art, kid, STYLES
from young import YOUNG, SCALE as YS
from moods import mood
import pieces as P

END = 43.8
BRO_ST = dict(STYLES["A  Bold cartoon"]); BRO_ST.update(YOUNG)
BRO_ST.update(hstyle="spiky", hair=H_("#7a4a24"), skin=ME["skin"], outfit="hoodie", top=H_("#2fbf71"), top2=H_("#ffd23f"), pants=H_("#3a3f58"), shoe=H_("#ff3b5c"))

def young(c, st, x, fy, sc, exp="idle", view="front", pose=None):
    c.save(); c.translate(x, fy); c.scale(sc * YS, sc * YS); c.translate(-300, -850); kid(c, st, exp, view, pose); c.restore()

# ---------- crayon look ----------
def cat_path(c, pts, closed=True):
    n = len(pts)
    if n < 3:
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; return
    c.move_to(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        if not closed:
            p0 = pts[max(i - 1, 0)]; p3 = pts[min(i + 2, n - 1)]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    if closed: c.close_path()

def wob(pts, t, seed, amp=4):
    b = int(t * 8)   # line "boil" at 8 fps, like a hand-drawn animation
    r = random.Random(seed * 1000 + b)
    return [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]

def ell_pts(cx, cy, rx, ry, n=14, rot=0):
    return [(cx + rx * math.cos(a) * math.cos(rot) - ry * math.sin(a) * math.sin(rot), cy + rx * math.cos(a) * math.sin(rot) + ry * math.sin(a) * math.cos(rot))
            for a in [2 * math.pi * i / n for i in range(n)]]

def crayon(c, pts, col, t, seed, closed=True, line="#2a1d3a", lw=7, fill_a=0.9, smooth=True):
    """Waxy crayon fill (hatching) + wobbly double outline."""
    col = H_(col) if isinstance(col, str) else col
    p = wob(pts, t, seed)
    if closed:
        c.save(); (cat_path(c, p) if smooth else (c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]], c.close_path()))
        x0, y0, x1, y1 = c.path_extents(); c.clip()
        c.set_source_rgb(*[v * 0.55 + 0.45 for v in col]); c.paint()
        r = random.Random(seed * 7 + int(t * 8)); c.set_source_rgba(*col, fill_a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        y = y0 - (x1 - x0)
        while y < y1 + 20:
            c.move_to(x0 - 20, y + r.uniform(-3, 3)); c.line_to(x1 + 20, y + (x1 - x0) * 0.5 + r.uniform(-3, 3)); y += 13
        c.stroke(); c.restore()
    for k in range(2):
        q = wob(pts, t + k * 0.37, seed + 17 * (k + 1), 3)
        (cat_path(c, q, closed) if smooth else (c.move_to(*q[0]), [c.line_to(*z) for z in q[1:]], c.close_path() if closed else None))
        c.set_source_rgba(*H_(line), 0.85 if k == 0 else 0.5); c.set_line_width(lw if k == 0 else lw * 0.6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def cline(c, pts, t, seed, col="#2a1d3a", lw=10):
    crayon(c, pts, col, t, seed, closed=False, line=col, lw=lw)

def sparkle(c, x, y, k, s=1.0):
    if not (0 < k < 1): return
    c.save(); c.translate(x, y); c.scale(s * (0.5 + k), s * (0.5 + k)); c.rotate(k * 2)
    c.set_source_rgba(1, 0.95, 0.4, 1 - k)
    for a in range(4):
        c.move_to(0, 0); c.line_to(math.cos(a * math.pi / 2) * 60, math.sin(a * math.pi / 2) * 60); c.line_to(math.cos(a * math.pi / 2 + 0.3) * 14, math.sin(a * math.pi / 2 + 0.3) * 14)
    c.fill(); c.restore()

# ---------- crayon things (drawn around 0,0, about 400px wide) ----------
def c_dog(c, t, s=1.0, lick=0.0, hop=0.0):
    c.save(); c.scale(s, s); c.translate(0, -hop)
    cline(c, [(150, -30), (210, -90), (230, -60)], t, 9, "#7a4a24", 14)                      # tail
    for i, (lx, a) in enumerate(((-90, 0), (20, 0.15), (110, -0.1))):                        # 3 legs
        cline(c, [(lx, 20), (lx + 30 * a, 120), (lx + 14 + 30 * a, 125)], t, 20 + i, "#7a4a24", 18)
    crayon(c, ell_pts(10, -20, 170, 80), "#c98d4a", t, 1)
    crayon(c, ell_pts(-170, -110, 90, 80), "#c98d4a", t, 2)
    crayon(c, ell_pts(-230, -170, 30, 60, rot=0.5), "#7a4a24", t, 3)
    c.arc(-200, -125, 12, 0, 6.3); c.arc(-140, -130, 12, 0, 6.3); c.set_source_rgb(*H_("#2a1d3a")); c.fill()
    crayon(c, ell_pts(-245, -85, 22, 16), "#2a1d3a", t, 4)
    if lick > 0:
        crayon(c, [(-200, -60), (-200 - 60 * lick, -40 + 10 * lick), (-230 - 70 * lick, 10), (-180, -40)], "#ff6fb0", t, 5)
    c.restore()

def c_pizza(c, t, s=1.0, steam=True):
    c.save(); c.scale(s, s)
    crayon(c, [(-170, -150), (170, -150), (0, 220)], "#ffd23f", t, 31, smooth=False)
    crayon(c, [(-185, -175), (185, -175), (175, -130), (-175, -130)], "#c98d4a", t, 32)
    for i, (x, y) in enumerate(((-70, -80), (60, -70), (0, 30), (-20, 120))):
        crayon(c, ell_pts(x, y, 30, 30, 9), "#e23b3b", t, 33 + i)
    if steam:
        for i in range(3):
            x = -80 + i * 80; ph = (t * 1.5 + i * 0.3) % 1
            cline(c, [(x, -200 - ph * 60), (x + 20, -240 - ph * 60), (x - 10, -280 - ph * 60), (x + 15, -320 - ph * 60)], t, 40 + i, "#ffffff", 9)
    c.restore()

def c_bill(c, t, s=1.0, warm=False):
    c.save(); c.scale(s, s)
    crayon(c, [(-230, -110), (230, -110), (230, 110), (-230, 110)], "#5fbf6a", t, 51, smooth=False)
    crayon(c, ell_pts(0, 0, 70, 70), "#8fe39a", t, 52)
    text(c, "100", 0, 28, 78, H_("#1f6b2a")); text(c, "$", -170, -40, 60, H_("#1f6b2a")); text(c, "$", 170, 80, 60, H_("#1f6b2a"))
    if warm:
        for i in range(3):
            x = -100 + i * 100; ph = (t * 1.2 + i * 0.33) % 1
            c.set_source_rgba(1, 0.6, 0.2, 1 - ph); c.set_line_width(8)
            cat_path(c, [(x, -140 - ph * 80), (x + 18, -180 - ph * 80), (x - 12, -220 - ph * 80)], False); c.stroke()
    c.restore()

def c_car(c, t, s=1.0, wheel_a=0.0, driver=False):
    c.save(); c.scale(s, s)
    if driver:
        c.save(); c.translate(-10, 28); c.scale(0.42, 0.42); c.translate(-300, -850)
        kid(c, ME, "happy", "front"); c.restore()
    crayon(c, [(-330, 20), (-320, -60), (-150, -80), (-80, -170), (110, -170), (190, -80), (330, -60), (340, 20)], "#e23b3b", t, 61)
    crayon(c, [(-60, -150), (90, -150), (150, -85), (-130, -85)], "#9fd6ff", t, 62, smooth=False) if not driver else None
    crayon(c, ell_pts(300, -30, 22, 16), "#ffd23f", t, 63)
    for i, wx in enumerate((-200, 200)):    # SQUARE wheels
        c.save(); c.translate(wx, 40); c.rotate(wheel_a)
        crayon(c, [(-70, -70), (70, -70), (70, 70), (-70, 70)], "#2a2a30", t, 64 + i, smooth=False)
        crayon(c, [(-25, -25), (25, -25), (25, 25), (-25, 25)], "#b9c2cb", t, 66 + i, smooth=False)
        c.restore()
    c.restore()

def c_pool(c, t, s=1.0):
    c.save(); c.scale(s, s)
    crayon(c, [(-360, -110), (360, -110), (390, 110), (-390, 110)], "#d9dde3", t, 71)
    crayon(c, [(-320, -80), (320, -80), (345, 80), (-345, 80)], "#3fa7ff", t, 72)
    for i in range(3):
        y = -40 + i * 40; ph = t * 2 + i
        cline(c, [(-250 + 20 * math.sin(ph), y), (-120, y - 12), (0, y + 8), (130, y - 10), (250, y)], t, 73 + i, "#ffffff", 7)
    cline(c, [(300, -110), (300, -220)], t, 77, "#b9c2cb", 10); cline(c, [(250, -110), (250, -220)], t, 78, "#b9c2cb", 10)
    c.restore()

def c_tiger(c, t, s=1.0, sleep=True):
    c.save(); c.scale(s, s)
    br = 1 + 0.03 * math.sin(t * 3)
    cline(c, [(230, 0), (300, -40), (330, -120)], t, 81, "#ff8a1e", 22)
    crayon(c, ell_pts(40, 0, 220 * br, 95 * br), "#ff8a1e", t, 82)
    for i in range(5):
        x = -80 + i * 60; cline(c, [(x, -80), (x + 14, -30), (x - 4, 10)], t, 83 + i, "#2a1d3a", 10)
    crayon(c, ell_pts(-200, -20, 100, 85), "#ff8a1e", t, 90)
    crayon(c, ell_pts(-270, -90, 28, 28), "#ff8a1e", t, 91); crayon(c, ell_pts(-140, -95, 28, 28), "#ff8a1e", t, 92)
    crayon(c, ell_pts(-205, 20, 46, 32), "#ffffff", t, 93)
    for sx in (-235, -165):
        cline(c, [(sx - 20, -30), (sx, -20), (sx + 20, -30)] if sleep else [(sx - 5, -30), (sx + 5, -30)], t, 94 + sx, "#2a1d3a", 7)
    crayon(c, ell_pts(-205, 5, 14, 10), "#2a1d3a", t, 97)
    if sleep:
        for i in range(3):
            ph = (t * 0.7 + i / 3) % 1; c.save(); c.translate(-120 + ph * 160, -170 - ph * 200); c.scale(0.6 + ph, 0.6 + ph)
            text(c, "Z", 0, 0, 60, H_("#ffffff")); c.restore()
    c.restore()

def c_monster(c, t, s=1.0, eyes_only=False, reach=0.0):
    c.save(); c.scale(s, s)
    if not eyes_only:
        r = random.Random(5); pts = []
        for i in range(22):
            a = 2 * math.pi * i / 22; rr = (210 if i % 2 else 150) + r.uniform(-20, 20)
            pts.append((rr * math.cos(a) * 1.4, rr * math.sin(a)))
        crayon(c, pts, "#141020", t, 101, line="#000000", fill_a=1.0)
        crayon(c, [(-130, 40), (130, 40), (100, 60), (70, 40), (40, 70), (10, 40), (-20, 70), (-50, 40), (-80, 70), (-110, 40)], "#ffffff", t, 102, smooth=False, line="#ffffff")
    for sx in (-70, 70):
        for rr, a in ((60, 0.15), (40, 0.3)):
            c.arc(sx, -40, rr, 0, 6.3); c.set_source_rgba(1, 0.9, 0.2, a); c.fill()
        crayon(c, ell_pts(sx, -40, 32, 24), "#ffe066", t, 103 + sx, line="#ffe066")
        c.arc(sx, -40, 9, 0, 6.3); c.set_source_rgb(0, 0, 0); c.fill()
    if reach > 0:   # a scribbly claw reaching out
        x = 160 + 260 * reach
        cline(c, [(120, 60), (x * 0.6, 80), (x, 70)], t, 110, "#141020", 34)
        for j in range(3): cline(c, [(x, 70), (x + 50, 40 + j * 30), (x + 70, 50 + j * 34)], t, 111 + j, "#141020", 12)
    c.restore()

# ---------- props ----------
def pencil(c, x, y, ang=-0.6, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    A = Art(c, 6, OLC)
    A.poly([(0, 0), (40, -24), (40, 24)], H_("#f2d29b")); A.poly([(0, 0), (14, -8), (14, 8)], H_("#2a1d3a"))
    A.poly([(40, -24), (380, -24), (380, 24), (40, 24)], H_("#ffd23f")); A.poly([(380, -24), (430, -24), (430, 24), (380, 24)], H_("#b9c2cb"))
    A.shape(lambda cc: rrect(cc, 430, -24, 480, 24, 10), H_("#ff8fb0"))
    c.restore()

def hand(c, x, y, s=1.0, sleeve="#ff8a1e", ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    A = Art(c, 6, OLC); A.limb([(0, 60), (160, 600)], 130, H_(sleeve)); A.ell(0, 0, 70, 82, ME["skin"]); c.restore()

def paper(c, t, draw_fn, prog, pen=True, tilt=-2):
    """POV: drawing on paper at the desk. draw_fn(c) is wiped in left->right as prog goes 0..1."""
    c.set_source_rgb(*H_("#c9a77c")); c.paint()
    A = Art(c, 4, OLC)
    for i in range(7): c.set_source_rgba(0.55, 0.38, 0.22, 0.35); c.set_line_width(3); c.move_to(0, 200 + i * 260); c.line_to(W, 160 + i * 260); c.stroke()
    c.save(); c.translate(540, 980); c.rotate(math.radians(tilt))
    A.poly([(-420, -560), (420, -560), (420, 560), (-420, 560)], H_("#fbf7ee"))
    c.save(); c.rectangle(-420, -560, 840 * prog, 1120); c.clip(); draw_fn(c); c.restore()
    c.restore()
    if pen:
        ex = 540 - 420 + 840 * prog; ey = 980 + 80 * math.sin(t * 22)
        hand(c, ex + 130, ey + 230, 1.0, ang=-0.3); pencil(c, ex, ey, -0.9 + 0.05 * math.sin(t * 30))

def kidroom(c, night=False):
    bedroom(c, poster=True)

def living(c):
    P.wall(c, 0, 0, W, 1460, "stripes", "#f3e3c8", "#ead6b4"); P.floor(c, 0, 1460, W, H, "wood")
    P.window(c, 830, 560, 1.4, "day", "#e85d8a"); P.picture(c, 300, 520, 1.3, "family"); P.floor_lamp(c, 90, 1500, 1.8, on=True); P.plant(c, 1010, 1520, 1.5)

# ---------- shots ----------
def S_hook(c, t, k):
    # POV: the pencil has just finished a crayon tiger, and it bursts off the page at you
    paper(c, t, lambda cc: None, 1.0, pen=False, tilt=-3)
    sh = 10 * math.sin(t * 50); c.save(); c.translate(sh, 0)
    for i in range(18):   # speed lines
        a_ = i * 2 * math.pi / 18 + 0.1; r0 = 380 + 40 * ((t * 3 + i * 0.37) % 1)
        c.move_to(540 + math.cos(a_) * r0, 1000 + math.sin(a_) * r0); c.line_to(540 + math.cos(a_) * 1300, 1000 + math.sin(a_) * 1300)
    c.set_source_rgba(0.16, 0.11, 0.23, 0.35); c.set_line_width(10); c.stroke()
    ph = min(1.0, 0.55 + t / 2.3 * 0.5)
    c.save(); c.translate(560, 1080 - 80 * ph); c.rotate(-0.15); c.scale(1.05 + 0.6 * ph, 1.05 + 0.6 * ph); c_tiger(c, t, 1.0, sleep=False); c.restore()
    c.restore()
    for i in range(6): sparkle(c, 160 + i * 150, 1500 - 220 * (i % 2), ((t * 1.4 + i * 0.21) % 1), 1.4)
    hand(c, 930, 1720, 1.0, ang=-0.3); pencil(c, 800, 1490, -0.9)
    return dict(label=(0.0, "WHATEVER YOU DRAW COMES ALIVE", "ALIVE"))

def S_drawdog(c, t, k):
    paper(c, t, lambda cc: (cc.save(), cc.translate(20, 80), c_dog(cc, t, 1.25), cc.restore()), min(1, k * 1.3))
    return {}

def S_dog(c, t, k):
    zoomto(c, 1.45, 580, 1255)
    kidroom(c)
    person(c, "kid", ME, 380, 1840, 1.0, "unsure" if t < 6.2 else "happy", "front", dict(L=(30, 128, False), R=(30, 128, False)) if t < 6.2 else None)
    hop = abs(math.sin(t * 6)) * 60
    c.save(); c.translate(760, 1720); c.rotate(0.08 * math.sin(t * 6)); c_dog(c, t, 0.9, hop=hop); c.restore()
    if 6.0 < t < 6.9:
        c.save(); c.translate(840, 1300); text(c, "3?!", 0, 0, 110, H_("#ffd23f")); c.restore()
    return {}

def S_lick(c, t, k):
    kidroom(c)
    zoomto(c, 2.0, 430, 1180)
    person(c, "kid", ME, 380, 1840, 1.0, "happy", "front", dict(L=(70, 150, False)))
    lk = 0.5 + 0.5 * math.sin(t * 14)
    c.save(); c.translate(705, 1340); c_dog(c, t, 0.85, lick=lk); c.restore()
    return {}

def S_drawpizza(c, t, k):
    zoomto(c, 1.3, 540, 960)
    paper(c, t, lambda cc: (cc.save(), cc.translate(0, 40), c_pizza(cc, t, 1.4, steam=False), cc.restore()), min(1, k * 1.25), tilt=9)
    return {}

def S_pizza(c, t, k):
    kidroom(c)
    zoomto(c, 1.6, 560, 1200)
    x, fy, sc = 460, 1840, 1.0
    person(c, "kid", ME, x, fy, sc, "happy", "front", dict(R=(100, 150, False)))
    c.save(); c.translate(x + 215, fy - 690); c.rotate(-0.3); c_pizza(c, t, 0.45); c.restore()
    if t > 11.0:   # cheese stretch from the slice to his mouth
        cline(c, [(x + 230, fy - 670), (x + 140, fy - 560), (x + 40, fy - 540)], t, 120, "#ffd23f", 12)
    lbls = [(10.24, "HOT"), (11.04, "CHEESY"), (12.0, "REAL")]
    cur = [w for (tt, w) in lbls if t >= tt]
    return dict(label=(max(tt for (tt, w) in lbls if t >= tt), cur[-1] + ".", cur[-1] + ".")) if cur else {}

def S_smart(c, t, k):
    kidroom(c)
    zoomto(c, 2.2, 520, 1200)
    person(c, "kid", ME, 520, 1840, 1.0, "smug", "front")
    return {}

def S_drawbill(c, t, k):
    zoomto(c, 1.75, 540, 980)
    paper(c, t, lambda cc: c_bill(cc, t, 1.5), min(1, k * 1.2), tilt=-6)
    return {}

def S_catch(c, t, k):
    kidroom(c)
    c.set_source_rgba(1, 1, 1, 0.25); c.paint()
    land = min(1, (t - 16.3) / 0.55)
    y = 400 + 980 * ease(land); rot = (1 - land) * 1.2 * math.sin(t * 5)
    hand(c, 540, 1500, 1.5)
    c.save(); c.translate(540, y); c.rotate(rot); c_bill(c, t, 1.0, warm=t > 17.4); c.restore()
    for i in range(4): sparkle(c, 380 + i * 110, 1100 - 60 * (i % 2), ((t - 16.85) * 1.6 + i * 0.2) % 1 if t > 16.85 else 0, 0.9)
    return dict(label=(17.44, "STILL WARM", "WARM") if t > 17.44 else None)

def S_works(c, t, k):
    kidroom(c)
    zoomto(c, 1.7, 520, 1200)
    person(c, "kid", ME, 520, 1840, 1.0, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    return dict(label=(18.5, "IT WORKS", "WORKS"))

def S_thousand(c, t, k):
    kidroom(c)
    rnd = random.Random(4)
    pile = min(1, (t - 19.5) / 2.0)
    for i in range(int(70 * pile)):
        _bill(c, rnd.uniform(60, 1020), 1880 - rnd.uniform(0, 360) * pile, rnd.uniform(-0.6, 0.6), 1.2)
    person(c, "kid", ME, 540, 1700, 1.0, "happy", "front", dict(L=(40, -70, True), R=(40, -70, True, None)))
    for i in range(10):   # bills flying off the page
        ph = (t * 1.3 + i * 0.1) % 1
        _bill(c, 540 + (i - 4.5) * (90 + 420 * ph), 1420 - 420 * ph, ph * 6 + i, 0.9)
    return dict(label=(19.9, "1,000 BILLS", "1,000"))

def S_car(c, t, k):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    P.house(c, 380, 1350, 1.9, "#e2734a"); P.tree(c, 950, 1350, 1.6)
    A = Art(c, 6, OLC); A.poly([(0, 1350), (W, 1350), (W, H), (0, H)], H_("#5fbf6a"), ol=False)
    A.poly([(200, 1350), (720, 1350), (960, H), (60, H)], H_("#b9b4aa"))
    c.save(); c.translate(560, 1640); c_car(c, t, 1.25); c.restore()
    for i in range(4): sparkle(c, 250 + i * 200, 1450 - 80 * (i % 2), ((t * 1.2 + i * 0.25) % 1), 1.0)
    return dict(label=(21.6, "SUNDAY", "SUNDAY"))

def S_pool(c, t, k):
    kidroom(c)
    c.save(); c.translate(560, 1700); c_pool(c, t, 1.3); c.restore()
    jump = (t - 24.0) / 1.0
    if jump < 0.85:
        y = 1500 - 500 * math.sin(max(0, jump) * math.pi) if jump > 0 else 1500
        person(c, "kid", ME, 560, y, 0.85, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    else:
        for i in range(10):
            ph = jump - 0.85; a = i * 0.6
            c.arc(560 + math.cos(a) * 300 * ph * 2, 1640 - abs(math.sin(a)) * 400 * ph * 2 + 900 * (ph * 2) ** 2, 22, 0, 6.3); c.set_source_rgba(0.6, 0.85, 1, 0.9); c.fill()
    return {}

def S_tiger(c, t, k):
    living(c)
    P.sofa(c, 540, 1720, 2.6, "#7b5cff")
    c.save(); c.translate(600, 1470); c_tiger(c, t, 1.0); c.restore()
    person(c, "kid", ME, 170, 1900, 0.85, "happy", "3q")
    return {}

def S_wheels(c, t, k):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    P.house(c, 200, 1250, 1.4, "#7b5cff"); P.house(c, 760, 1250, 1.4, "#2bb5a5"); P.road(c, 0, W, 1250, 1.6)
    x = 140 + 700 * k; ang = (x / 100.0)
    bump = abs(math.sin(ang * 2)) * 40
    c.save(); c.translate(x, 1570 - bump); c.rotate(0.06 * math.sin(ang * 4)); c_car(c, t, 1.25, wheel_a=ang, driver=True); c.restore()
    return dict(label=(28.36, "SQUARE WHEELS", "SQUARE") if t > 28.36 else None)

def S_night(c, t, k):
    c.set_source_rgb(*H_("#121a35")); c.paint()
    rnd = random.Random(3)
    for i in range(80): c.arc(rnd.uniform(0, W), rnd.uniform(0, 1100), rnd.uniform(1.5, 3.5), 0, 6.3); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    c.arc(840, 380, 110, 0, 6.3); c.set_source_rgb(*H_("#fff6cc")); c.fill()
    P.house(c, 540, 1500, 2.3, "#e2734a", night=True, lights=(False, True, False))
    A = Art(c, 6, OLC); A.poly([(0, 1500), (W, 1500), (W, H), (0, H)], H_("#2c4a33"), ol=False)
    c.save(); c.translate(560, 1640); c_car(c, t, 0.7); c.restore()
    return dict(mood="night", lights=[(840, 380, 260)])

def bedscene(c, t, exp, monster=0.0, eyes=False):
    kidroom(c)
    A = Art(c, 6, OLC)
    bx, bfy, bs = 470, 1780, 2.0
    P.bed(c, bx, bfy, bs, made=False)
    w = 420 * bs
    # dark gap under the bed
    A.poly([(bx - w / 2 + 20, bfy - 84), (bx + w / 2 - 20, bfy - 84), (bx + w / 2 - 20, bfy - 2), (bx - w / 2 + 20, bfy - 2)], H_("#0b0a12"), ol=False)
    if eyes or monster > 0:
        c.save(); c.translate(bx + 60, bfy - 30); c_monster(c, t, 1.0, eyes_only=True, reach=monster); c.restore()
    # you, sitting up in bed under the blanket
    person(c, "kid", ME, bx - w / 2 + 230, bfy - 260, 0.95, exp, "front", dict(L=(30, -80, True), R=(30, -80, True), legs="sit"))
    A.poly([(bx - w / 2 + 120, bfy - 340), (bx + w / 2, bfy - 320), (bx + w / 2 + 10, bfy - 90), (bx - w / 2 + 110, bfy - 90)], H_("#3fa7ff"), smooth=True)

def S_scribble(c, t, k):
    bedscene(c, t, "scared")
    def post(c2):
        for i in range(3):
            ph = (t * 1.5 + i / 3) % 1
            c2.save(); c2.translate(880 + 20 * math.sin(t * 9 + i), 700 + i * 160); c2.rotate(-0.15)
            c2.select_font_face("Poppins", 0, 1); c2.set_font_size(84); c2.move_to(-220, 0); c2.text_path("SCRIBBLE")
            c2.set_source_rgba(0.1, 0.08, 0.15, 1 - ph); c2.set_line_width(12); c2.stroke_preserve(); c2.set_source_rgba(1, 0.85, 0.3, 1 - ph); c2.fill(); c2.restore()
    return dict(mood="night", lights=[(300, 1250, 220)], post=post)

def S_brother(c, t, k):
    zoomto(c, 1.4, 600, 1235)
    P.wall(c, 0, 0, W, 1500, "stripes", "#cde8c4", "#bfdcb5"); P.floor(c, 0, 1500, W, H, "wood")
    young(c, BRO_ST, 520, 1960, 1.5, "happy", "3q", dict(L=(40, -70, True), R=(55, -60, True)))
    P.desk(c, 560, 2060, 2.1, laptop=False); P.floor_lamp(c, 930, 1960, 1.6, on=True)
    DESK_TOP = 2060 - 2.1 * 150
    A = Art(c, 4, OLC); A.poly([(360, DESK_TOP - 20), (720, DESK_TOP - 20), (700, DESK_TOP + 20), (380, DESK_TOP + 20)], H_("#fbf7ee"))
    c.save(); c.translate(520, DESK_TOP - 30); c.scale(0.25, 0.25); c_monster(c, t, 0.6); c.restore()
    pencil(c, 640, DESK_TOP - 30, -1.0, 0.6)
    return dict(mood="night", lights=[(760, 1200, 300)], label=(35.2, "HE FOUND YOUR PENCIL", "PENCIL"))

def S_six(c, t, k):
    P.wall(c, 0, 0, W, 1500, "stripes", "#cde8c4", "#bfdcb5"); P.floor(c, 0, 1500, W, H, "wood")
    zoomto(c, 2.3, 560, 1160)
    young(c, BRO_ST, 560, 1760, 1.15, "happy", "front")
    return dict(mood="night", lights=[(700, 1000, 500)], label=(36.4, "HE'S 6", "6"))

def S_drawmonster(c, t, k):
    paper(c, t, lambda cc: (cc.save(), cc.translate(0, 0), c_monster(cc, t, 1.25), cc.restore()), min(1, k * 1.2), pen=True, tilt=3)
    c.set_source_rgba(0.6, 0.0, 0.0, 0.12 + 0.1 * math.sin(t * 8)); c.paint()
    return dict(mood="scary", lights=[(540, 980, 520)])

def S_underbed(c, t, k):
    zoomto(c, 1.6, 500, 1320)
    bedscene(c, t, "scared", monster=min(1, (t - 39.6) / 0.9) if t > 39.6 else 0, eyes=True)
    def post(c2):   # the eyes glow through the dark (drawn after the night grade)
        s_, dx, dy, rot = CAM
        c2.save(); c2.translate(W / 2 + dx, H / 2 + dy); c2.rotate(math.radians(rot)); c2.scale(s_, s_); c2.translate(-W / 2, -H / 2)
        zoomto(c2, 1.6, 500, 1320); c2.translate(470 + 60, 1780 - 30); c_monster(c2, t, 1.0, eyes_only=True); c2.restore()
    return dict(post=post, mood="night", lights=[(540, 1220, 320), (300, 900, 240)])

def S_ask(c, t, k):
    # end card: the question, written in crayon on the page
    def words(cc):
        lines = [("WHAT WOULD", "#2a1d3a"), ("YOU DRAW", "#2a1d3a"), ("FIRST?", "#e23b3b")]
        for i, (ln, col) in enumerate(lines):
            cc.select_font_face("Poppins", 0, 1); cc.set_font_size(104 if i < 2 else 160); e = cc.text_extents(ln)
            cc.move_to(-e[2] / 2 - e[0], -260 + i * 170 + (40 if i == 2 else 0)); cc.text_path(ln)
            cc.set_source_rgb(*H_(col)); cc.fill()
        for i, d in enumerate((c_dog, c_pizza)):
            pass
        cc.save(); cc.translate(-200, 330); c_pizza(cc, t, 0.45, steam=False); cc.restore()
        cc.save(); cc.translate(170, 360); c_dog(cc, t, 0.5); cc.restore()
    paper(c, t, words, min(1, k * 1.8 + 0.05), pen=k < 0.55, tilt=-2)
    if k > 0.5:   # comment arrow
        a = min(1, (k - 0.5) / 0.2); c.save(); c.translate(860, 1640 + 20 * math.sin(t * 6)); c.scale(a, a)
        crayon(c, [(-40, -90), (40, -90), (40, 10), (90, 10), (0, 100), (-90, 10), (-40, 10)], "#ffd23f", t, 140, smooth=False); c.restore()
    return {}

SHOTS = [
    (0.00, 2.30, S_hook, "push"), (2.30, 3.85, S_drawdog, "slow"), (3.85, 7.15, S_dog, "pan_r"), (7.15, 8.80, S_lick, "dutch"),
    (8.80, 10.10, S_drawpizza, "tilt_down"), (10.10, 12.85, S_pizza, "push"), (12.85, 14.35, S_smart, "crash"),
    (14.35, 16.30, S_drawbill, "slow"), (16.30, 18.42, S_catch, "tilt_up"), (18.42, 19.50, S_works, "push"),
    (19.50, 21.50, S_thousand, "pull"), (21.50, 23.85, S_car, "pan_r"), (23.85, 25.20, S_pool, "tilt_up"),
    (25.20, 27.50, S_tiger, "pan_l"), (27.50, 30.85, S_wheels, "slow"), (30.85, 32.55, S_night, "push"),
    (32.55, 34.30, S_scribble, "pan_r"), (34.30, 36.30, S_brother, "push"), (36.30, 37.45, S_six, "crash"),
    (37.45, 39.40, S_drawmonster, "dutch"), (39.40, 41.30, S_underbed, "push"), (41.30, END, S_ask, "slow"),
]

def frame_at(t):
    for (t0, t1, fn, move) in SHOTS:
        if t0 <= t < t1: break
    k = (t - t0) / (t1 - t0)
    s0, s1, x0, x1, y0, y1, r0, r1 = MOVES[move]; e = k ** 2.5 if move == "crash" else ease(k)
    s, dx, dy, rot = s0 + (s1 - s0) * e, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, r0 + (r1 - r0) * e
    global CAM; CAM = (s, dx, dy, rot)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.rotate(math.radians(rot)); c.scale(s, s); c.translate(-W / 2, -H / 2)
    ex = fn(c, t, k) or {}
    c.restore(); surf.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data()).copy()
    if ex.get("mood"):
        img = mood(img, ex["mood"], ex.get("lights", ()))
        if img.shape[2] == 3: img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
        img = np.ascontiguousarray(img)
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    if ex.get("post"): ex["post"](c2)
    if ex.get("label") and t >= ex["label"][0]:
        lt, w_, kw = ex["label"]; label(c2, w_, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    s2.flush()
    return img

def scribble_snd(d):
    n = int(d * SR); x = np.random.randn(n).astype(np.float32)
    x = cv2.GaussianBlur(x.reshape(1, -1), (0, 0), 1.2).ravel()
    tt = np.arange(n) / SR; gate = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 7 * tt + np.sin(2 * np.pi * 1.3 * tt)))
    return x * gate * 0.5
def boing():
    n = int(0.35 * SR); tt = np.arange(n) / SR; f = 300 + 120 * np.sin(2 * np.pi * 9 * tt)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.15)
def splash():
    n = int(0.8 * SR); x = np.random.randn(n).astype(np.float32); x = cv2.GaussianBlur(x.reshape(1, -1), (0, 0), 3).ravel() * 3
    return x * env(n, 0.005, 0.25)
def growl():
    n = int(1.6 * SR); tt = np.arange(n) / SR
    return (np.sign(np.sin(2 * np.pi * 55 * tt)) * 0.3 + 0.4 * np.random.randn(n) * 0.3) * np.minimum(1, tt / 0.4) * np.exp(-np.maximum(0, tt - 1.0) * 4) * 0.6
def make_fx():
    np.random.seed(3); fx = np.zeros(int((END + 1) * SR))
    for (t0, *_r) in SHOTS[1:]: place(fx, t0 - 0.15, whoosh(), 0.10)
    for (t0, t1) in ((2.3, 3.85), (8.8, 10.1), (14.35, 16.3), (37.45, 39.4)): place(fx, t0, scribble_snd(t1 - t0 - 0.1), 0.35)
    place(fx, 0.0, ding(1568, 0.9), 0.4)
    for tt in np.arange(3.9, 7.1, 0.52): place(fx, tt, boing(), 0.18)
    place(fx, 7.6, pop(), 0.3); place(fx, 10.24, pop(), 0.3); place(fx, 11.04, pop(), 0.3); place(fx, 12.0, ding(1760, 0.7), 0.4)
    place(fx, 16.85, thud() * 0.4, 0.4); place(fx, 18.5, ding(2093, 0.8), 0.45)
    for tt in np.arange(19.6, 21.4, 0.11): place(fx, tt, pop(), 0.12)
    place(fx, 24.85, splash(), 0.5)
    for tt in np.arange(27.6, 30.8, 0.32): place(fx, tt, thud() * 0.25, 0.35)
    place(fx, 32.55, scribble_snd(1.7), 0.3)
    place(fx, 36.64, ding(660, 0.9), 0.3)
    place(fx, 39.5, growl(), 0.55)
    place(fx, 41.3, scribble_snd(1.4), 0.3); place(fx, 42.4, pop(), 0.35)
    return fx[:int(END * SR)]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if mode == "sheet":
        ts = sys.argv[2:] and list(map(float, sys.argv[2:])) or [x for (t0, t1, *_r) in SHOTS for x in (t0 + 0.35 * (t1 - t0), t1 - 0.1)]
        tiles = []
        for t in ts:
            f = cv2.resize(frame_at(t)[:, :, :3], (216, 384)); cv2.putText(f, f"{t:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2); tiles.append(f)
        while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite("/home/claude/draw_sheet.png", np.vstack([np.hstack(tiles[i:i + 7]) for i in range(0, len(tiles), 7)]))
    elif mode == "still":
        for t in map(float, sys.argv[2:]): cv2.imwrite(f"/tmp/d_{t:.2f}.png", cv2.resize(frame_at(t)[:, :, :3], (540, 960)))
    elif mode == "video":
        write_wav("/home/claude/draw_fx.wav", make_fx())
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/draw_video.mp4"], stdin=subprocess.PIPE)
        for f in range(int(END * FPS)): p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("frames done")
