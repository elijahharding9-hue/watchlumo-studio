"""Your phone is dirtier than a toilet seat. v5: the CAMERA is the star (owner, 22 Dec 2026): one continuous world, no cuts,
the camera flies through rooms (motion-blurred swipes) and lands on whoever is doing each line. The boy only opens, sits on
the toilet, and closes the loop. Everyone else: scientists, a cleaner, a teen, a mum, a bus rider, a full gym, a street crowd.
python3 phone5.py still t.. | render [ONLY=a,b]"""
import sys, os, math, random
sys.path.insert(0, "/home/claude/kit")
import phone4 as P4
from phone4 import *                                         # helpers, props, captions, WORDS, times
import numpy as np, cv2

# ======================================================== layout (camera flies left -> right)
BATH = (-200, 1250); HALL1 = (1250, 2050); LAB = (2050, 3800); REST = (3800, 5100); STREET1 = (5100, 6400); KIT = (6400, 7200)
BUS = (7200, 8000); GYM = (8000, 9300); HALL2 = (9300, 9800); LOO = (9800, 11100); STREET2 = (11100, 13100); HALL3 = (13100, 13500)
DXL = 13500 - LAB[0]; LAB2 = (LAB[0] + DXL, LAB[1] + DXL); DX = 15250 - BATH[0]; BATHB = (BATH[0] + DX, BATH[1] + DX)
TOILET1, JA = 300, 500; JE = JA + DX
MANX, TROLLEY, BENCHX, DISH_P, DISH_T, LABTOILET, WOMX = 2250, 2445, 2800, 2690, 2930, 3290, 3520
WCTOILET, CLEANX, TEENX = 4150, 4150 - 215, 4800
MUMX, COUNTER = 6700, 6880
SEATX = 7450
DROPX, MATX, RUNX, LIFTX = 8400, 8420, 8820, 99999
TOILET2, SINK2 = 10100, 10640
CROWD = [(11400, "mom", 31), (11700, "kid", 62), (12000, "mom", 44), (12300, "kid", 66)]
TEEN3X = 12620; POLEX = TEEN3X + 185
MHOLD = dict(L=(20, 10, False), R=(-20, 100, True))          # mum holding a phone (hand ~ x+162, fy-482)
MCOUNTER = dict(L=(20, 10, False), R=(15, 30, False))        # mum's hand at counter height (x+180, fy-324)
MANBENCH = dict(L=(20, 10, False), R=(60, -15, False))       # man's hand at bench height (approx x+175, fy-418)
THUMBUP = dict(L=(20, 10, False), R=(30, 180, False))
TEEN = random_casual("kid", 61, ME); TEEN2 = random_casual("kid", 72, ME); TEEN3 = random_casual("kid", 83, ME); DROPPER = random_casual("kid", 91, ME)
MUMK = random_casual("mom", 12, MUM); RUNNER = random_casual("mom", 25, MUM); LIFTER = guy(9)
CROWD_ST = {s: random_casual(k, s, ME if k == "kid" else MUM) for _, k, s in CROWD}

# ======================================================== sets
def hall(c, x0, x1, top="#e8dcc8", bot="#d9cbb3", floor="#a8865e", seed=1):
    room(c, x0, x1, top, bot, floor); ceiling(c, x0, x1, "#2a2440"); r = random.Random(seed); A = Art(c, 8, OLC)
    for x in range(int(x0) + 160, int(x1) - 100, 320):
        if r.random() < .5: A.poly([(x - 90, 1060), (x + 90, 1060), (x + 90, FY), (x - 90, FY)], H_(r.choice(("#c0392b", "#2a6fd6", "#35a36a"))), smooth=False); A.ell(x + 60, 1450, 12, 12, H_("#ffd23f"))
        else: P.picture(c, x, 1100, 1.0)
    divider(c, x0, top)
def lab(c, t, ox):
    x0, x1 = LAB[0] + ox, LAB[1] + ox
    room(c, x0, x1, "#f6f9fd", "#e1e9f2", "#d5dde6"); ceiling(c, x0, x1, "#24304a"); tiles(c, x0, x1, FY, FY + 600, "#aebccc", .6); divider(c, x0, "#f6f9fd")
    sign(c, BENCHX + ox, 1060, "LAB"); A = Art(c, 7, OLC)
    A.poly([(x1 - 150, 1040), (x1 - 30, 1240), (x1 - 270, 1240)], H_("#ffd23f"), smooth=False); text(c, "!", x1 - 150, 1225, 90, OLC)
    A.poly([(x0 + 60, 1180), (x0 + 300, 1180), (x0 + 300, 1200), (x0 + 60, 1200)], H_("#b07a45"), smooth=False)
    for i, col in enumerate(("#3fa7ff", "#ff5a9f", "#5fd35f")): flask(c, x0 + 100 + i * 80, 1180, .55, col)
    bench(c, BENCHX + ox, 1430, 600); microscope(c, BENCHX + ox + 230, 1430, .9)
    ty = FY - 418 + 34                                                                       # trolley top = where the man's hand is
    A.poly([(TROLLEY + ox - 110, ty), (TROLLEY + ox + 110, ty), (TROLLEY + ox + 110, ty + 22), (TROLLEY + ox - 110, ty + 22)], H_("#e9eef5"), smooth=False)
    A.limb([(TROLLEY + ox - 90, ty + 22), (TROLLEY + ox - 90, FY - 10)], 10, H_("#9aa0aa")); A.limb([(TROLLEY + ox + 90, ty + 22), (TROLLEY + ox + 90, FY - 10)], 10, H_("#9aa0aa"))
    toilet(c, LABTOILET + ox, FY, .8, 0)
