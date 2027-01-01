"""A Sugar Cube Of This Star Weighs A Billion Tons, REBUILT on flyworld (rule 74/84). Sets side by side, one camera:
lab scale (hook), space + pulsar, dying star collapse, sun -> city-sized ball, your kitchen (the cube), Earth cross-section, Earth cutaway.
python3 neutron2.py sheet t.. | test | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import neutron as NT
import says as S2
from bro import H_
from fx import outline_text
from wardrobe import random_casual
from locations import loc
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/neutron/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

FY, SC = 1830, .86
A_ = F.Q.styles.Art; OL = (.17, .14, .19)
IDLE, NERV, CHEEKS, HANDS = POSE["IDLE"], POSE["NERVOUS"], POSE["CHEEKS"], POSE["HANDS_UP"]
SCI1 = dict(random_casual("man", 41, S2.ME), top=H_("#f4f4f4"), top2=H_("#dfe7ee"), glasses=True)
SCI2 = dict(random_casual("mom", 46, S2.ME), top=H_("#f4f4f4"), top2=H_("#dfe7ee"))
OFFER = dict(L=(20, 10, False), R=(70, 80, False))


def grad(c, y0, y1, c0, c1, x0=-60, x1=1140):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(c0)); g.add_color_stop_rgb(1, *H_(c1)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()


def starfield(c, t, n=110, seed=3, y1=1920):
    rnd = random.Random(seed)
    for i in range(n):
        x, y, r = rnd.uniform(-40, 1120), rnd.uniform(0, y1), rnd.uniform(1.5, 4.5); a = .5 + .5 * math.sin(t * 2 + i)
        c.arc(x, y, r, 0, 6.3); c.set_source_rgba(1, 1, 1, .35 + .6 * a); c.fill()


def cracks(c, x, y, k, seed=5, n=9, L=420):
    if k <= 0: return
    rnd = random.Random(seed); c.set_source_rgb(*OL); c.set_line_width(7)
    for i in range(n):
        a = math.pi + (i + .5) / n * math.pi if i % 2 else (i + .5) / n * math.pi * .25 - .1
        a = rnd.uniform(0, math.pi * 2); px, py = x, y; c.move_to(px, py)
        for j in range(4):
            px += math.cos(a) * L * k / 4 * rnd.uniform(.6, 1.2); py += math.sin(a) * L * k / 4 * .35 * rnd.uniform(.6, 1.2); a += rnd.uniform(-.5, .5); c.line_to(px, py)
        c.stroke()


def hole(c, x, y, k, rx=170):
    if k <= 0: return
    A = A_(c, 7, OL); A.ell(x, y, rx * k, rx * .32 * k, H_("#1a1410")); A.ell(x, y - 6 * k, rx * .8 * k, rx * .2 * k, H_("#0b0806"))


# ---------------------------------------------------------------- sets
def s_lab(c, t):
    grad(c, 0, 1500, "#cfd9e3", "#b7c4d1")
    A = A_(c, 8, OL)
    for x in (120, 540, 960): A.poly([(x - 130, 0), (x + 130, 0), (x + 110, 40), (x - 110, 40)], H_("#fffbe6"))
    A.poly([(230, 470), (850, 470), (850, 800), (230, 800)], H_("#2c3350")); A.poly([(260, 500), (820, 500), (820, 770), (260, 770)], H_("#0d0f1a"))
    fl = .85 + .15 * math.sin(t * 17)
    outline_text(c, "1,000,000,000", 540, 640, 76, "#ff4d4d", 0); outline_text(c, "TONS", 540, 735, 58, "#ff9b9b", 0)
    c.set_source_rgba(1, .3, .3, .08 * fl); c.rectangle(260, 500, 560, 270); c.fill()
    for y in (900, 1120):                                                                  # shelves of glassware
        A.limb([(-60, y), (200, y)], 14, H_("#7a8696")); A.limb([(880, y), (1140, y)], 14, H_("#7a8696"))
        for k, (x, col) in enumerate(((20, "#5fd3a0"), (80, "#ff8fa3"), (140, "#7fb2ff"), (930, "#ffd23f"), (990, "#5fd3a0"), (1050, "#b58cff"))):
            A.poly([(x - 22, y - 10), (x + 22, y - 10), (x + 14, y - 110), (x - 14, y - 110)], H_("#e9f3f7")); A.poly([(x - 20, y - 12), (x + 20, y - 12), (x + 17, y - 55), (x - 17, y - 55)], H_(col))
    for x in range(-60, 1140, 80): A.poly([(x, 1420), (x + 40, 1420), (x + 80, 1500), (x + 40, 1500)], H_("#ffd23f"))   # hazard stripe
    grad(c, 1500, 1920, "#9aa6b2", "#808b97")
    for x in (-60, 330, 750): c.move_to(x, 1500); c.line_to(x - 80, 1920); c.set_source_rgba(0, 0, 0, .15); c.set_line_width(6); c.stroke()
    sag = 18 + 6 * math.sin(t * 3)
    cracks(c, 540, 1700, 1.0, seed=3, n=12, L=620)
    A.poly([(220, 1640 + sag), (860, 1640 + sag), (900, 1720 + sag), (180, 1720 + sag)], H_("#c3ccd6"))                    # the scale platform, bending
    for x in range(200, 880, 70): A.poly([(x, 1700 + sag), (x + 35, 1700 + sag), (x + 50, 1720 + sag), (x + 15, 1720 + sag)], H_("#1d1b33"))
    NT.cube(c, 540, 1560 + sag, 1.35, t * 2)


def s_space(c, t):
    grad(c, 0, 1920, "#05061c", "#1c1446")
    g = cairo.RadialGradient(260, 500, 0, 260, 500, 520); g.add_color_stop_rgba(0, .55, .2, .6, .35); g.add_color_stop_rgba(1, .55, .2, .6, 0); c.set_source(g); c.paint()
    g = cairo.RadialGradient(860, 1500, 0, 860, 1500, 600); g.add_color_stop_rgba(0, .15, .35, .7, .35); g.add_color_stop_rgba(1, .15, .35, .7, 0); c.set_source(g); c.paint()
    starfield(c, t)
    for x, y, s in ((160, 1600, 1), (900, 380, .7)):                                       # far galaxies
        c.save(); c.translate(x, y); c.rotate(.5); c.scale(s, s * .4); c.arc(0, 0, 60, 0, 6.3); c.restore(); c.set_source_rgba(.9, .85, 1, .35); c.fill()
    NT.nstar(c, 540, 960, 80, t)


def s_crush(c, t):
    grad(c, 0, 1920, "#0b0618", "#25102a"); starfield(c, t, 80, 8)
    t0, t1 = T("crushed"), T("that")
    u = ease((t - t0) / (t1 - t0))
    r = 430 - 390 * u
    col = tuple(a + (b - a) * u for a, b in zip((.75, .25, .15), (.9, .96, 1)))
    if u < 1:
        g = cairo.RadialGradient(540, 960, r * .2, 540, 960, r * 1.5); g.add_color_stop_rgba(0, *col, .6); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(540, 960, r * 1.5, 0, 6.3); c.fill()
    A = A_(c, 8, OL); A.ell(540, 960, r, r, col)
    if u < .05:
        rnd = random.Random(2)
        for i in range(6): A.ell(540 + rnd.uniform(-250, 250), 960 + rnd.uniform(-250, 250), rnd.uniform(30, 70), rnd.uniform(20, 50), (.5, .15, .1))   # dark patches: dead
    if 0 < u < 1:
        for i in range(10):                                                                 # squeeze arrows
            a = i / 10 * math.pi * 2 + t; d = r + 120 + 60 * math.sin(t * 8 + i)
            x, y = 540 + math.cos(a) * d, 960 + math.sin(a) * d
            c.move_to(x, y); c.line_to(540 + math.cos(a) * (r + 40), 960 + math.sin(a) * (r + 40)); c.set_source_rgba(1, .9, .7, .8); c.set_line_width(10); c.stroke()
    if u >= 1:
        NT.nstar(c, 540, 960, 40, t)
        k = cl((t - t1) / .4)
        c.arc(540, 960, 60 + 700 * k, 0, 6.3); c.set_source_rgba(1, 1, 1, .5 * (1 - k)); c.set_line_width(14); c.stroke()


def s_city(c, t):
    grad(c, 0, 1920, "#0a0d2a", "#2b2350"); starfield(c, t, 70, 11, 1200)
    t0, t1 = T("fits") - .2, T("ball") + .2
    u = ease((t - t0) / (t1 - t0))
    r = 760 - 500 * u; y = 760 + 220 * u
    col = tuple(a + (b - a) * u for a, b in zip((1, .8, .25), (.92, .97, 1)))
    g = cairo.RadialGradient(540, y, r * .3, 540, y, r * 1.5); g.add_color_stop_rgba(0, *col, .5); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(540, y, r * 1.5, 0, 6.3); c.fill()
    A_(c, 8, OL).ell(540, y, r, r, col)
    if u > .98:
        c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); c.set_dash([20, 14])
        c.move_to(280, 1300); c.line_to(800, 1300); c.stroke(); c.set_dash([])
        for x in (280, 800): c.move_to(x, 1270); c.line_to(x, 1330); c.stroke()
    A = A_(c, 6, OL); rnd = random.Random(6)
    for x, w, h in ((-20, 130, 330), (110, 100, 470), (210, 140, 380), (350, 90, 560), (440, 150, 420), (590, 110, 640), (700, 140, 360), (840, 100, 500), (940, 160, 400)):
        A.poly([(x, 1830), (x + w, 1830), (x + w, 1830 - h), (x, 1830 - h)], H_("#262b55"))
        for wy in range(int(1830 - h) + 40, 1800, 60):
            for wx in range(x + 18, x + w - 20, 34):
                if rnd.random() < .55: c.rectangle(wx, wy, 16, 24); c.set_source_rgba(1, .85, .45, .85); c.fill()
    c.set_source_rgb(*H_("#15172e")); c.rectangle(-60, 1830, 1200, 100); c.fill()


def s_kitchen(c, t):
    loc(c, "kitchen", t)
    land = T("rips") + .25
    if t > land:
        k = cl((t - land) / .2); cracks(c, 470, 1860, k, seed=9, n=8, L=360)
        hole(c, 470, 1865, .55 * k if t < T("punches") else .55 + .45 * cl((t - T("punches")) / .2))


def s_section(c, t):
    grad(c, 0, 420, "#e8d7b8", "#d9c39c")                                                  # the kitchen, cut away
    A = A_(c, 8, OL); A.poly([(700, 60), (1000, 60), (1000, 420), (700, 420)], H_("#f4f4f4")); A.poly([(720, 90), (980, 90), (980, 200), (720, 200)], H_("#dfe6ea"))
    act(c, "man", HERO, 330, 420, .42, t, "shocked", POSE["POINT_R"], 3, face="right", shadow_w=False)
    c.set_source_rgb(*H_("#8a5a33")); c.rectangle(-60, 420, 1200, 50); c.fill()
    grad(c, 470, 780, "#8a5a33", "#6e4526")                                                 # ground
    rnd = random.Random(5)
    for i in range(18): A_(c, 4, OL).ell(rnd.uniform(-40, 1120), rnd.uniform(500, 760), rnd.uniform(14, 34), rnd.uniform(10, 22), H_("#a57b52"))
    for x in (150, 880):
        c.move_to(x, 470); c.curve_to(x + 40, 560, x - 30, 640, x + 20, 740); c.set_source_rgb(*H_("#4a2f1a")); c.set_line_width(8); c.stroke()
    A.poly([(-60, 600), (360, 600), (360, 640), (-60, 640)], H_("#8d939e"))                 # a pipe
    for k, (y0, y1, col) in enumerate(((780, 900, "#9aa0aa"), (900, 1010, "#7d838e"), (1010, 1150, "#8d939e"))):
        c.set_source_rgb(*H_(col)); c.rectangle(-60, y0, 1200, y1 - y0); c.fill()
        c.move_to(-60, y1); c.curve_to(300, y1 - 20, 700, y1 + 20, 1140, y1); c.set_source_rgba(0, 0, 0, .2); c.set_line_width(6); c.stroke()
    c.save(); c.translate(200, 960); c.set_source_rgb(*H_("#5d626c")); c.set_line_width(7)       # fossil
    for i in range(40): a = i * .35; rr = 4 + i * 1.6; c.line_to(math.cos(a) * rr, math.sin(a) * rr)
    c.stroke(); c.restore()
    grad(c, 1150, 1600, "#d9582b", "#b8321e")                                               # mantle
    for i in range(5):
        y = 1200 + i * 85 + 10 * math.sin(t + i); c.move_to(-60, y); c.curve_to(300, y - 40, 700, y + 40, 1140, y); c.set_source_rgba(1, .7, .3, .35); c.set_line_width(12); c.stroke()
    g = cairo.RadialGradient(540, 1920, 50, 540, 1920, 520); g.add_color_stop_rgb(0, 1, 1, .85); g.add_color_stop_rgb(1, 1, .72, .2)
    c.set_source(g); c.rectangle(-60, 1600, 1200, 330); c.fill()                             # core
    for txt, y, col in (("GROUND", 700, "#f4e3c6"), ("ROCK", 1090, "#f4f4f4"), ("MANTLE", 1540, "#ffe0b0"), ("CORE", 1880, "#7a3a10")):
        outline_text(c, txt, 410, y, 46, col, 0)
    cy = cube_y(t)
    c.move_to(540, 440); c.line_to(540, cy); c.set_source_rgba(.75, .9, 1, .55); c.set_line_width(26); c.stroke()
    hole(c, 540, 445, 1.0, 90)
    NT.cube(c, 540, cy, .8, t * 3)
    if t > T("center") - .2:
        k = cl((t - T("center") + .2) / .5); c.arc(540, 1760, 40 + 200 * k, 0, 6.3); c.set_source_rgba(1, 1, 1, .6 * (1 - k)); c.set_line_width(10); c.stroke()


def cube_y(t):
    ks = [(T("punches") + .2, 380), (T("floor") + .1, 470), (T("ground") + .1, 640), (T("rock") + .2, 960), (T("falling"), 1300), (T("center"), 1720), (T("Earth"), 1760)]
    if t <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if a <= t < b: return p + (q - p) * (t - a) / (b - a)
    return ks[-1][1]


def s_earth(c, t):
    grad(c, 0, 1920, "#04051a", "#15123a"); starfield(c, t, 120, 17)
    x, y, R = 540, 1000, 440
    A = A_(c, 9, OL); A.ell(x, y, R, R, H_("#2f7fd1"))
    rnd = random.Random(3)
    for i in range(7):
        a = rnd.uniform(math.pi * .5, math.pi * 2); d = rnd.uniform(80, 340)
        if math.pi * 1.5 < a < math.pi * 2: continue
        A.ell(x + math.cos(a) * d, y + math.sin(a) * d, rnd.uniform(60, 120), rnd.uniform(40, 80), H_("#56b05a"))
    for rr, col in ((R - 4, "#8d939e"), (R * .86, "#d9582b"), (R * .55, "#f29a2e"), (R * .3, "#ffe27a")):   # cut-away wedge: crust, mantle, outer + inner core
        c.move_to(x, y); c.arc(x, y, rr, -math.pi / 2, 0); c.close_path(); c.set_source_rgb(*H_(col)); c.fill()
    c.move_to(x, y - R); c.line_to(x, y); c.line_to(x + R, y); c.set_source_rgb(*OL); c.set_line_width(8); c.stroke()
    c.arc(x, y, R, 0, 6.3); c.set_source_rgb(*OL); c.set_line_width(9); c.stroke()
    NT.glow(c, x, y, 120, (.8, .95, 1), .9); NT.cube(c, x, y, .45, t * 3)


SETS = [s_lab, s_space, s_crush, s_city, s_kitchen, s_section, s_earth]
HAND = (470, FY - 540 * SC)            # where your cupped hands hold the cube (NERVOUS pose)


def actors(c, t, i):
    if i == 0:
        act(c, "man", SCI1, 150, FY, SC, t, "shocked", HANDS, 41, face="right")
        act(c, "mom", SCI2, 930, FY, SC, t, "scared", CHEEKS, 46, face="left")
    elif i == 4:
        give, got = T("hands"), T("one") + .1
        strain = t > T("You") - .1; rip = T("rips") - .05
        exp = "happy" if t < T("somehow") else ("shocked" if t < T("You") - .1 else "scared")
        if t < rip:
            pose = dict(NERV, legs="crouch") if strain else (NERV if t > got - .3 else IDLE)
        else:
            pose = dict(L=(35, 120, True), R=(20, 10, False))
            exp = "shocked"
        dip = 40 * math.sin(t * 30) if strain and t < rip else 0
        act(c, "man", HERO, 380 + dip * .2, FY, SC, t, exp, pose, 3, face="right")
        gone = T("rips") + .3
        sx = 800 - 80 * ease((t - T("punches") - .3) / .6) if t > T("punches") else 800
        if t < T("punches") + 1.5: act(c, "man", SCI1, sx, FY, SC, t, "smug" if t < T("You") else "shocked", OFFER if t < got else IDLE, 41, face="left")
        if t < gone:
            e = ease((t - give) / (got - give))
            hx, hy = 640 + (HAND[0] - 640) * e, 1330 + (HAND[1] + (120 if strain else 0) - 1330) * e
            if t > rip: hy = HAND[1] + 120 + (1850 - HAND[1] - 120) * ease((t - rip) / .3)
            NT.cube(c, hx, hy, .55 + .15 * math.sin(t * 9) * (t > T("somehow")), t * 3)
        elif t < T("punches") + .3:
            NT.cube(c, 470, 1830 + 60 * cl((t - T("punches")) / .3), .55, t * 3)
        if T("rips") + .2 < t < T("rips") + 1.4:                                           # cartoon smoke off your hand
            for k in range(4):
                u = ((t - T("rips")) * 1.2 + k * .25) % 1
                c.arc(HAND[0] - 20 + 14 * k, HAND[1] - 30 - 160 * u, 20 + 18 * u, 0, 6.3); c.set_source_rgba(.85, .85, .9, .7 * (1 - u)); c.fill()


class ShakeCam(F.Cam):
    def __call__(s, t):
        x, y, z = super().__call__(t)
        for t0, a in ((T("rips") + .25, 24), (T("punches"), 18)):
            if 0 < t - t0 < .45: k = 1 - (t - t0) / .45; x += a * k * math.sin((t - t0) * 60); y += a * k * math.cos((t - t0) * 47)
        return x, y, z


CY = lambda t: cube_y(t)
CAMK = [(0, SX(0, 540), 1000, 1.0), (.85, SX(0, 540), 1000, 1.05), (1.25, SX(0, 540), 640, 1.6), (T("tons") - .05, SX(0, 540), 650, 1.66),
        (T("tons") + .35, SX(0, 600), 1500, 2.2), (T("Its") - .05, SX(0, 600), 1500, 2.25),
        (T("Its") + .35, SX(1, 540), 960, 1.1), (T("A", 2) - .05, SX(1, 540), 960, 1.4),
        (T("A", 2) + .35, SX(2, 540), 960, 1.0), (T("crushed") - .05, SX(2, 540), 960, 1.04), (T("that") + .25, SX(2, 540), 960, 1.9), (T("more") + .2, SX(2, 540), 960, 1.9),
        (T("more") + .55, SX(3, 540), 960, 1.0), (T("fits") - .05, SX(3, 540), 960, 1.03), (T("ball") + .4, SX(3, 540), 1060, 1.18), (T("Now") - .05, SX(3, 540), 1070, 1.22),
        (T("Now") + .35, SX(4, 580), 1250, 1.1), (T("hands") - .05, SX(4, 580), 1250, 1.13), (T("one") + .3, SX(4, 540), 1300, 1.35), (T("somehow") - .05, SX(4, 540), 1300, 1.38),
        (T("somehow") + .35, SX(4, 470), 1330, 2.0), (T("You") - .05, SX(4, 470), 1340, 2.05),
        (T("You") + .3, SX(4, 500), 1260, 1.3), (T("rips") - .05, SX(4, 500), 1260, 1.33), (T("rips") + .4, SX(4, 480), 1450, 1.45), (T("punches") - .05, SX(4, 480), 1500, 1.5),
        (T("punches") + .3, SX(4, 470), 1700, 1.9)]
for tt in (T("punches") + .65, T("floor") + .3, T("ground") + .2, T("rock") + .3, T("falling"), T("center"), T("Earth") + .2):
    CAMK.append((tt, SX(5, 540), cube_y(tt) + 60, 1.9))
CAMK += [(T("And") - .05, SX(5, 540), 1700, 1.95), (T("And") + .35, SX(6, 540), 1000, 2.4), (T("Forever") - .05, SX(6, 540), 1000, 2.0),
         (T("Forever") + .6, SX(6, 540), 980, 1.0), (END, SX(6, 540), 980, 1.04)]
CAM = ShakeCam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("NEUTRON STAR", T("neutron") - .05, T("A", 2) - .1, col="#8fd3ff"); tag("DEAD STAR", T("dead") - .05, T("crushed") - .05, col="#ff8a6b")
    tag("CITY-SIZED", T("size") - .1, T("Now") - .1); tag("STILL SQUISHED", T("stays") - .1, T("You") - .1)
    tag("6,371 KM DOWN", T("center") - .05, T("And") - .1, col="#ffffff"); tag("FOREVER", T("Forever") - .05, T("Would") - .1, col="#8fd3ff")
    if t > T("Would"):
        q = F.back(cl((t - T("Would")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WOULD YOU DARE", 0, -60, 100, "#ffffff", 14); outline_text(c, "TO TOUCH IT?", 0, 70, 120, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "ONE SUGAR CUBE", 0, -60, 100, "#ffffff", 14); outline_text(c, "= A BILLION TONS", 0, 70, 108, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/neutron2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("neutron"), T("size"), T("stays"), T("Forever")], dings=[T("Would")],
                              thuds=[T("tons"), T("rips") + .25, T("punches"), T("floor"), T("ground"), T("rock"), T("center")]))
    elif a[1] == "render": FILM.render("neutron2", "/home/claude/neutron2_v.mp4")