TROLLEY_TOP = FY - 418 + 34
def restroom(c, t):
    x0, x1 = REST; room(c, x0, x1, "#dfe6ec", "#c9d3dc", "#b9c2cb"); tiles(c, x0, x1, 1000, FY, "#ffffff", .5); ceiling(c, x0, x1, "#2a3a4a"); divider(c, x0, "#e1e9f2")
    A = Art(c, 8, OLC)
    for sx in (x0 + 40, WCTOILET + 230):                                                     # stall partitions
        A.poly([(sx - 14, 1000), (sx + 14, 1000), (sx + 14, FY - 60), (sx - 14, FY - 60)], H_("#7a8aa0"), smooth=False)
    A.poly([(WCTOILET + 280, 1010), (WCTOILET + 520, 1010), (WCTOILET + 520, FY - 60), (WCTOILET + 280, FY - 60)], H_("#8fa0b6"), smooth=False)   # closed stall door
    sign(c, WCTOILET + 400, 1090, "WC", "#2a6fd6", "#ffffff", 150)
    A.shape(lambda q: rrect(q, x1 - 230, 1160, x1 - 110, 1300, 18), H_("#e9eef5")); A.ell(x1 - 170, 1290, 30, 10, H_("#555a66"))     # hand dryer
    toilet(c, WCTOILET, FY, .95, 1.0 if T_CLEANS - .3 < t < 15.8 else 0)
def street(c, x0, x1, t, day_cycle=False):
    night = math.sin(math.pi * cl((t - 34.6) / 2.2)) if day_cycle else 0
    top = (0.49 - .42 * night, 0.77 - .65 * night, 0.93 - .55 * night); hx_ = lambda q: '#%02x%02x%02x' % tuple(int(max(0, min(1, v)) * 255) for v in q)
    c.set_source(lin(-200, FY, (0, hx_(top)), (1, hx_((0.87 - .6 * night, 0.95 - .7 * night, 0.98 - .5 * night))))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    if day_cycle:
        u = cl((t - 34.6) / 2.2); A = Art(c, 6, OLC); sx = x0 + 300 + (x1 - x0 - 600) * u; sy = 820 - 200 * math.sin(math.pi * u)
        if night < .5: A.ell(sx, sy, 60, 60, H_("#ffd23f"))
        else: A.ell(sx, sy, 50, 50, H_("#f3f1d8")); A.ell(sx + 24, sy - 16, 44, 44, top, ol=False)
    names = ("CAFE", "SHOP", "PIZZA", "BOOKS", "GYM", "BANK")
    for i, x in enumerate(range(int(x0) + 260, int(x1), 520)): P.shop_front(c, x, FY - 60, 1.5, names[(i + int(x0) // 500) % 6], ("#2bb5a5", "#e2734a", "#7b5cff", "#35a36a")[i % 4])
    c.set_source_rgb(*H_("#bdb7ab")); c.rectangle(x0, FY - 60, x1 - x0, 1000); c.fill(); c.set_source_rgb(*H_("#9a948a")); c.rectangle(x0, FY + 140, x1 - x0, 30); c.fill()
    if night > .3:
        c.set_source_rgba(1, .9, .5, .35 * night)
        for x in range(int(x0) + 260, int(x1), 520): c.rectangle(x - 120, FY - 400, 240, 200); c.fill()
def kitchen(c, t):
    x0, x1 = KIT; room(c, x0, x1, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, x0, x1); P.window(c, x0 + 220, 900, 1.0)
    P.kitchen_unit(c, COUNTER, FY, 1.6, "#2bb5a5", width=440, hob=False, sink=False); P.wall_clock(c, x1 - 120, 1000, 1.0, 8, 5); P.fridge(c, x0 + 150, FY, 1.5); divider(c, x0, "#bdb7ab")
    rr = random.Random(9); A = Art(c, 4, OLC)
    for i in range(7): A.ell(COUNTER - 160 + rr.uniform(0, 320), FY - 326 + rr.uniform(-3, 3), 6, 3, H_("#a0642e"))
def bus(c, t):
    x0, x1 = BUS; P4.outside_(c, x0 - 40, x1 + 40); A = Art(c, 10, OLC)
    A.shape(lambda q: rrect(q, x0 + 10, 800, x1 - 10, FY - 30, 70), H_("#d8232f")); A.shape(lambda q: rrect(q, x0 + 50, 870, x1 - 50, FY - 60, 30), H_("#f0e6d6"))
    c.save(); c.rectangle(x0 + 70, 930, x1 - x0 - 140, 290); c.clip(); c.set_source(lin(930, 1220, (0, "#8fd0ff"), (1, "#dff1fb"))); c.paint()
    for i in range(6): tx = x0 + ((i * 220 - t * 600) % (x1 - x0 + 300)) - 150; P.tree(c, tx, 1290, .4)
    c.restore()
    for k in range(5): wx = x0 + 70 + k * (x1 - x0 - 140) / 4; A.poly([(wx - 10, 930), (wx + 10, 930), (wx + 10, 1220), (wx - 10, 1220)], H_("#d8232f"), smooth=False)
    A.poly([(x0 + 70, 1215), (x1 - 70, 1215), (x1 - 70, 1240), (x0 + 70, 1240)], H_("#d8232f"), smooth=False); A.limb([(x0 + 60, 905), (x1 - 60, 905)], 10, H_("#ffd23f"))
    for hx in range(int(x0) + 120, int(x1) - 60, 130): A.limb([(hx, 905), (hx, 960)], 5, H_("#555a66")); A.ell(hx, 975, 16, 20, H_("#ffd23f"))
    A.shape(lambda q: rrect(q, x1 - 190, 960, x1 - 70, FY - 70, 10), H_("#9fd6ff")); A.limb([(x1 - 130, 960), (x1 - 130, FY - 70)], 8, H_("#555a66"))
    A.shape(lambda q: rrect(q, (x0 + x1) / 2 - 170, 812, (x0 + x1) / 2 + 170, 862, 10), H_("#1d1b33")); text(c, "BUS  22", (x0 + x1) / 2, 852, 40, H_("#ffb43f"))
    for sx in (SEATX, SEATX + 220, SEATX + 440):
        A.shape(lambda q: rrect(q, sx - 100, 1300, sx + 100, FY - 220, 24), H_("#2a6fd6")); A.shape(lambda q: rrect(q, sx - 110, FY - 250, sx + 110, FY - 190, 16), H_("#3a7fe6"))
        A.limb([(sx - 70, FY - 190), (sx - 70, FY - 70)], 14, H_("#555a66")); A.limb([(sx + 70, FY - 190), (sx + 70, FY - 70)], 14, H_("#555a66"))
    for wx in (x0 + 160, x1 - 160): A.ell(wx, FY - 10, 80, 80, H_("#1d1b33")); A.ell(wx, FY - 10, 34, 34, H_("#b9c2cb"))
def gym(c, t):
    x0, x1 = GYM; room(c, x0, x1, "#e8eef5", "#cfd9e4", "#6a6f7a"); ceiling(c, x0, x1, "#1c1e2c"); A = Art(c, 8, OLC)
    A.poly([(x0 + 60, 980), (x1 - 60, 980), (x1 - 60, 1090), (x0 + 60, 1090)], H_("#cde7ff"), smooth=False); sign(c, (x0 + x1) / 2, 1190, "GYM", "#ffd23f", "#1d1b33", 240)
    A.poly([(MATX - 200, FY + 6), (MATX + 200, FY + 6), (MATX + 230, FY + 56), (MATX - 230, FY + 56)], H_("#35a36a"), smooth=False)
    # treadmill
    A.poly([(RUNX - 190, FY - 50), (RUNX + 190, FY - 50), (RUNX + 210, FY), (RUNX - 210, FY)], H_("#2f3a4f"), smooth=False)
    c.set_source_rgb(*H_("#555a66")); c.set_line_width(4)
    for k in range(8): xx = RUNX - 180 + ((k * 48 - t * 400) % 384); c.move_to(xx, FY - 46); c.line_to(xx, FY - 4); c.stroke()
    A.limb([(RUNX + 170, FY - 50), (RUNX + 210, FY - 520)], 16, H_("#9aa0aa")); A.shape(lambda q: rrect(q, RUNX + 150, FY - 600, RUNX + 280, FY - 510, 12), H_("#2f3a4f"))
    rx = x1 - 70; A.limb([(rx - 50, 1450), (rx - 50, FY)], 12, H_("#555a66"))
    for yy in (1500, 1660): A.limb([(rx - 60, yy), (rx + 40, yy)], 10, H_("#9aa0aa")); A.ell(rx - 62, yy, 16, 26, H_("#e23b3b")); A.ell(rx + 42, yy, 16, 26, H_("#e23b3b"))
    divider(c, x0, "#d8232f")
def loo(c, t):
    x0, x1 = LOO; room(c, x0, x1, "#e3d4f7", "#cdb8f0", "#e9e4da"); tiles(c, x0, x1, 1000, FY, "#ffffff", .45); ceiling(c, x0, x1, "#2a2440"); divider(c, x0, "#e8dcc8")
    P.mirror(c, SINK2, 880, 1.1); P.plant(c, x0 + 100, FY, 1.1); roll(c, TOILET2 + 200, 1450)
    A = Art(c, 7, OLC); A.poly([(SINK2 + 140, FY - 600), (SINK2 + 330, FY - 600), (SINK2 + 330, FY - 586), (SINK2 + 140, FY - 586)], H_("#cfe8f7"), smooth=False)
    A.limb([(SINK2 + 160, FY - 586), (SINK2 + 160, FY - 560)], 6, H_("#9aa0aa")); A.limb([(SINK2 + 310, FY - 586), (SINK2 + 310, FY - 560)], 6, H_("#9aa0aa"))
    toilet(c, TOILET2, FY, .55, 0, tank_w=240, tank_top=900); sink(c, SINK2, FY, .69, 0, t)
def pole(c, x, t, splats=0):
    A = Art(c, 8, OLC); A.limb([(x, 1000), (x, FY - 40)], 22, H_("#555a66")); A.shape(lambda q: rrect(q, x - 40, 1340, x + 40, 1460, 12), H_("#ffd23f"))
    A.ell(x, 1400, 18, 18, H_("#e23b3b")); A.shape(lambda q: rrect(q, x - 34, 1080, x + 34, 1200, 10), H_("#1d1b33")); A.ell(x, 1140, 18, 26, H_("#35a36a") if (t * 1.5) % 2 < 1 else H_("#e23b3b"))
    for i in range(splats): germ(c, x - 18 + i * 18, 1398 + (i % 2) * 14, .2, t, GCOL[i], "evil", 140 + i)
def world(c, t, v):
    lo, hi = v.x - W / v.z - 100, v.x + W / v.z + 100
    def vis(r): return r[1] > lo and r[0] < hi
    if vis(BATH): P4.bath(c, t, 1.0)
    if vis(BATHB): c.save(); c.translate(DX, 0); P4.bath(c, t, 1.0); c.restore()
    if vis(HALL1): hall(c, *HALL1, seed=1)
    if vis(LAB): lab(c, t, 0)
    if vis(REST): restroom(c, t)
    if vis(STREET1): street(c, *STREET1, t)
    if vis(KIT): kitchen(c, t)
    if vis(BUS): bus(c, t)
    if vis(GYM): gym(c, t)
    if vis(HALL2): hall(c, *HALL2, "#dfe6ec", "#c9d3dc", "#8a6a4a", seed=4)
    if vis(LOO): loo(c, t)
    if vis(STREET2): street(c, *STREET2, t, True); pole(c, POLEX, t, 3 if t > 39.25 else 0)
    if vis(HALL3): hall(c, *HALL3, seed=7)
    if vis(LAB2): lab(c, t, DXL)

# ======================================================== camera: lands on each line, flies between
CAMK = [  # t, x, y, z
    (0, 560, 1213, 1.55), (0.5, 560, 1200, 1.85), (2.6, 560, 1200, 1.95), (3.2, 470, 1260, 1.2), (4.55, 470, 1260, 1.2),
    (5.25, 2400, 1320, 1.45), (6.3, 2400, 1320, 1.45), (6.8, 3420, 1400, 1.5), (7.5, 3420, 1400, 1.5), (8.1, 2810, 1330, 1.4), (10.7, 2810, 1330, 1.45),
    (11.35, 4180, 1260, 1.2), (13.6, 4260, 1260, 1.2), (14.1, 4830, 1290, 1.85), (15.4, 4830, 1290, 1.9),
    (17.2, 6800, 1330, 1.3), (18.5, 6810, 1330, 1.3), (19.0, 7660, 1360, 1.15), (19.75, 7660, 1360, 1.15), (20.15, 8600, 1330, 1.05), (21.0, 8620, 1330, 1.05),
    (21.9, 10130, 1230, 1.2), (23.0, 10130, 1230, 1.2), (23.6, 10190, 1370, 2.3), (24.3, 10190, 1370, 2.3), (24.9, 10130, 1150, 1.2), (27.6, 10130, 1160, 1.3),
    (28.4, 10550, 1280, 1.3), (29.5, 10590, 1290, 1.35), (30.0, 10650, 1300, 1.6), (30.9, 10650, 1300, 1.6), (31.5, 10560, 1260, 1.3),
    (32.4, 11850, 1250, 1.05), (36.4, 11850, 1250, 1.1), (37.1, TEEN3X + 80, 1320, 2.3), (38.5, TEEN3X + 80, 1320, 2.3), (39.0, TEEN3X + 120, 1360, 1.6), (40.1, TEEN3X + 120, 1360, 1.6),
    (40.85, BENCHX + DXL - 170, 1300, 1.25), (43.5, BENCHX + DXL - 170, 1300, 1.3), (44.1, TROLLEY + DXL - 60, 1380, 1.7), (45.6, TROLLEY + DXL - 60, 1380, 1.7),
    (46.6, JE + 60, 1213, 1.35), (47.6, JE + 60, 1213, 1.4), (END - .35, JE + 60, 1213, 1.55), (END, JE + 60, 1213, 1.55)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 3 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(1.0, z), 0)
CAM = Cam()

# ======================================================== people
def phone_in(c, t, kind, st, x, fy, pose, n, sc=1.0, sit=False, thumb=False, mood="evil", sleepy=0, override=None, gs=.62):
    """a person's phone: in their hand (or overridden position), germs, thumb"""
    pz = dict(pose, legs="sit") if sit else pose
    hp = hand(kind, st, pz, fy, sc, x)["R"]
    if override: px, py, rot = override
    else: px, py, rot = hp[0] - 4 * sc, hp[1] - 62 * sc, 0.0
    phone(c, px, py, PS * sc, rot, t)
    germs_on(c, px, py, PS * sc, rot, n, t, mood, None, sleepy, gs=gs)
    A = Art(c, 6, OLC); sk = st["skin"]
    if not override:
        if thumb:
            sw = 26 * math.sin(t * 14 + x); A.ell(hp[0] + 4, hp[1] - 4, 28 * sc, 30 * sc, sk); A.limb([(hp[0] + 22 * sc, hp[1] - 18 * sc), (px + 2 + sw * sc, py + 30 * sc)], 20 * sc, sk)
        else: A.ell(hp[0] + 2, hp[1] - 8, 26 * sc, 30 * sc, sk)
    return px, py, hp
def lerp3(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
def place_k(t, a, b, d=.25): return ease(min(cl((t - a) / d), cl((b - t) / d)))
def people(c, t, v):
    fy = FY + 20; vx = v.x
    # ---------------- boy: hook (bathroom A)
    if vx < 1400:
        call = t < 2.75; exp = "shocked" if call else "scared"; pose = HOLD if call else AWAY
        shk = 2.6 if call else (2.0 if 2.8 < t < 3.6 else 0)
        A_(c, "kid", ME, JA, fy, 1.0, t, exp, pose, 1, jump=110 if 2.85 < t < 3.4 else 0, shake=shk)
        boy_phone(c, t, JA, fy, call, pose, 9 if t < 4.6 else 6, shk, jump=2.85 < t < 3.4)
        if 2.75 < t < 4.55:
            hp = hand("kid", ME, AWAY, fy, 1.0, JA)["R"]; px, py = hp[0] - 4, hp[1] - 62
            k = cl((t - 2.8) / .25); germ(c, TOILET1, FY - 372, .34 * k, t, GCOL[0], "evil", 5)
            tag(c, "x1", TOILET1, FY - 470, 60, cl((t - 2.85) / .25), "#ffffff", "#2a6fd6"); tag(c, "x10", px + 100, py - 110, 60, cl((t - 3.05) / .25), "#ffffff", "#c0392b")
    # ---------------- lab: swab a phone, swab a toilet seat, the dishes
    if 1300 < vx < 4000:
        sw1 = 5.1 < t < 6.6; sh = T_TEN2 + .2 < t < 11.4
        mp = dict(L=(20, 10, False), R=(q6(60 + 6 * math.sin(t * 9), 1), -15, False)) if sw1 else (dict(L=(40, 100, False), R=(40, 100, False)) if sh else P0)
        A_(c, "man", SCI1, MANX, fy, 1.0, t, "unsure" if sw1 else ("shocked" if sh else "idle"), mp, 3)
        px, py = TROLLEY + 20, TROLLEY_TOP - LIE; phone(c, px, py, PS, 1.57, t); germs_on(c, px, py, PS, 1.57, 7, t)
        if sw1:
            h = hand("man", SCI1, mp, fy, 1.0, MANX)["R"]; tx, ty = px - 30 + 40 * math.sin(t * 10), py - 10
            A = Art(c, 5, OLC); A.limb([h, (tx, ty)], 10, (1, 1, 1)); A.ell(tx, ty, 17, 24, (1, 1, 1))
        sw2 = 6.4 < t < 7.6; pt = 8.0 < t < T_TEN2 + .1; ws = T_TEN2 + .1 < t < 11.4
        wp = dict(L=(q6(-10 + 6 * math.sin(t * 9), 1), 20, True), R=(20, 10, False)) if sw2 else (dict(L=(20, 10, False), R=(70, 60, False)) if pt else (CHEER if ws else P0))
        A_(c, "mom", SCI2, WOMX, fy, .98, t, "unsure" if sw2 else ("shocked" if ws else "idle"), wp, 4, jump=90 if T_TEN2 + .1 < t < T_TEN2 + .6 else 0)
        if sw2:
            h = hand("mom", SCI2, wp, fy, .98, WOMX)["L"]; tx, ty = LABTOILET + 90 + 40 * math.sin(t * 9), FY - 285
            A = Art(c, 5, OLC); A.limb([h, (tx, ty)], 10, (1, 1, 1)); A.ell(tx, ty, 17, 24, (1, 1, 1))
        kd = (t - 7.6) / .3; grow = cl((t - 7.8) / 1.9)
        petri(c, DISH_T, 1400, 1.0, 1, t, kd, "TOILET"); petri(c, DISH_P, 1400, 1.0, 2 + int(14 * grow), t, kd, "PHONE", int(12 * cl((t - 9.0) / .9)))
        if T_TEN2 + .2 < t < 10.8:
            k = cl((t - T_TEN2 - .25) / .25); tag(c, "10x MORE", DISH_P, 1205, 66, k, "#ffffff", "#c0392b")
            if k > .5: A = Art(c, 6, OLC); A.poly([(DISH_P - 26, 1250), (DISH_P + 26, 1250), (DISH_P, 1290)], H_("#c0392b"), smooth=False)
    # ---------------- public restroom: cleaner scrubs the toilet; a teen's phone nobody cleans
    if 3600 < vx < 5400:
        sc_ = SCRUB(q6(t, 15)); A_(c, "mom", CLEANER, CLEANX, fy - 50, .92, t, "happy", sc_, 6)
        h = hand("mom", CLEANER, sc_, fy - 50, .92, CLEANX)["R"]; A = Art(c, 6, OLC)
        A.shape(lambda q: rrect(q, h[0] - 38, h[1] - 24, h[0] + 42, h[1] + 24, 10), H_("#ffd23f")); A.shape(lambda q: rrect(q, h[0] - 38, h[1] + 8, h[0] + 42, h[1] + 24, 6), H_("#35a36a"))
        bubbles_at(c, h[0] + 30, h[1], t, 5, 40); sparkles(c, WCTOILET + 40, FY - 400, t, 6, 180, 1.0, 3)
        rec = 14.55 < t < 15.6; tp = AWAY if rec else HOLD
        A_(c, "kid", TEEN, TEENX, fy, 1.0, t, "scared" if rec else ("unsure" if t > T_NOBODY else "happy"), tp, 61, shake=2 if rec else 0)
        n = 6 + int(4 * cl((t - 14.0) / .7)); px, py, hp = phone_in(c, t, "kid", TEEN, TEENX, fy, tp, n, thumb=not rec)
        stink(c, px + 30, py - 110, t, 1.0 if n > 7 else 0)
    # ---------------- kitchen: mum puts her phone down on the counter
    if 6000 < vx < 7600:
        pd = 17.45 < t < 18.6; mp_ = MCOUNTER if pd else MHOLD
        A_(c, "mom", MUMK, MUMX, fy, 1.0, t, "happy", mp_, 12)
        k = place_k(t, 17.45, 18.6); ov = None
        if k > 0:
            hp0 = hand("mom", MUMK, MHOLD, fy, 1.0, MUMX)["R"]; ov = lerp3((hp0[0] - 4, hp0[1] - 62, 0), (COUNTER, FY - 320 - LIE, 1.57), k)
        n = 6 + (2 if t > 17.9 else 0); phone_in(c, t, "mom", MUMK, MUMX, fy, mp_, n, override=ov, thumb=not pd)
        crumbs_hop(c, t, COUNTER, FY - 340, 17.7)
    # ---------------- bus: a rider leaves the phone on the seat
    if 6800 < vx < 8400:
        sfy = FY - 70; pd = 18.85 < t < 19.95
        A_(c, "kid", TEEN2, SEATX, sfy, 1.0, t, "happy", dict(REACH if pd else HOLD, legs="sit"), 72, hop=int(5 * abs(math.sin(t * 2.6))))
        k = place_k(t, 18.85, 19.95); ov = None
        if k > 0:
            hp0 = hand("kid", TEEN2, dict(HOLD, legs="sit"), sfy, 1.0, SEATX)["R"]; ov = lerp3((hp0[0] - 4, hp0[1] - 62, 0), (SEATX + 220, FY - 250 - LIE, 1.57), k)
        phone_in(c, t, "kid", TEEN2, SEATX, sfy, REACH if pd else HOLD, 6 + (2 if t > 19.3 else 0), sit=True, override=ov, thumb=not pd)
        crumbs_hop(c, t, SEATX + 220, FY - 270, 19.15, col=1)
    # ---------------- gym: someone drops their phone on the floor; a runner; a lifter
    if 7600 < vx < 9700:
        rx = RUNX; c.save(); SD.draw(c, "woman", dict(RUNNER, c_ear=True), rx, t * 1.2, "run", "happy", FY - 50); c.restore()
        lift = .5 + .5 * math.sin(t * 4); lp = dict(L=(70 + 50 * lift, 120 + 50 * lift, False), R=(70 + 50 * lift, 120 + 50 * lift, False))
        lp = dict(L=(q6(lp["L"][0], .2), q6(lp["L"][1], .2), False), R=(q6(lp["R"][0], .2), q6(lp["R"][1], .2), False))
        hh = {"L": None, "R": None}; A = Art(c, 8, OLC)
        if hh["L"] and hh["R"]:
            A.limb([(hh["L"][0] - 70, hh["L"][1]), (hh["R"][0] + 70, hh["R"][1])], 12, H_("#9aa0aa"))
            for e in (hh["L"][0] - 70, hh["R"][0] + 70): A.ell(e, hh["L"][1], 22, 60, H_("#1d1b33"))
        pd = 19.9 < t < 21.5; dp = dict(REACH, legs="crouch") if pd else HOLD
        A_(c, "kid", DROPPER, DROPX, fy, 1.0, t, "happy", dp, 91)
        k = place_k(t, 19.9, 21.6, .2); ov = None
        if k > 0:
            hp0 = hand("kid", DROPPER, HOLD, fy, 1.0, DROPX)["R"]; ov = lerp3((hp0[0] - 4, hp0[1] - 62, 0), (DROPX + 40, FY + 6 - LIE, 1.57), k)
        phone_in(c, t, "kid", DROPPER, DROPX, fy, dp, 6 + (2 if t > 20.35 else 0), override=ov)
        crumbs_hop(c, t, DROPX + 40, FY - 14, 20.1, col=2)
    # ---------------- the loo: the boy scrolls on the toilet, washes, grabs it back
    if 9400 < vx < 11300: boy_loo(c, t, fy)
    # ---------------- street: everyone touching their phones; a teen presses the crossing button
    if 10800 < vx < 13300:
        for i, (cx_, k_, s_) in enumerate(CROWD):
            st_ = CROWD_ST[s_]; pose_ = MHOLD if k_ == "mom" else HOLD
            A_(c, k_, st_, cx_, fy, 1.0, t, "happy" if (t + i) % 3 < 2 else "unsure", pose_, s_)
            px, py, hp = phone_in(c, t, k_, st_, cx_, fy, pose_, 5, thumb=True)
            if 33.0 < t < 37.0:
                u = (t * 2 + i * .3) % 1; c.select_font_face("Poppins", 0, 1); c.set_font_size(40); c.set_source_rgba(1, .85, .2, 1 - u); c.move_to(px + 60, py - 60 - 110 * u); c.show_text("+1")
        press = 38.8 < t < 40.6; tp = AWAY if press else HOLD
        A_(c, "kid", TEEN3, TEEN3X, fy, 1.0, t, "scared" if 37.0 < t < 38.8 else "happy", tp, 83)
        px, py, hp = phone_in(c, t, "kid", TEEN3, TEEN3X, fy, tp, 7, thumb=not press and t < 38.8)
        if 37.1 < t < 38.8:
            for i in range(5):
                u = ease(cl((t - 37.25 - i * .25) / .4)); gx = px - 30 + i * 15; gy = py - 40 + i * 12
                germ(c, gx + (hp[0] - 4 + (i % 3) * 16 - gx) * u, gy + (hp[1] - 52 + (i // 3) * 26 - gy) * u - 80 * math.sin(math.pi * u), .42, t, GCOL[i % 5], "evil", 80 + i)
        if 38.6 < t < 39.4:
            for i in range(3):
                u = ease(cl((t - 38.9 - i * .12) / .3)); germ(c, hp[0] + (POLEX - 18 + i * 18 - hp[0]) * u, hp[1] - 40 + (1398 - hp[1] + 40) * u, .3 - .1 * u, t, GCOL[i], "evil", 140 + i)
    # ---------------- lab again: thumbs up, germs nap, then a quick wipe
    if 12900 < vx < 15400:
        wipe = T_WIPE - .1 < t < T_WIPE + 1.1; up = T_SCI2 - .1 < t < T_WIPE - .2
        mp = dict(L=(20, 10, False), R=(q6(60 + 6 * math.sin(t * 14), 1), -15, False)) if wipe else (THUMBUP if up else P0)
        A_(c, "man", SCI1, MANX + DXL, fy, 1.0, t, "happy", mp, 3)
        px, py = TROLLEY + DXL + 20, TROLLEY_TOP - LIE; phone(c, px, py, PS, 1.57, t)
        n = 7 if t < T_WIPE else int(7 * (1 - cl((t - T_WIPE) / .8)))
        germs_on(c, px, py, PS, 1.57, n, t, "evil", None, int(7 * cl((t - T_SCI2) / 1.0)) if t > T_SCI2 else 0)
        if T_SCI2 < t < T_WIPE: zz(c, px + 40, py - 70, t)
        A_(c, "mom", SCI2, WOMX + DXL, fy, .98, t, "happy", dict(L=(20, 10, False), R=(70, 60, False)) if 40.5 < t < 43.5 else P0, 4)
        petri(c, DISH_T + DXL, 1400, 1.0, 1, t, 1.0, "TOILET"); petri(c, DISH_P + DXL, 1400, 1.0, 10, t, 1.0, "PHONE")
        if 42.2 < t < 46: tag(c, "MOSTLY HARMLESS", BENCHX + DXL, 1200, 52, cl((t - 42.3) / .25), "#ffffff", "#35a36a")
        if wipe:
            h = hand("man", SCI1, mp, fy, 1.0, MANX + DXL)["R"]; A = Art(c, 6, OLC)
            A.shape(lambda q: rrect(q, h[0] - 58, h[1] - 34, h[0] + 58, h[1] + 30, 14), (1, 1, 1)); c.set_source_rgba(.55, .8, 1, .9); c.set_line_width(5)
            for j in range(3): c.move_to(h[0] - 46, h[1] - 18 + j * 16); c.line_to(h[0] + 46, h[1] - 18 + j * 16); c.stroke()
            sparkles(c, px, py, t, 7, 130, .9, 8)
            for i in range(6):
                u = cl((t - T_WIPE - i * .1) / .5)
                if 0 < u < 1: germ(c, px + (i - 2.5) * 70 * u, py - 160 * math.sin(math.pi * u * .8) - 40 * u, .32 * (1 - .5 * u), t, GCOL[i % 5], "evil", 60 + i)
        if t > T_WIPE + 1.1: sparkles(c, px, py, t, 4, 90, .7, 11)
    # ---------------- the boy again, for the loop (bathroom B)
    if vx > 14800:
        call = t >= 47.45; shk = 2.6 if t > 47.5 else 0
        A_(c, "kid", ME, JE, fy, 1.0, t, "shocked" if call else "unsure", HOLD, 1, shake=shk)
        boy_phone(c, t, JE, fy, call, HOLD, 9, shk, k_call=ease(cl((t - 47.45) / .35)))
def crumbs_hop(c, t, x, y, t0, col=0):
    for i in range(2):
        u = ease(cl((t - t0) / .35))
        if u < 1: germ(c, x - 70 + i * 140 + (70 - i * 140) * u, y - 130 * math.sin(math.pi * u), .3, t, GCOL[i + 2 + col % 2], "evil", 50 + i + col)
    if t > t0 + .35: splat(c, x, y + 24, .9)
def boy_phone(c, t, x, fy, call, pose, n, shk, jump=False, k_call=1.0):
    hp = hand("kid", ME, pose, fy, 1.0, x)["R"]
    if jump: hp = (hp[0], hp[1] - 110 * math.sin(math.pi * (t - 2.85) / .55))
    px, py, rot = hp[0] - 4, hp[1] - 62, 0.0
    hh = hand("kid", ME, HOLD, fy, 1.0, x)["R"]
    k = k_call if call else (1 - ease(cl((t - 2.55) / .2)) if 2.55 < t < 2.75 else 0)
    if call and t < 2.55: k = 1.0
    if k > 0: px, py, rot = px + (hh[0] - 22 - px) * k, py + (hh[1] - 80 - py) * k, rot + (-.26 - rot) * k
    if shk: px += 3 * math.sin(t * 60)
    phone(c, px, py, PS, rot, t)
    germs_on(c, px, py, PS, rot, n, t, "evil", None, 0, right_only=k > .5, gs=.74 if k > .5 else .62)
    A = Art(c, 6, OLC); sk = ME["skin"]
    if k > .5:
        A.ell(hh[0] - 6, hh[1] - 14, 30, 34, sk); c.set_source_rgb(*OLC); c.set_line_width(4)
        for i in range(3): c.move_to(hh[0] - 30, hh[1] - 34 + i * 14); c.line_to(hh[0] - 10, hh[1] - 34 + i * 14); c.stroke()
        for i in range(3): germ(c, x + 56 + i * 4, fy - 520 + i * 26, .26, t, GCOL[i], "evil", 70 + i)
        for i in range(3):
            u = (t * .9 + i / 3) % 1; germ(c, px + 40 + i * 16, py + 60 + 260 * u * u, .24 * (1 - .4 * u), t, GCOL[i + 1], "evil", 110 + i)
    else:
        A.ell(hp[0] + 2, hp[1] - 8, 26, 30, sk); stink(c, px + 30, py - 110, t, 1.0)
def boy_loo(c, t, fy):
    if t < 27.85:                                                                            # sitting, scrolling
        sfy = FY - 20; hop = 25 if 26.0 < t < 26.4 else int(7 * abs(math.sin(t * 2.6)))
        exp = "unsure" if t < T_EIGHT else ("happy" if (t * 1.2) % 2 < 1.3 else "smug")
        A_(c, "kid", ME, TOILET2, sfy, 1.0, t, exp, dict(HOLD, legs="sit"), 1, hop=hop)
        px, py, hp = phone_in(c, t, "kid", ME, TOILET2, sfy, HOLD, 10, sit=True, thumb=True)
        c.set_source_rgba(.55, .85, 1, .18); c.arc(TOILET2, sfy + 125 - 560, 95, 0, 6.3); c.fill(); stink(c, px + 30, py - 110, t, 1.0)
        return
    x = lin_([(27.85, TOILET2), (28.4, SINK2 - 150)], t); vel = (lin_([(27.85, TOILET2), (28.4, SINK2 - 150)], t + .03) - x) / .03 if t < 28.4 else 0
    washing = 28.4 < t < T_PICK + .1; scared = t > WT("straight") - .05
    pose = dict(L=(20, 10, False), R=(q6(10 + 6 * math.sin(t * 16), 1), 150, False)) if washing else HOLD
    fyw = fy + 55 * cl((abs(vel) - 60) / 300)
    still = P4.walker(c, "kid", ME, x, fyw, 1.0, t, "scared" if scared else "happy", vel, pose, 1, shake=2.0 if 30.6 < t < 31.2 else 0)
    hp = hand("kid", ME, pose, fy, 1.0, x)["R"]
    if not still: px, py, rot = x + 88, fyw - 330, .1
    else: px, py, rot = hp[0] - 4, hp[1] - 62, 0.0
    k = min(cl((t - 27.95) / .3), cl((T_PICK + .5 - t) / .4)); px, py = px + (SINK2 + 235 - px) * ease(k), py + (FY - 600 - LIE - py) * ease(k); rot = 1.57 * ease(k)
    phone(c, px, py, PS, rot, t); germs_on(c, px, py, PS, rot, 10, t)
    A = Art(c, 6, OLC)
    if still and not washing and k < .5: A.ell(hp[0] + 2, hp[1] - 8, 26, 30, ME["skin"])
    if not still: A.ell(px - 8, py + 34, 24, 26, ME["skin"])
    if 28.45 < t < 29.25:
        c.set_source_rgba(.45, .75, 1, .9); c.set_line_width(14); c.move_to(SINK2 - 48, FY - 480); c.line_to(hp[0] + 6 * math.sin(t * 30), hp[1] - 10); c.stroke(); bubbles_at(c, hp[0] + 10, hp[1] + 10, t, 10, 55)
    if 29.25 < t < 29.8: sparkles(c, hp[0], hp[1], t, 6, 70, .8, 13)
    if scared and still:
        for i in range(3):
            u = ease(cl((t - WT("straight") - i * .15) / .35)); germ(c, px + (hp[0] - 24 + i * 24 - px) * u, py + (hp[1] + 4 - py) * u - 60 * math.sin(math.pi * u), .4, t, GCOL[i + 1], "evil", 120 + i)

def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt):
    if 24.55 < lt < 27.6: icons_ui(c, lt - 24.55, 8 if lt > 25.4 else int(cl((lt - 24.65) / .75) * 8), lt)
    if T_TWO - .4 < lt < 36.9: counter_ui(c, 2600 * ease(cl((lt - T_TWO + .4) / 2.0)), 540, 690, lt - T_TWO + .4)
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", 2.4, no_whip=("world",))
def frame(i):
    """swipe blur from the camera's own speed, then the caption on top (never blurred)"""
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z
        if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if t >= 2.4: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": CC.stills(frame, a[2:], "/tmp/ph.png")
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "phone5", "/home/claude/phone5_v.mp4", only)
