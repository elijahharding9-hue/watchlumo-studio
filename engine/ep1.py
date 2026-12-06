"""Days Later Ep1: What If You and Your Crush Were the Last Two People on Earth? (Day 1 to Day 365)
Built on style_hh.py (world-space illustrated look, LEARNINGS 35-36). One static base per shot (cached) + animated layer per frame.
python3 ep1.py stills | render A B OUT"""
import math, random, os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style_hh as S
from style_hh import C, P, INK, mix, shade, FONT, figure, side_walker, side_stand, face, lamp, tree, car, bench, bin_, hydrant, bus_stop, traffic_light
W, H, SS, FPS = 1920, 1080, 2, 24
JOB = os.environ.get("EP", "/home/claude/dl1")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [w[0].lower().strip('.,?!":…') for w in WORDS]
def at(phrase, n=0):
    p = [x.strip('.,?!":…') for x in phrase.lower().split()]
    hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]
    if len(hits) <= n: raise KeyError(phrase)
    return WORDS[hits[n]][1] - 0.15
END = WORDS[-1][2] + 3.0
TEAL = (38, 156, 158)
YOU = dict(top=TEAL, pants=(48, 58, 92), hair="short", hood=True, seed=0.9)
MAYA = dict(top=(236, 190, 90), pants=(60, 60, 82), hair="long", hcol=(44, 30, 30), scarf=(206, 50, 50), seed=2.3)
SAM = dict(top=(126, 90, 62), pants=(70, 66, 62), hair="short", hcol=(200, 200, 204), beard=True, h=0.96, seed=4.1)
def who(base, **k): d = dict(base); d.update(k); return d
def cam(hy=540, f=900, h=1.5, x=0.0):
    S.HY, S.F, S.CAMH, S.CAMX = hy, f, h, x
FONTB = lambda sz: ImageFont.truetype(FONT, int(sz))
# ------------------------------------------------------------------ generic 3D primitives
def proj(X, Y, Z): return S.proj(X, Y, Z)
def box(c, x0, x1, y0, y1, z0, z1, col, w=None, top=None):
    """axis-aligned box seen from the camera: front, top (if below eye), and the side facing the camera"""
    w = w if w is not None else S.lw(z0)
    if y1 < S.CAMH: c.poly([proj(x0, y1, z1), proj(x1, y1, z1), proj(x1, y1, z0), proj(x0, y1, z0)], top or shade(col, 1.08 if max(col) < 236 else 1.0), w * 0.8)
    if y0 > S.CAMH: c.poly([proj(x0, y0, z1), proj(x1, y0, z1), proj(x1, y0, z0), proj(x0, y0, z0)], shade(col, 0.7), w * 0.8)
    if x1 < S.CAMX: c.poly([proj(x1, y1, z0), proj(x1, y1, z1), proj(x1, y0, z1), proj(x1, y0, z0)], shade(col, 0.8), w * 0.8)
    if x0 > S.CAMX: c.poly([proj(x0, y1, z0), proj(x0, y1, z1), proj(x0, y0, z1), proj(x0, y0, z0)], shade(col, 0.8), w * 0.8)
    c.poly([proj(x0, y1, z0), proj(x1, y1, z0), proj(x1, y0, z0), proj(x0, y0, z0)], col, w)
def quad(c, pts3, col, w=0): c.poly([proj(*p) for p in pts3], col, w)
def gradient(c, top, bot, y0=0, y1=H):
    for y in range(int(y0), int(y1)):
        u = (y - y0) / max(1, y1 - y0); c.d.line([P(0, y), P(W, y)], fill=mix(top, bot, u), width=SS + 1)
# ------------------------------------------------------------------ skies
def stars(c, n=260, seed=3, ymax=520):
    rr = random.Random(seed)
    for k in range(n):
        x, y, r = rr.uniform(0, W), rr.uniform(0, ymax), rr.choice((1, 1, 1.5, 2))
        c.d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(255, 250, 230, rr.randint(120, 255)))
def sky(c, tod, hy):
    pal = {"day": ((110, 170, 230), (205, 228, 245)), "evening": ((60, 80, 152), (255, 200, 150)), "night": ((10, 14, 36), (34, 40, 74)),
           "storm": ((40, 44, 60), (90, 94, 110)), "snow": ((176, 186, 200), (226, 230, 236)), "sunset": ((90, 80, 160), (255, 170, 110)), "dawn": ((140, 160, 200), (250, 214, 190))}[tod]
    gradient(c, pal[0], pal[1], 0, hy + 40)
    if tod == "night": stars(c, ymax=hy - 20); c.ell(1500, 150, 46, 46, (250, 246, 226), 0)
    if tod in ("evening", "sunset"): c.ell(1000, hy - 40, 60, 60, (255, 240, 200), 0)
    if tod in ("day", "evening", "sunset", "dawn"):
        for cx, cy, s in ((320, 150, 1.2), (1560, 110, 0.9), (1180, 250, 0.6)):
            for dx, dy, r in ((-90, 10, 55), (-30, -15, 70), (45, -5, 60), (100, 15, 45)): c.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.7, (255, 255, 255) if tod == "day" else (255, 210, 196), 0)
    if tod == "storm":
        for cx, cy, s in ((300, 120, 1.6), (900, 80, 2.0), (1500, 140, 1.7), (600, 260, 1.2), (1300, 280, 1.3)):
            for dx, dy, r in ((-90, 10, 55), (-30, -15, 70), (45, -5, 60), (100, 15, 45)): c.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.7, (70, 74, 92), 0)
# ------------------------------------------------------------------ STREET (style_hh world, emptied of people)
STREET_HAZE = {"day": (200, 214, 230), "evening": (236, 168, 150), "night": (30, 34, 60), "snow": (220, 224, 232), "storm": (80, 84, 100), "dawn": (240, 200, 190)}
def street_base(tod="day", lit=0.3, lamps=True, snow=False, bus=True, fountain=False, camx=-5.8, camh=1.6, hy=520, f=1000):
    cam(hy, f, camh, camx); S.HAZE = STREET_HAZE[tod]; S.LITP = lit; S.LAMPON = lamps
    c = C(); sky(c, tod, hy); S.skyline(c); S.ground(c); S.buildings(c)
    if snow:
        for x0, x1 in ((-9.5, -5.25), (5.25, 9.5), (-5.0, 5.0)):
            c.poly([proj(x0, 0.02, 400), proj(x1, 0.02, 400), proj(x1, 0.02, 1.6), proj(x0, 0.02, 1.6)], (236, 240, 246) if x0 != -5.0 else (222, 228, 238), 0)
        rr = random.Random(2)
        for k in range(26):   # buried cars: white bumps in the lanes
            X = rr.choice((-2.5, 2.5)) + rr.uniform(-0.3, 0.3); Z = 8 + k * 6 + rr.uniform(-2, 2); p = proj(X, 0.55, Z); k_ = S.ppm(Z)
            c.ell(p[0], p[1], 1.05 * k_, 0.55 * k_, (244, 246, 250), S.lw(Z) * 0.6)
    objs = []
    for Z in np.arange(9, 170, 18.0):
        for sg in (-1, 1): objs.append((Z, "lamp", sg * 5.6))
    objs += [(15.2, "tl", -5.6), (15.4, "tl", 5.6)]
    rr = random.Random(7); Z = 20.0
    while Z < 170:
        for sg in (-1, 1):
            if rr.random() < 0.8: objs.append((Z + rr.uniform(-3, 3), "tree", sg * 6.75, rr.uniform(0.8, 1.15)))
        Z += rr.uniform(11, 17)
    objs += [(11.0, "bench", -8.6), (12.6, "bin", -5.75), (10.5, "hyd", 5.75), (24.0, "bus_stop", 8.7)]
    if not snow:
        for X, Z, col, front in ((-2.5, 27, (225, 225, 230), True), (2.5, 34, (246, 196, 50), False), (-2.5, 52, (70, 110, 180), True), (2.5, 70, (190, 60, 50), False), (-2.5, 95, (90, 90, 100), True)):
            objs.append((Z, "car", X, col, front))
    for o in sorted(objs, key=lambda o: -o[0]):
        k = o[1]
        if k == "lamp": lamp(c, o[2], o[0])
        elif k == "tl": traffic_light(c, o[2], o[0])
        elif k == "tree":
            if snow:
                X, Z, s = o[2], o[0], o[3]; c.limb([proj(X, 0, Z), proj(X, 3.0 * s, Z)], max(1.5, S.ppm(Z) * 0.22 * s), S.fog((96, 70, 52), Z), S.lw(Z) * 0.3)
                for a in (-0.6, 0.0, 0.6): c.line([proj(X, 2.4 * s, Z), proj(X + a * 1.4, 4.4 * s, Z)], max(1, S.ppm(Z) * 0.07), S.fog((96, 70, 52), Z))
            else: tree(c, o[2], o[0], o[3], [(80, 132, 74), (98, 150, 84), (116, 168, 92)])
        elif k == "bench": bench(c, o[2], o[0])
        elif k == "bin": bin_(c, o[2], o[0])
        elif k == "hyd": hydrant(c, o[2], o[0])
        elif k == "bus_stop": bus_stop(c, o[2], o[0])
        elif k == "car": car(c, o[2], o[0], o[3], o[4])
    if bus and not snow:   # the bus parked across the crosswalk, doors open
        Z0 = 17.0; x0, x1 = -4.6, 4.6
        box(c, x0, x1, 0.4, 3.1, Z0, Z0 + 2.5, S.fog((230, 180, 50), Z0))
        for k in range(7): xx = x0 + 0.5 + k * 1.2; quad(c, [(xx, 2.7, Z0), (xx + 0.9, 2.7, Z0), (xx + 0.9, 1.7, Z0), (xx, 1.7, Z0)], S.fog((120, 170, 205), Z0), S.lw(Z0) * 0.5)
        quad(c, [(2.6, 2.6, Z0 - 0.01), (3.6, 2.6, Z0 - 0.01), (3.6, 0.5, Z0 - 0.01), (2.6, 0.5, Z0 - 0.01)], S.fog((40, 44, 50), Z0), S.lw(Z0) * 0.5)
        for wx in (-3.4, 3.0): p = proj(wx, 0.4, Z0); c.ell(p[0], p[1], 0.45 * S.ppm(Z0), 0.45 * S.ppm(Z0), (40, 40, 44), S.lw(Z0) * 0.6)
    if fountain:
        Zf = 13.0; p = proj(0, 0, Zf); k_ = S.ppm(Zf)
        c.ell(p[0], p[1], 3.2 * k_, 3.2 * k_ * 0.24, (200, 196, 190), S.lw(Zf)); c.ell(p[0], p[1] - 0.05 * k_, 2.8 * k_, 2.8 * k_ * 0.22, (110, 170, 205), S.lw(Zf) * 0.6)
        q = proj(0, 1.6, Zf + 1.5); c.limb([proj(0, 0.4, Zf + 1.5), q], 0.35 * k_, (200, 196, 190), S.lw(Zf) * 0.5)
    return c
# ------------------------------------------------------------------ INTERIORS (camera inside a room box)
LOCK = [None]
def room(c, wall, floor, ceil, Wd=5.0, Hc=3.2, Zb=10.0, windows="left", outside=(150, 200, 235), lights=True, plank=False):
    cam(*(LOCK[0] or (560, 900, 1.5, 0.0)))
    c.d.rectangle([0, 0, W * SS, H * SS], fill=ceil)
    quad(c, [(-Wd, Hc, Zb), (Wd, Hc, Zb), (Wd, 0, Zb), (-Wd, 0, Zb)], wall, 4)
    quad(c, [(-Wd, Hc, 0.9), (-Wd, Hc, Zb), (-Wd, 0, Zb), (-Wd, 0, 0.9)], shade(wall, 0.9), 4)
    quad(c, [(Wd, Hc, 0.9), (Wd, Hc, Zb), (Wd, 0, Zb), (Wd, 0, 0.9)], shade(wall, 0.84), 4)
    quad(c, [(-Wd, 0, 0.9), (Wd, 0, 0.9), (Wd, 0, Zb), (-Wd, 0, Zb)], floor, 0)
    quad(c, [(-Wd, Hc, 0.9), (Wd, Hc, 0.9), (Wd, Hc, Zb), (-Wd, Hc, Zb)], ceil, 0)
    for z in np.arange(1.5, Zb, 1.0): c.line([proj(-Wd, 0, z), proj(Wd, 0, z)], 1.2, shade(floor, 0.88))
    if plank:
        for x in np.arange(-Wd, Wd, 0.5): c.line([proj(x, 0, 0.9), proj(x, 0, Zb)], 1.0, shade(floor, 0.85))
    else:
        for x in np.arange(-Wd, Wd, 1.0): c.line([proj(x, 0, 0.9), proj(x, 0, Zb)], 1.0, shade(floor, 0.9))
    c.line([proj(-Wd, 0, Zb), proj(Wd, 0, Zb)], 3); c.line([proj(-Wd, 0, 0.9), proj(-Wd, 0, Zb)], 3); c.line([proj(Wd, 0, 0.9), proj(Wd, 0, Zb)], 3)
    if windows == "left":
        for z0 in np.arange(2.0, Zb - 1, 2.6):
            quad(c, [(-Wd, 2.6, z0), (-Wd, 2.6, z0 + 1.8), (-Wd, 0.9, z0 + 1.8), (-Wd, 0.9, z0)], outside, 4)
            c.line([proj(-Wd, 1.75, z0), proj(-Wd, 1.75, z0 + 1.8)], 3); c.line([proj(-Wd, 2.6, z0 + 0.9), proj(-Wd, 0.9, z0 + 0.9)], 3)
            if lights: c.d.polygon([P(*proj(-Wd, 2.6, z0)), P(*proj(-Wd, 2.6, z0 + 1.8)), P(*proj(-Wd + 3.2, 0, z0 + 2.6)), P(*proj(-Wd + 3.2, 0, z0 + 0.8))], fill=(255, 246, 210, 30))
    if lights:
        for z in np.arange(2.5, Zb, 2.5):
            for x in (-1.8, 1.8): quad(c, [(x - 0.5, Hc - 0.01, z), (x + 0.5, Hc - 0.01, z), (x + 0.5, Hc - 0.01, z + 0.5), (x - 0.5, Hc - 0.01, z + 0.5)], (250, 250, 236), 2)
def desk(c, x, z, phone=True, bag=None, w=None, kid=None):
    box(c, x - 0.25, x + 0.25, 0.46, 0.95, z + 0.8, z + 0.85, (60, 90, 150))
    box(c, x - 0.25, x + 0.25, 0.42, 0.46, z + 0.45, z + 0.85, (60, 90, 150))
    if kid: figure(c, x, z + 0.62, kid)
    for lx in (-0.55, 0.55):
        for lz in (-0.25, 0.25): c.line([proj(x + lx, 0, z + lz), proj(x + lx, 0.72, z + lz)], max(1.5, S.ppm(z) * 0.04), (90, 90, 96))
    box(c, x - 0.6, x + 0.6, 0.3, 0.72, z - 0.3, z - 0.28, (176, 142, 100))
    box(c, x - 0.62, x + 0.62, 0.72, 0.77, z - 0.32, z + 0.32, (196, 160, 112))
    if phone:
        a = proj(x + 0.1, 0.78, z - 0.1); k = S.ppm(z); c.d.polygon([P(a[0] - 0.05 * k, a[1]), P(a[0] + 0.05 * k, a[1]), P(a[0] + 0.07 * k, a[1] - 0.05 * k), P(a[0] - 0.03 * k, a[1] - 0.05 * k)], fill=(170, 220, 255))
        c.d.ellipse([P(a[0] - 0.25 * k, a[1] - 0.2 * k), P(a[0] + 0.25 * k, a[1] + 0.1 * k)], fill=(150, 210, 255, 40))
    if bag: box(c, x + 0.6, x + 0.9, 0, 0.45, z - 0.1, z + 0.12, bag)
def classroom(c, lit=True, warm=False, kids=False, desks=True):
    room(c, (214, 224, 210) if not warm else (230, 214, 180), (176, 160, 140), (232, 234, 226), Zb=11, outside=(150, 200, 235) if not warm else (236, 238, 246))
    quad(c, [(-2.6, 2.5, 10.98), (2.6, 2.5, 10.98), (2.6, 1.1, 10.98), (-2.6, 1.1, 10.98)], (46, 74, 60), 5)
    rr = random.Random(4)
    for k in range(5):
        y = 2.3 - k * 0.24; x0 = -2.3 + rr.uniform(0, 0.4); c.line([proj(x0, y, 10.96), proj(x0 + rr.uniform(1.2, 2.6), y, 10.96)], 2, (226, 230, 220))
    ck = proj(3.6, 2.5, 10.95); r = 0.32 * S.ppm(11); c.ell(ck[0], ck[1], r, r, (250, 250, 246), 3)
    c.line([ck, (ck[0] + r * 0.62, ck[1] + r * 0.12)], 3); c.line([ck, (ck[0] - r * 0.1, ck[1] - r * 0.75)], 2)   # 8:14
    box(c, -1.6, 0.4, 0, 0.8, 9.0, 9.9, (150, 110, 80))
    rows = []
    for zi, z in enumerate((3.2, 4.9, 6.6, 8.2)):
        for x in (-3.4, -1.15, 1.15, 3.4): rows.append((z, x))
    kr = random.Random(1)
    if not desks: return
    for z, x in sorted(rows, key=lambda r: -r[0]):
        kid = None
        if kids and (z, x) == (4.9, -1.15): kid = who(MAYA, back=True, h=0.7)
        elif kids and (z, x) != (3.2, -1.15):
            kid = dict(top=kr.choice([(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150), (236, 236, 236)]), hair="short", hcol=kr.choice([(30, 28, 34), (110, 72, 44), (70, 46, 30), (150, 96, 50)]), pose="arms_down", h=0.7, seed=kr.random() * 9, back=True)
        desk(c, x, z, bag=rr.choice([(200, 70, 60), (60, 110, 170), (230, 180, 60), (90, 140, 90), None]), kid=kid)
def hallway(c, dark=False, glow=False):
    wall = (196, 206, 214) if not dark else (60, 64, 78); floor = (186, 180, 170) if not dark else (50, 50, 60)
    room(c, wall, floor, (220, 224, 226) if not dark else (36, 38, 50), Wd=2.4, Zb=34, windows="none", lights=not dark)
    for z in np.arange(1.4, 32, 0.62):
        for sx in (-1, 1):
            col = (70, 110, 170) if not dark else (36, 50, 76)
            quad(c, [(sx * 2.39, 1.9, z), (sx * 2.39, 1.9, z + 0.56), (sx * 2.39, 0.1, z + 0.56), (sx * 2.39, 0.1, z)], S.mix(col, (220, 224, 226), min(0.6, z / 60)), S.lw(z) * 0.6)
            c.line([proj(sx * 2.39, 1.6, z + 0.1), proj(sx * 2.39, 1.6, z + 0.45)], S.lw(z) * 0.5, (30, 30, 40))
    quad(c, [(-0.7, 2.2, 33.9), (0.7, 2.2, 33.9), (0.7, 0, 33.9), (-0.7, 0, 33.9)], (255, 226, 150) if glow else (110, 90, 70), 3)
    if glow:
        p = proj(0, 1.1, 33.9); c.d.ellipse([P(p[0] - 220, p[1] - 260), P(p[0] + 220, p[1] + 260)], fill=(255, 220, 140, 26))
        c.d.polygon([P(*proj(-0.7, 0, 33.9)), P(*proj(0.7, 0, 33.9)), P(*proj(1.6, 0, 20)), P(*proj(-1.6, 0, 20))], fill=(255, 220, 150, 50))
def furniture_store(c, night=False):
    room(c, (226, 214, 196) if not night else (70, 66, 80), (170, 130, 96), (236, 230, 220) if not night else (40, 40, 52), Zb=12, outside=(150, 200, 235) if not night else (20, 24, 50), plank=True, lights=not night)
    for z, x in ((9.5, -2.4), (9.5, 2.4), (6.5, -2.6), (6.5, 2.6), (3.8, -2.4)):
        box(c, x - 1.0, x + 1.0, 0, 0.45, z - 1.1, z + 1.1, (120, 84, 56)); box(c, x - 0.95, x + 0.95, 0.45, 0.62, z - 1.05, z + 1.05, (244, 244, 248))
        box(c, x - 1.0, x + 1.0, 0.45, 1.25, z + 1.05, z + 1.12, (120, 84, 56)); box(c, x - 0.6, x + 0.6, 0.62, 0.78, z + 0.6, z + 0.95, (250, 250, 250))
        t = proj(x + 0.7, 0.66, z - 1.05); k = S.ppm(z); c.d.polygon([P(t[0], t[1]), P(t[0] + 0.22 * k, t[1] + 0.06 * k), P(t[0] + 0.2 * k, t[1] + 0.2 * k), P(t[0] - 0.02 * k, t[1] + 0.14 * k)], fill=(255, 236, 120), outline=INK, width=2 * SS)
        c.d.text(P(t[0] + 0.1 * k, t[1] + 0.12 * k), "$", font=FONTB(max(8, 0.1 * k * SS)), fill=INK, anchor="mm")
def pet_store(c):
    room(c, (204, 230, 214), (196, 190, 176), (236, 240, 236), Zb=9, windows="none")
    quad(c, [(-3.6, 2.6, 8.98), (3.6, 2.6, 8.98), (3.6, 0.6, 8.98), (-3.6, 0.6, 8.98)], (150, 200, 235), 5)   # shop window onto the street
    for x in np.arange(-3.6, 3.7, 1.8): c.line([proj(x, 2.6, 8.97), proj(x, 0.6, 8.97)], 4)
    for sx in (-1, 1):
        for z in (2.5, 4.3, 6.1):
            box(c, sx * 4.98 - 0.0 if sx > 0 else -4.98, sx * 4.98 if sx > 0 else -4.2, 0.9, 1.7, z, z + 1.6, (120, 190, 220)) if False else None
            x0, x1 = (-5.0, -4.1) if sx < 0 else (4.1, 5.0)
            box(c, x0, x1, 0.0, 0.85, z, z + 1.6, (160, 130, 96))
            box(c, x0, x1, 0.85, 1.75, z, z + 1.6, (130, 196, 222))   # tanks / cages
            for j in range(4): c.line([proj(x0 if sx > 0 else x1, 0.9 + j * 0.22, z), proj(x0 if sx > 0 else x1, 0.9 + j * 0.22, z + 1.6)], 1.5, (70, 120, 150))
    box(c, 1.4, 2.4, 0, 1.0, 7.4, 8.2, (150, 110, 80))   # stand under the parrot cage by the window
def cage(c, x, y, z, s=1.0):
    k = S.ppm(z) * s; p = proj(x, y, z)
    for j in range(9): xx = p[0] - 0.45 * k + j * 0.1125 * k; c.line([(xx, p[1] - 1.0 * k), (xx, p[1])], 2, (190, 170, 110))
    c.d.arc([P(p[0] - 0.45 * k, p[1] - 1.3 * k), P(p[0] + 0.45 * k, p[1] - 0.7 * k)], 180, 360, fill=(190, 170, 110), width=3 * SS)
    c.line([(p[0] - 0.47 * k, p[1]), (p[0] + 0.47 * k, p[1])], 5, (150, 130, 80))
def parrot(c, x, y, s, t=0.0, fly=False, d=1, talk=False):
    """Pepper: grey parrot, red tail, black beak. screen coords, s = px per 10 cm"""
    G, R = (150, 152, 160), (210, 50, 46)
    if fly:
        f = math.sin(t * 22) * 1.2
        c.poly([(x - 3 * s * d, y), (x + 3 * s * d, y - 0.3 * s), (x + 3.8 * s * d, y + 0.6 * s), (x - 2.6 * s * d, y + 1.0 * s)], G, 3)
        c.poly([(x - 0.5 * s * d, y), (x - 2.5 * s * d, y - 3.2 * s * f), (x + 0.8 * s * d, y - 0.1 * s)], shade(G, 0.85), 3)
        c.poly([(x - 2.8 * s * d, y + 0.2 * s), (x - 4.8 * s * d, y - 0.4 * s), (x - 4.6 * s * d, y + 1.2 * s)], R, 3)
        c.ell(x + 3.9 * s * d, y - 0.3 * s, 1.3 * s, 1.2 * s, (176, 178, 186), 3); c.ell(x + 4.3 * s * d, y - 0.5 * s, 0.25 * s, 0.25 * s, INK, 0)
        c.poly([(x + 5.0 * s * d, y - 0.5 * s), (x + 5.8 * s * d, y), (x + 5.0 * s * d, y + 0.3 * s)], (40, 40, 44), 2); return
    bob = math.sin(t * 3) * 0.2 * s
    c.poly([(x - 0.6 * s * d, y + 3.0 * s), (x + 0.6 * s * d, y + 3.0 * s), (x + 0.3 * s * d, y + 5.0 * s), (x - 0.9 * s * d, y + 4.6 * s)], R, 3)
    c.ell(x, y + 1.6 * s + bob, 1.5 * s, 2.2 * s, G, 3)
    c.ell(x - 0.4 * s * d, y + 1.8 * s + bob, 0.9 * s, 1.7 * s, shade(G, 0.86), 2)
    hy = y - 0.6 * s + bob; c.ell(x + 0.3 * s * d, hy, 1.25 * s, 1.15 * s, (182, 184, 190), 3)
    c.ell(x + 0.6 * s * d, hy - 0.2 * s, 0.42 * s, 0.42 * s, (255, 255, 255), 2); c.ell(x + 0.7 * s * d, hy - 0.2 * s, 0.2 * s, 0.2 * s, INK, 0)
    op = 0.35 * abs(math.sin(t * 12)) if talk else 0
    c.poly([(x + 1.3 * s * d, hy - 0.2 * s), (x + 2.1 * s * d, hy + 0.3 * s), (x + 1.4 * s * d, hy + 0.7 * s + op * s)], (40, 40, 44), 2)
    for sg in (-0.4, 0.4): c.line([(x + sg * s, y + 3.7 * s), (x + sg * s, y + 4.1 * s)], max(1, s * 0.3), (200, 120, 110))
def restaurant(c, night=False):
    room(c, (120, 40, 50), (90, 60, 50), (60, 30, 36), Zb=11, outside=(30, 34, 60) if night else (150, 200, 235), plank=True)
    for z in (3.4, 9.0):
        p = proj(0, 3.0, z); k = S.ppm(z); c.line([proj(0, 3.2, z), p], 2, (210, 180, 90))
        c.ell(p[0], p[1] + 0.1 * k, 0.6 * k, 0.16 * k, (230, 196, 100), 2)
        for j in range(5): q = (p[0] - 0.5 * k + j * 0.25 * k, p[1] + 0.2 * k); c.ell(q[0], q[1], 0.06 * k, 0.09 * k, (255, 236, 160), 1)
        c.d.ellipse([P(p[0] - 1.2 * k, p[1] - 0.6 * k), P(p[0] + 1.2 * k, p[1] + 1.0 * k)], fill=(255, 220, 150, 40))
    for z, x in ((8.5, -2.2), (8.5, 2.2), (6.0, -2.6), (6.0, 2.6), (4.2, 0.0)):
        box(c, x - 0.7, x + 0.7, 0, 0.75, z - 0.6, z + 0.6, (244, 240, 232))
        k = S.ppm(z); p = proj(x, 0.76, z); c.ell(p[0], p[1], 0.16 * k, 0.05 * k, (255, 255, 255), 1.5)
        for sg in (-1, 1): q = proj(x + sg * 0.25, 0.77, z); c.line([(q[0], q[1] - 0.02 * k), (q[0], q[1] + 0.04 * k)], max(1, 0.03 * k), (230, 190, 70))
        cp = proj(x + 0.3, 0.95, z + 0.2); c.ell(cp[0], cp[1], 0.03 * k, 0.12 * k, (250, 240, 220), 1); c.ell(cp[0], cp[1] - 0.14 * k, 0.03 * k, 0.05 * k, (255, 200, 80), 0)
def mattress_store(c):
    room(c, (210, 220, 236), (190, 186, 196), (236, 238, 244), Zb=13, outside=(30, 34, 60), lights=False)
    rr = random.Random(9)
    for z, x in sorted([(z, x) for z in (4.0, 6.4, 8.8, 11.2) for x in (-2.8, 0.0, 2.8)], key=lambda r: -r[0]):
        box(c, x - 1.0, x + 1.0, 0, 0.3, z - 0.9, z + 0.9, (90, 100, 130)); box(c, x - 0.98, x + 0.98, 0.3, 0.55, z - 0.88, z + 0.88, rr.choice([(244, 244, 250), (236, 240, 250), (250, 244, 236)]))
def supermarket(c):
    room(c, (230, 232, 226), (210, 210, 204), (240, 240, 236), Wd=6, Zb=24, windows="none")
    for x0 in (-4.8, -1.2, 2.4):
        rr = random.Random(int(x0 * 10))
        for z in np.arange(3, 22, 2.0):
            box(c, x0, x0 + 1.0, 0, 1.9, z, z + 2.0, (220, 224, 230))
            for j in range(4):
                y = 0.3 + j * 0.42
                for q in range(4): zz = z + 0.1 + q * 0.47; box(c, x0 - 0.02, x0 + 0.05, y, y + 0.28, zz, zz + 0.36, rr.choice([(220, 70, 60), (240, 190, 60), (90, 150, 210), (110, 170, 90), (230, 230, 230)]), w=0.6)
def electronics(c, night=True):
    room(c, (60, 66, 84), (70, 72, 84), (36, 38, 50), Zb=10, windows="none", lights=False)
    for sx in (-1, 1):
        for z in np.arange(2.0, 9.5, 1.2):
            x0, x1 = (-5.0, -4.3) if sx < 0 else (4.3, 5.0)
            for y in (0.6, 1.4, 2.2): box(c, x0, x1, y, y + 0.62, z, z + 1.0, (20, 22, 30))
    box(c, -1.4, 1.4, 0, 1.0, 6.0, 6.8, (110, 80, 60))
def kitchen(c):
    room(c, (210, 214, 216), (160, 160, 168), (226, 228, 230), Zb=8, windows="none")
    box(c, -5.0, -3.6, 0, 0.9, 1.5, 7.9, (190, 196, 204)); box(c, 3.6, 5.0, 0, 0.9, 1.5, 7.9, (190, 196, 204))
    box(c, -3.0, 3.0, 0, 0.9, 7.0, 7.9, (190, 196, 204))
    for x in (-1.6, 0.0, 1.6): p = proj(x, 0.92, 7.4); k = S.ppm(7.4); c.ell(p[0], p[1], 0.4 * k, 0.1 * k, (60, 60, 66), 2)
    box(c, -3.0, 3.0, 1.8, 2.6, 7.2, 7.9, (170, 176, 184))
def library(c, fire=True, snow_out=True, night=True):
    room(c, (110, 70, 50), (120, 80, 56), (70, 44, 34), Zb=12, outside=(214, 222, 236) if snow_out else (150, 200, 235), plank=True, lights=False)
    rr = random.Random(5)
    for sx in (-1, 1):
        for z in np.arange(1.6, 11.6, 1.4):
            x0, x1 = (-5.0, -4.4) if sx < 0 else (4.4, 5.0)
            if sx < 0 and int(z) % 3 == 1: continue
            box(c, x0, x1, 0, 3.0, z, z + 1.3, (96, 60, 40))
            for y in np.arange(0.2, 2.9, 0.48):
                for q in range(6): zz = z + 0.05 + q * 0.2; box(c, x0 - 0.01, x0 + 0.02, y, y + 0.36 + rr.uniform(-0.06, 0.04), zz, zz + 0.16, rr.choice([(180, 60, 50), (60, 90, 150), (220, 180, 80), (70, 130, 90), (150, 110, 160)]), w=0.4) if sx > 0 else box(c, x1 - 0.02, x1 + 0.01, y, y + 0.36, zz, zz + 0.16, rr.choice([(180, 60, 50), (60, 90, 150), (220, 180, 80), (70, 130, 90)]), w=0.4)
    box(c, -1.4, 1.4, 0, 2.0, 11.4, 11.99, (150, 140, 136)); quad(c, [(-0.8, 1.1, 11.39), (0.8, 1.1, 11.39), (0.8, 0, 11.39), (-0.8, 0, 11.39)], (30, 20, 20), 3)
    box(c, -1.0, 1.0, 0, 0.75, 6.2, 7.6, (120, 80, 50))
def fire_glow(c, x, y, z, t, s=1.0):
    k = S.ppm(z) * s; p = proj(x, y, z)
    c.d.ellipse([P(p[0] - 2.2 * k, p[1] - 1.6 * k), P(p[0] + 2.2 * k, p[1] + 1.0 * k)], fill=(255, 150, 60, 50))
    for j in range(5):
        fx = p[0] + (j - 2) * 0.13 * k; fh = (0.45 + 0.15 * math.sin(t * 13 + j * 2)) * k * (1.3 if j == 2 else 1)
        c.poly([(fx - 0.1 * k, p[1]), (fx + math.sin(t * 9 + j) * 0.04 * k, p[1] - fh), (fx + 0.1 * k, p[1])], (250, 130, 30), 2)
        c.poly([(fx - 0.05 * k, p[1]), (fx, p[1] - fh * 0.55), (fx + 0.05 * k, p[1])], (255, 226, 90), 0)
def rooftop(c, tod="night", garden=False):
    cam(560, 900, 1.6, 0.0); sky(c, tod, 560)
    rr = random.Random(12); lit = tod != "night"
    for k in range(60):   # city below and around (tops only)
        Z = rr.uniform(30, 260); X = rr.uniform(-140, 140); w_ = rr.uniform(8, 20); Hb = rr.uniform(-30, 25)
        col = mix((90, 80, 110) if tod != "night" else (24, 26, 44), (180, 140, 150) if tod != "night" else (30, 34, 60), min(1, Z / 300))
        c.poly([proj(X - w_ / 2, Hb, Z), proj(X + w_ / 2, Hb, Z), proj(X + w_ / 2, -80, Z), proj(X - w_ / 2, -80, Z)], col, 1)
        if tod in ("sunset", "evening", "dawn"):
            for j in range(4): p = proj(X + rr.uniform(-w_ / 3, w_ / 3), Hb - 3 - j * 4, Z); c.d.rectangle([P(p[0] - 1, p[1] - 1), P(p[0] + 1, p[1] + 1)], fill=(255, 220, 150))
    quad(c, [(-20, 0, 1.2), (20, 0, 1.2), (20, 0, 9.0), (-20, 0, 9.0)], (120, 116, 124) if tod != "night" else (52, 54, 70), 0)
    for z in np.arange(1.6, 9, 0.8): c.line([proj(-20, 0, z), proj(20, 0, z)], 1, (100, 96, 104) if tod != "night" else (44, 46, 60))
    box(c, -20, 20, 0, 1.0, 9.0, 9.4, (150, 140, 140) if tod != "night" else (64, 64, 80))
    box(c, 3.2, 4.4, 0, 2.4, 5.5, 6.7, (150, 140, 136) if tod != "night" else (60, 60, 76))   # stair hut
    if garden:
        for x, z in ((-3.4, 4.2), (-1.4, 6.6), (1.6, 7.0), (-4.2, 6.8)):
            box(c, x - 0.6, x + 0.6, 0, 0.5, z - 0.4, z + 0.4, (140, 96, 60))
            for j in range(4):
                p = proj(x - 0.4 + j * 0.27, 0.62, z); k = S.ppm(z); c.ell(p[0], p[1], 0.14 * k, 0.12 * k, (90, 150, 80), 2)
                if j % 2 == 0: c.ell(p[0] + 0.05 * k, p[1] + 0.03 * k, 0.05 * k, 0.05 * k, (220, 50, 50), 1)
        for x, z in ((2.2, 3.6), (2.8, 4.4)):
            box(c, x - 0.25, x + 0.25, 0, 0.42, z - 0.25, z + 0.25, (200, 200, 210)); p = proj(x, 0.5, z); k = S.ppm(z); c.ell(p[0], p[1], 0.2 * k, 0.1 * k, (90, 150, 80), 1)
            for j in range(3): c.ell(p[0] - 0.08 * k + j * 0.08 * k, p[1] - 0.02 * k, 0.04 * k, 0.04 * k, (230, 40, 60), 0)
def highway_storm(c):
    cam(520, 1000, 1.6, 0.0); sky(c, "storm", 520)
    c.poly([(0, 520), (W, 520), (W, H), (0, H)], (54, 70, 56), 0)
    quad(c, [(-4, 0, 1.6), (4, 0, 1.6), (4, 0, 400), (-4, 0, 400)], (70, 70, 80), 0)
    for k in range(40): Z0 = 2 + k * 9; quad(c, [(-0.08, 0.01, Z0), (0.08, 0.01, Z0), (0.08, 0.01, Z0 + 3), (-0.08, 0.01, Z0 + 3)], (210, 210, 200), 0)
    bp = [proj(x, 0, 160) for x in (-60, 60)]; c.d.arc([P(bp[0][0], bp[0][1] - 140), P(bp[1][0], bp[1][1] + 60)], 180, 360, fill=(30, 32, 44), width=10 * SS)   # the bridge on the horizon
    rr = random.Random(3)
    for k in range(18):
        Z = 6 + k * 9; X = rr.choice((-1, 1)) * rr.uniform(6, 14)
        tree(c, X, Z, rr.uniform(0.9, 1.3), [(40, 70, 50), (50, 80, 56), (60, 90, 60)])
    fallen = [proj(-5, 0.4, 40), proj(3.5, 0.9, 41)]; c.limb(fallen, 0.3 * S.ppm(40), (80, 60, 44), 1.5)
    # bus shelter on the right verge
    X, Z = 5.2, 7.5; w = S.lw(Z)
    for zz in (Z, Z + 3.2): c.line([proj(X, 0, zz), proj(X, 2.5, zz)], max(1, S.ppm(zz) * 0.06), (60, 64, 72))
    c.poly([proj(X - 1.3, 2.6, Z), proj(X - 1.3, 2.6, Z + 3.2), proj(X + 0.2, 2.5, Z + 3.2), proj(X + 0.2, 2.5, Z)], (70, 76, 86), w * 0.6)
    c.d.polygon([P(*proj(X, 2.4, Z)), P(*proj(X, 2.4, Z + 3.2)), P(*proj(X, 0.3, Z + 3.2)), P(*proj(X, 0.3, Z))], fill=(190, 220, 240, 70))
def rain(c, t, n=160, ang=0.25, col=(200, 210, 235)):
    rr = random.Random(1)
    for k in range(n):
        x = (rr.uniform(0, W + 300) + t * 380 * ang) % (W + 300) - 150; y = (rr.uniform(0, H) + t * 1500 + k * 7) % (H + 80) - 40; L = rr.uniform(30, 60)
        c.line([(x, y), (x + L * ang, y + L)], 2, col)
def snowfall(c, t, n=120):
    rr = random.Random(2)
    for k in range(n):
        x = (rr.uniform(0, W) + math.sin(t + k) * 20 + t * 25) % W; y = (rr.uniform(0, H) + t * rr.uniform(40, 90)) % H; r = rr.uniform(2, 5)
        c.ell(x, y, r, r, (250, 252, 255), 0)
def bike(c, x, z, col, push=True, d=1):
    k = S.ppm(z); p = proj(x, 0, z); r = 0.33 * k
    for dx in (-0.55, 0.55): c.d.ellipse([P(p[0] + dx * k - r, p[1] - 2 * r), P(p[0] + dx * k + r, p[1])], outline=INK, width=max(2, int(0.04 * k * SS)))
    c.line([(p[0] - 0.55 * k, p[1] - r), (p[0] - 0.1 * k, p[1] - 0.75 * k), (p[0] + 0.4 * k, p[1] - 0.75 * k), (p[0] + 0.55 * k, p[1] - r), (p[0], p[1] - r), (p[0] - 0.1 * k, p[1] - 0.75 * k)], max(2, 0.05 * k), col)
    c.line([(p[0] + 0.4 * k, p[1] - 0.75 * k), (p[0] + 0.45 * k, p[1] - 0.95 * k)], max(2, 0.04 * k)); c.line([(p[0] - 0.18 * k, p[1] - 0.82 * k), (p[0] - 0.02 * k, p[1] - 0.82 * k)], max(3, 0.06 * k))
def radio_big(c, x, z, t, glow=True):
    box(c, x - 0.6, x + 0.6, 0, 1.9, z - 0.3, z + 0.3, (110, 120, 110))
    for j in range(3): p = proj(x - 0.3 + j * 0.3, 1.5, z - 0.31); k = S.ppm(z); c.ell(p[0], p[1], 0.09 * k, 0.09 * k, (220, 220, 210), 2)
    p = proj(x, 1.0, z - 0.31); k = S.ppm(z); c.d.rectangle([P(p[0] - 0.4 * k, p[1] - 0.15 * k), P(p[0] + 0.4 * k, p[1] + 0.15 * k)], fill=(250, 200, 90) if glow else (60, 60, 50))
    if glow:
        for j in range(12): xx = p[0] - 0.36 * k + j * 0.065 * k; hh = (0.05 + 0.1 * abs(math.sin(t * 7 + j))) * k; c.line([(xx, p[1] + hh), (xx, p[1] - hh)], 2, (120, 60, 20))
# ------------------------------------------------------------------ 2D inserts (full screen)
def paper_bg(c, col=(250, 248, 238)): c.d.rectangle([0, 0, W * SS, H * SS], fill=(60, 52, 46)); c.poly([(380, 120), (1540, 90), (1580, 980), (340, 1000)], col, 6)
def ins_phone(c, t, txt="No Service", sub=""):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(40, 46, 60)); c.d.rounded_rectangle([P(700, 60), P(1220, 1020)], radius=60 * SS, fill=(24, 24, 30), outline=INK, width=8 * SS)
    c.d.rounded_rectangle([P(730, 110), P(1190, 970)], radius=30 * SS, fill=(236, 240, 248))
    cx, cy = 960, 420
    for j, r in enumerate((150, 100, 50)): c.d.arc([P(cx - r, cy - r), P(cx + r, cy + r)], 220, 320, fill=(60, 140, 230) if int(t * 4) % 4 == j else (176, 176, 186), width=18 * SS)
    c.line([(cx - 140, cy - 140), (cx + 130, cy + 60)], 16, (225, 50, 45))
    c.d.text(P(960, 640), txt, font=FONTB(70 * SS), fill=(225, 50, 45), anchor="mm")
    if sub: c.d.text(P(960, 740), sub, font=FONTB(46 * SS), fill=(80, 80, 90), anchor="mm")
def ins_calls(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(40, 46, 60)); c.d.rounded_rectangle([P(700, 60), P(1220, 1020)], radius=60 * SS, fill=(24, 24, 30), outline=INK, width=8 * SS)
    c.d.rounded_rectangle([P(730, 110), P(1190, 970)], radius=30 * SS, fill=(236, 240, 248))
    n = min(40, 1 + int(t * 14)); c.d.text(P(960, 200), "Mom", font=FONTB(70 * SS), fill=INK, anchor="mm")
    for j in range(min(8, n)): c.d.text(P(960, 300 + j * 72), f"Call failed  ({n - j})", font=FONTB(40 * SS), fill=(225, 50, 45), anchor="mm")
def ins_list(c, t):
    paper_bg(c)
    for j in range(16): c.line([(420, 180 + j * 52), (1520, 160 + j * 52)], 2, (170, 200, 230))
    c.d.text(P(960, 200), "THE LIST", font=FONTB(80 * SS), fill=(40, 40, 70), anchor="mm")
    items = ["1. most expensive restaurant", "2. sleep in a mattress store", "3. drive a car"]
    for j, s_ in enumerate(items):
        if t > 0.4 + j * 0.7: c.d.text(P(470, 360 + j * 140), s_, font=FONTB(64 * SS), fill=(40, 40, 120), anchor="lm")
def ins_note(c, t, lines, torn=True):
    paper_bg(c, (250, 248, 236))
    for j in range(12): c.line([(420, 220 + j * 60), (1520, 200 + j * 60)], 2, (170, 200, 230))
    for j, s_ in enumerate(lines): c.d.text(P(960, 430 + j * 150), s_, font=FONTB(96 * SS), fill=(30, 30, 40), anchor="mm")
def ins_book(c, t):
    paper_bg(c, (246, 242, 226)); c.d.text(P(960, 190), "Chemistry - Notes", font=FONTB(60 * SS), fill=(40, 40, 70), anchor="mm")
    names = ["Maya", "Maya", "Maia", "Maya", "Myah", "Maya", "Maya"]
    for j, nm in enumerate(names[:max(1, min(7, int(t * 5) + 1))]):
        x = 520 + (j % 3) * 330 + (j // 3) * 60; y = 360 + (j // 3) * 200 + (j % 2) * 40
        c.d.text(P(x, y), nm, font=FONTB(84 * SS), fill=(40, 40, 140), anchor="mm")
        if nm != "Maya": c.ell(x, y, 150, 70, None, 5); c.d.ellipse([P(x - 150, y - 70), P(x + 150, y + 70)], outline=(225, 50, 45), width=6 * SS)
def ins_clock(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(214, 224, 210)); cx, cy, r = 960, 540, 380
    c.ell(cx, cy, r, r, (250, 250, 246), 14)
    for j in range(12): a = j / 12 * 2 * math.pi; c.line([(cx + math.sin(a) * r * 0.85, cy - math.cos(a) * r * 0.85), (cx + math.sin(a) * r * 0.95, cy - math.cos(a) * r * 0.95)], 10)
    ah = (8 + 14 / 60) / 12 * 2 * math.pi; am = 14 / 60 * 2 * math.pi
    c.line([(cx, cy), (cx + math.sin(ah) * r * 0.5, cy - math.cos(ah) * r * 0.5)], 24); c.line([(cx, cy), (cx + math.sin(am) * r * 0.78, cy - math.cos(am) * r * 0.78)], 14)
    sa = (t * 0.0) * 2 * math.pi; c.ell(cx, cy, 22, 22, INK, 0)
def ins_dial(c, t, tap=False):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(36, 32, 30)); c.d.rounded_rectangle([P(260, 280), P(1660, 800)], radius=40 * SS, fill=(150, 120, 80), outline=INK, width=8 * SS)
    c.d.rectangle([P(360, 360), P(1560, 520)], fill=(250, 220, 140), outline=INK, width=5 * SS)
    for j in range(25): x = 380 + j * 48; c.line([(x, 470), (x, 500 if j % 5 else 450)], 3)
    nx = 400 + (math.sin(t * 0.8) * 0.5 + 0.5) * 1120; c.line([(nx, 370), (nx, 510)], 6, (200, 40, 30))
    for j in range(60):
        x = 380 + j * 20; a = (8 + 30 * random.Random(int(t * 10) + j).random()) if not tap else (6 + (110 if (int(t * 6) % 4 in (0, 2) and 20 < j < 40) else 6))
        c.line([(x, 660 - a), (x, 660 + a)], 4, (60, 40, 30))
    c.ell(1400, 660, 90, 90, (90, 70, 50), 6); c.line([(1400, 660), (1400 + math.cos(t * 2) * 70, 660 + math.sin(t * 2) * 70)], 8)
def ins_footprints(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(236, 240, 246))
    for j in range(9):
        x = 760 + (140 if j % 2 else 0) + math.sin(j) * 20; y = 1060 - j * 120 * min(1, t / 2.5 + 0.2)
        c.d.ellipse([P(x - 40, y - 70), P(x + 40, y + 60)], fill=(190, 200, 216)); c.d.ellipse([P(x - 30, y - 110), P(x + 30, y - 70)], fill=(190, 200, 216))
    box_y = 40; c.d.rectangle([P(500, 0), P(1420, 120)], fill=(110, 70, 50))
def ins_map(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(20, 40, 70))
    rr = random.Random(4)
    for k in range(9):   # simple continents
        cx, cy = rr.uniform(200, 1700), rr.uniform(250, 850)
        c.d.ellipse([P(cx - rr.uniform(120, 260), cy - rr.uniform(80, 170)), P(cx + rr.uniform(120, 260), cy + rr.uniform(80, 170))], fill=(60, 110, 80))
    n = min(312, int(t * 120)); rr = random.Random(9)
    for k in range(n):
        x, y = rr.uniform(150, 1770), rr.uniform(220, 880); g = 0.5 + 0.5 * math.sin(t * 5 + k)
        c.d.ellipse([P(x - 6, y - 6), P(x + 6, y + 6)], fill=(255, 220, 100)); c.d.ellipse([P(x - 16 * g, y - 16 * g), P(x + 16 * g, y + 16 * g)], fill=(255, 220, 100, 50))
    c.d.text(P(960, 120), f"{n} SURVIVORS", font=FONTB(84 * SS), fill=(255, 226, 70), anchor="mm")
def ins_ship(c, t):
    gradient(c, (40, 60, 110), (240, 170, 120), 0, 600); c.d.rectangle([0, 600 * SS, W * SS, H * SS], fill=(40, 80, 120))
    for j in range(14): y = 640 + j * 30; c.line([(0, y), (W, y + 6 * math.sin(t + j))], 2, (90, 130, 170))
    x = 300 + t * 60
    c.poly([(x - 380, 560), (x + 420, 560), (x + 340, 660), (x - 320, 660)], (230, 230, 236), 6); c.poly([(x - 200, 560), (x + 160, 560), (x + 140, 470), (x - 180, 470)], (240, 240, 244), 5)
    for j in range(6): c.ell(x - 150 + j * 55, 515, 12, 12, (255, 220, 120), 2)
    c.poly([(x + 20, 470), (x + 80, 470), (x + 70, 400), (x + 30, 400)], (210, 60, 50), 5)
def ins_title(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(12, 14, 26)); stars(c, 200, 5, H)
    g = min(1, t / 1.2)
    c.d.text(P(960, 470), "THE LAST TWO", font=FONTB(150 * SS), fill=(255, 255, 255, int(255 * g)), anchor="mm")
    c.d.text(P(960, 640), "PEOPLE ON EARTH", font=FONTB(110 * SS), fill=(255, 226, 70, int(255 * g)), anchor="mm")
# ------------------------------------------------------------------ shot list
# each shot: (anchor phrase, base builder, animation layer, camera (z0, z1, x0, x1, y0, y1))
def L(fn):   # tiny helper to make lambdas readable
    return fn
def two(cx_you, cx_maya, z, you=None, maya=None):
    def f(c, t):
        a = [(z[1] if isinstance(z, tuple) else z, cx_maya, who(MAYA, **(maya or {}))), (z[0] if isinstance(z, tuple) else z, cx_you, who(YOU, **(you or {})))]
        for zz, x, sp in sorted(a, key=lambda q: -q[0]): figure(c, x, zz, sp)
    return f
def solo(base, x, z, **k):
    return lambda c, t: figure(c, x, z, who(base, **k))
def walkers_right(pairs, speed=1.4, z=6.0):   # side view walking/running left to right
    def f(c, t):
        for i, (base, x0, zz) in enumerate(pairs): side_walker(c, x0 + speed * t, zz, dict(top=base["top"], hcol=base.get("hcol", (30, 28, 34)), pants=base.get("pants"), seed=base["seed"]))
    return f
NOANIM = lambda c, t: None
def classroom_full(c, t):   # cold open: everyone seated (drawn in the base); teacher at the board
    figure(c, 0.6, 9.4, dict(top=(90, 90, 110), hair="short", hcol=(120, 120, 120), pose="point", h=1.0, look=(0.6, -0.4), expr="calm", seed=7, back=True))
def _old_full(c, t):
    rr = random.Random(1)
    for z, x in sorted([(z, x) for z in (3.2, 4.9, 6.6, 8.2) for x in (-3.4, -1.15, 1.15, 3.4)], key=lambda r: -r[0]):
        if (z, x) == (4.9, -1.15): continue
        if (z, x) == (3.2, -1.15): continue
        figure(c, x, z + 0.55, dict(top=rr.choice([(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150), (236, 236, 236)]), hair=rr.choice(["short", "long", "bun", "cap"]), hcol=rr.choice([(30, 28, 34), (110, 72, 44), (226, 196, 120)]), pose="arms_down", h=0.82, look=(0, -0.3), expr="calm", seed=rr.random() * 9, back=True))
    figure(c, -1.15, 4.9 + 0.55, who(MAYA, back=True, h=0.85))
    figure(c, 0.6, 9.4, dict(top=(90, 90, 110), hair="short", hcol=(120, 120, 120), pose="point", h=1.0, look=(0.6, -0.4), expr="calm", seed=7, back=True))
def you_desk_pov(c, t):   # over-the-shoulder: you looking at Maya two rows ahead
    figure(c, -1.15, 4.9 + 0.55, who(MAYA, back=True, h=0.85))
def SH():
    sh = []
    def add(phrase, base, anim=NOANIM, camv=(1.0, 1.06, 0, 0, 0, 0), n=0, chapter=None):
        sh.append(dict(p=phrase, n=n, base=base, anim=anim, cam=camv, chapter=chapter))
    st = lambda **k: (lambda: street_base(**k))
    # ---------------- COLD OPEN
    import ep1_open as O
    CR = lambda **k: (lambda: (lambda c: (classroom(c, desks=False, **k), c)[1])(C()))
    BW = lambda: (lambda c: (O.back_wall_room(c), c)[1])(C())
    TEACH = dict(top=(90, 90, 110), pants=(50, 50, 60), hair="short", hcol=(120, 120, 120), h=1.0, seed=7, expr="calm")
    def teacher_write(c, t, x=0.2, z=10.2):
        sx = 0.06 * math.sin(t * 9); sy = 0.04 * math.sin(t * 14)
        figure(c, x, z, dict(TEACH, back=True, arms=((-0.30, 0.98), (-0.31, 0.76), (0.42, 1.45), (0.55 + sx, 1.85 + sy), None)))
    def teacher_turn(c, t, x=0.2, z=10.2):
        if t < 0.7: figure(c, x, z, dict(TEACH, pose="shrug" if t < 0.35 else "arms_down", look=(0, 0)))
        else: teacher_write(c, t, x, z)
    def chalk_drop(c, t):
        y = max(0.0, 1.15 - 4.9 * t * t); bx = 0.4 + 0.3 * t
        if y == 0.0: bx = 0.4 + 0.3 * 0.48 + 0.25 * min(1.5, t - 0.48)
        p = proj(bx, y + 0.03 * abs(math.sin(t * 9)) * (y == 0.0) * max(0, 1 - (t - 0.48)), 10.4); k = S.ppm(10.4)
        c.d.rectangle([P(p[0] - 0.07 * k, p[1] - 0.025 * k), P(p[0] + 0.07 * k, p[1] + 0.02 * k)], fill=(250, 250, 246), outline=INK, width=2 * SS)
    def litter_blow(c, t):
        rr = random.Random(3)
        for k in range(6):
            x = (rr.uniform(-200, 1900) + t * rr.uniform(220, 420)) % 2200 - 150; y = 880 + rr.uniform(-60, 120) + 30 * math.sin(t * 3 + k)
            a = t * 4 + k; c.poly([(x + 40 * math.cos(a), y + 15 * math.sin(a)), (x - 40 * math.cos(a), y - 15 * math.sin(a)), (x - 30 * math.cos(a) + 10, y + 30), (x + 30 * math.cos(a) + 10, y + 30)], (240, 236, 226), 2)
    def black_end(c, t, at=0.45):
        if t > at: c.d.rectangle([0, 0, W * SS, H * SS], fill=(0, 0, 0))
    add("it's eight fourteen", C, lambda c, t: O.clock_close(c, t), (1.0, 1.1, 0, 0, 0, 0))
    add("chemistry", C, lambda c, t: O.board_close(c, t), (1.05, 1.1, 0, 30, 0, -10))
    add("you're sitting two rows", CR(), lambda c, t: (O.class_live(c, t), teacher_write(c, t)), (1.05, 1.7, -40, -157, 10, 55))
    add("you've planned it all", C, lambda c, t: O.notebook(c, t * 0.6), (1.0, 1.08, -40, 40, 0, 0))
    add("you're finally going", C, lambda c, t: O.face_close(c, t, YOU, "worried", look=(0.5, -0.3)), (1.0, 1.08, 0, 0, 0, -20))
    add("the teacher turns", CR(), lambda c, t: (O.class_live(c, t), teacher_turn(c, t)), (1.0, 1.2, 80, 20, 0, -30))
    add("you look down at", C, lambda c, t: O.notebook(c, t, pov=True), (1.2, 1.12, 0, 0, -100, 30))
    add("you blink", C, lambda c, t: (O.face_close(c, t, YOU, "worried", blink_at=(0.22, 0.45), look=(0, 0.3)), black_end(c, t)), (1.3, 1.45, 0, 0, -60, -60))
    add("and the room is empty", CR(), lambda c, t: (O.class_live(c, t, empty=True), chalk_drop(c, t)), (1.3, 1.0, 0, 0, 0, 0))
    add("thirty chairs", C, lambda c, t: O.chairs_low(c, t * 0.6), (1.05, 1.1, 0, 0, 0, 0))
    add("thirty phones", C, lambda c, t: O.overhead_phones(c, t), (1.12, 1.03, 40, -40, 20, -20))
    add("every single person on", lambda: street_base("day"), lambda c, t: litter_blow(c, t), (1.35, 1.0, -40, 0, 40, 0))
    add("every single person except", BW, lambda c, t: (O.class_live(c, t, mirror=True, empty=True), figure(c, 1.15, 6.6, who(YOU, pose="shrug" if t > 1.0 else "arms_down", expr="shock", look=(math.sin(t * 2.2) * 0.7, 0)))), (1.1, 1.45, 120, 200, 30, 60))
    add("and her", CR(), lambda c, t: (O.class_live(c, t, empty=True), figure(c, 0.2, 8.6, who(MAYA, pose="arms_down", expr="shock", look=(-0.3 * min(1, t * 3), 0)))), (1.0, 1.5, 0, 21, 0, 31))
    # ---------------- DAY 1 THE CLASSROOM
    import ep1_day1 as D
    STD = lambda **k: (lambda: street_base("day", **k))
    FC = lambda who_, **k: (lambda c, t: O.face_close(c, t, who_, **k))
    sweep = lambda t, sp=1.6: (0.7 * math.sin(t * sp), 0.0)
    add("maya is standing", CR(), lambda c, t: figure(c, 0.2, 6.0, who(MAYA, pose="point", prop=D.chalk, expr="shock", look=(-0.5, 0.2))), (1.25, 1.5, 0, 30, 0, 27), chapter=("DAY 1", "THE CLASSROOM"))
    add("she looks at you", C, FC(MAYA, expr="worried", look=(-0.7, 0.05)), (1.0, 1.1, 0, 0, 0, -20))
    add("is this a prank", CR(), lambda c, t: figure(c, 0.2, 4.0, who(MAYA, pose="shrug", expr="shock", look=sweep(t))), (1.2, 1.3, 30, 45, 30, 45))
    add("you don't know", C, lambda c, t: O.face_close(c, t, YOU, "worried", look=sweep(t, 2.4)), (1.05, 1.12, 0, 0, 0, 0))
    add("you just say the first", CR(), two(-0.9, 0.7, (4.2, 4.4), you=dict(pose="arms_down", expr="worried", look=(0.6, 0)), maya=dict(pose="arms_down", expr="calm", look=(-0.6, 0))), (1.1, 1.25, 0, 0, 60, 60))
    add("hi", C, FC(YOU, expr="happy", look=(0.5, 0), hand="wave"), (1.05, 1.1, 0, 0, 0, 0))
    add("two rows behind you", C, FC(MAYA, expr="calm", look=(-0.5, 0)), (1.08, 1.0, 0, 0, -20, 0))
    add("great start", C, FC(YOU, expr="worried", look=(0, 0.5), hand="head"), (1.0, 1.1, 0, 0, 0, 0))
    add("you check every classroom", lambda: (lambda c: (hallway(c), c)[1])(C()), lambda c, t: (figure(c, -0.6, 9 - 0.9 * t, who(YOU, pose="walk")), figure(c, 0.6, 9.6 - 0.9 * t, who(MAYA, pose="walk"))), (1.0, 1.1, 0, 0, 0, 0), chapter=("DAY 1", "THE HALLWAY"))
    add("the gym", lambda: (lambda c: (D.gym(c), c)[1])(C()), lambda c, t: (D.ball(c, t), figure(c, 3.0, 5.0, who(YOU, expr="worried", look=(-0.6, 0))), figure(c, 3.9, 5.3, who(MAYA, expr="worried", look=(-0.6, 0)))), (1.0, 1.08, 60, 0, 0, 0))
    add("the cafeteria", lambda: (lambda c: (D.cafeteria(c), c)[1])(C()), lambda c, t: (figure(c, 1.6, 4.4 - 0.3 * t, who(YOU, pose="walk", expr="worried", look=(-0.5, 0))), figure(c, 2.6, 4.8 - 0.3 * t, who(MAYA, pose="walk", expr="worried", look=(-0.5, 0)))), (1.0, 1.08, 0, -60, 0, 0))
    add("where someone's lunch", C, lambda c, t: D.microwave(c, t), (1.0, 1.12, 0, -60, 0, 0))
    add("the principal's office", lambda: (lambda c: (D.office(c), c)[1])(C()), lambda c, t: D.office_anim(c, t), (1.05, 1.15, 0, 40, 0, 20))
    add("nobody", lambda: (lambda c: (hallway(c), c)[1])(C()), lambda c, t: (figure(c, -0.35, 10.0, who(YOU, back=True)), figure(c, 0.35, 10.3, who(MAYA, back=True))), (1.0, 1.25, 0, 0, 0, 0))
    add("out on the street", STD(), lambda c, t: (figure(c, -7.0, 4.5, who(YOU, pose="arms_down", expr="shock", look=(0.6, -0.2))), figure(c, -6.1, 5.2, who(MAYA, pose="arms_down", expr="worried", look=(0.6, -0.2)))), (1.0, 1.06, 0, -40, 0, 0))
    add("cars sit in the middle", STD(camx=0.0, bus=False, camh=1.2), lambda c, t: D.exhaust_cars(c, t), (1.0, 1.1, 0, 0, 30, 30))
    add("a bus is parked", STD(), NOANIM, (1.2, 1.4, 260, 300, 40, 40))
    add("every phone you pick", C, lambda c, t: ins_phone(c, t), (1.0, 1.08, 0, 0, 0, 0))
    add("maya tries calling", STD(camx=-5.0), lambda c, t: figure(c, -6.1 + 0.35 * math.sin(t * 1.2), 4.0, who(MAYA, pose="phone_up", expr="worried", look=(0.3 * math.sin(t), 0.1))), (1.15, 1.2, -170, -170, 50, 50))
    add("forty times", C, lambda c, t: ins_calls(c, t), (1.0, 1.06, 0, 0, 0, 0))
    add("on the forty first", STD(camx=-5.0), lambda c, t: figure(c, -5.55, 4.0, who(MAYA, pose="phone_down" if t < 1.2 else "arms_down", sit=t > 0.8, expr="worried", look=(0, 0.7))), (1.2, 1.35, -150, -150, 80, 110))
    add("and doesn't say anything", STD(camx=-5.0), lambda c, t: figure(c, -5.55, 9.0, who(MAYA, sit=True, expr="worried", look=(0, 0.7))), (1.15, 1.05, -60, -60, 30, 30))
    add("you sit down next", STD(camx=-5.0), lambda c, t: (figure(c, -5.55, 4.0, who(MAYA, sit=True, expr="worried", look=(0, 0.7))), figure(c, -6.35, 4.05, who(YOU, sit=t > 0.7, pose="walk" if t < 0.7 else "arms_down", expr="calm", look=(0.6, 0.3)))), (1.2, 1.3, -170, -170, 80, 90))
    add("you don't say anything either", STD(camx=-5.9, camh=1.0), lambda c, t: (figure(c, -5.55, 3.2, who(MAYA, sit=True, back=True)), figure(c, -6.3, 3.25, who(YOU, sit=True, back=True))), (1.0, 1.1, -60, -60, 40, 40))
    add("it turns out that's", C, FC(MAYA, expr="calm", look=(-0.5, 0.2)), (1.0, 1.1, 0, 0, 0, 0))
    add("by evening the city", lambda: street_base("evening", lit=0.55, lamps=False), lambda c, t: (figure(c, -7.0, 4.4, who(YOU, expr="calm", look=(0.6, -0.3))), figure(c, -6.2, 4.8, who(MAYA, expr="calm", look=(0.6, -0.3)))), (1.0, 1.06, 0, 30, 0, 0), chapter=("DAY 1", "THE LIGHTS"))
    add("streetlights flicker on", lambda: street_base("evening", lit=0.55, lamps=False), lambda c, t: D.lamps_on(c, t), (1.05, 1.12, 0, 0, -40, -40))
    add("shop signs glow", C, lambda c, t: D.shop_signs(c, t), (1.0, 1.08, -40, 40, 0, 0))
    add("traffic lights keep", C, lambda c, t: D.traffic_close(c, t), (1.0, 1.1, 0, 60, 0, -20))
    add("it feels like the whole", lambda: street_base("evening", lit=0.55), lambda c, t: (figure(c, -6.6, 3.4, who(YOU, back=True)), figure(c, -5.9, 3.6, who(MAYA, back=True))), (1.0, 1.12, -40, -40, 0, -30))
    add("you both sleep in the", lambda: (lambda c: (furniture_store(c, night=True), c)[1])(C()), lambda c, t: D.beds(c, t, eyes_open=False), (1.0, 1.1, 0, 0, 0, 30))
    add("price tags on them", C, lambda c, t: D.price_tag(c, t), (1.0, 1.08, 0, 0, 0, 0))
    add("neither of you sleeps", lambda: (lambda c: (furniture_store(c, night=True), c)[1])(C()), lambda c, t: D.beds(c, t, eyes_open=True), (1.5, 1.7, -320, -320, 120, 120))
    # ---------------- DAY 3 THE DARK
    add("on the third night", lambda: street_base("evening", lit=0.55), lambda c, t: None, (1.0, 1.04, 0, 0, 0, 0), chapter=("DAY 3", "THE DARK"))
    add("block by block", lambda: street_base("night", lit=0.0, lamps=False), NOANIM, (1.0, 1.06, 0, 0, 0, 0))
    add("and then you see", lambda: (lambda c: (rooftop(c, "night"), c)[1])(C()), lambda c, t: figure(c, -1.0, 3.4, who(YOU, pose="arms_down", expr="shock", look=(0, -1))), (1.0, 1.06, 0, 0, -60, -100))
    add("stars thousands", lambda: (lambda c: (rooftop(c, "night"), c)[1])(C()), NOANIM, (1.0, 1.12, 0, 0, -160, -220))
    add("maya lies on the roof", lambda: (lambda c: (rooftop(c, "night"), c)[1])(C()), two(-1.2, 0.4, (3.6, 3.8), you=dict(pose="arms_down", expr="calm", look=(0.4, -0.8)), maya=dict(pose="point", expr="calm", look=(0.4, -0.9))), (1.05, 1.1, 0, 0, 0, 0))
    add("my dad taught me", lambda: (lambda c: (rooftop(c, "night"), c)[1])(C()), lambda c, t: figure(c, 0.2, 2.4, who(MAYA, pose="arms_down", expr="worried", look=(-0.2, -0.6))), (1.4, 1.45, 0, 0, 40, 40))
    # ---------------- DAY 6 THE PET STORE
    add("on the sixth day", lambda: street_base("day"), lambda c, t: (figure(c, -7.0, 4.4, who(YOU, pose="arms_down", expr="shock", look=(0.6, -0.3))), figure(c, -6.1, 5.0, who(MAYA, pose="arms_down", expr="shock", look=(0.6, -0.3)))), (1.0, 1.05, 0, 0, 0, 0), chapter=("DAY 6", "THE PET STORE"))
    add("you both run so fast", lambda: street_base("day", camx=0.0, bus=False), walkers_right([(YOU, -3.2, 8.0), (MAYA, -4.4, 8.4)], speed=3.2), (1.0, 1.05, 0, 0, 0, 0))
    add("the voice is coming", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), NOANIM, (1.0, 1.08, 0, 0, 0, 0))
    add("it's a parrot", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), lambda c, t: parrot(c, *proj(1.9, 1.5, 7.8), 0.012 * S.ppm(7.8) * 10, t, talk=True, d=-1), (2.2, 2.4, 330, 330, 40, 40))
    add("a grey parrot", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), lambda c, t: parrot(c, *proj(1.9, 1.5, 7.8), 0.012 * S.ppm(7.8) * 10, t, talk=True, d=-1), (1.6, 1.7, 260, 260, 40, 40))
    add("you let every animal", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), two(-1.4, 0.8, (4.4, 4.8), you=dict(pose="point", expr="calm"), maya=dict(pose="shrug", expr="calm")), (1.0, 1.05, 0, 0, 0, 0))
    add("the parrot refuses", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), lambda c, t: parrot(c, *proj(1.9, 1.5, 7.8), 0.012 * S.ppm(7.8) * 10, t, d=-1), (2.0, 2.1, 330, 330, 40, 40))
    add("maya names her pepper", lambda: (lambda c: (pet_store(c), c)[1])(C()), lambda c, t: (figure(c, 0.0, 3.0, who(MAYA, pose="arms_down", expr="calm", look=(0.5, -0.3))), parrot(c, *proj(0.35, 1.72, 3.0), 0.12 * S.ppm(3.0) / 10 * 10, t, d=-1)), (1.2, 1.25, 0, 0, 60, 60))
    # ---------------- DAY 12 THE LIST
    add("maya decides that", lambda: street_base("day"), two(-7.2, -6.3, (4.0, 4.4), you=dict(pose="arms_down", expr="calm"), maya=dict(pose="point", expr="calm", look=(0.4, 0))), (1.0, 1.05, 0, 0, 0, 0), chapter=("DAY 12", "THE LIST"))
    add("she writes a list", lambda: C(), lambda c, t: ins_list(c, t), (1.0, 1.04, 0, 0, 0, 0))
    add("number one eat", lambda: (lambda c: (restaurant(c), c)[1])(C()), two(-1.2, 1.2, (5.2, 5.4), you=dict(pose="arms_down", expr="calm", look=(0.5, 0)), maya=dict(pose="arms_down", expr="calm", look=(-0.5, 0))), (1.0, 1.06, 0, 0, 0, 0))
    add("it's cold pasta", lambda: (lambda c: (restaurant(c), c)[1])(C()), NOANIM, (2.0, 2.15, 0, 0, 120, 120))
    add("number two sleep", lambda: (lambda c: (mattress_store(c), c)[1])(C()), lambda c, t: (figure(c, -0.2, 6.4, who(YOU, pose="shrug", expr="calm", look=(0.3, -0.3))), figure(c, 1.0, 6.6, who(MAYA, pose="shrug", expr="calm", look=(-0.3, -0.3)))), (1.0, 1.06, 0, 0, 0, 0))
    add("number three drive", lambda: street_base("day", fountain=True, bus=False, camx=0.0), NOANIM, (1.0, 1.05, 0, 0, 0, 0))
    add("you end up parked", lambda: street_base("day", fountain=True, bus=False, camx=0.0), lambda c, t: (car(c, 0.0, 13.0 + 0.0, (226, 70, 60), False), parrot(c, 960 + 80 * math.sin(t * 7), 420 + 30 * math.sin(t * 11), 6, t, fly=True)), (1.2, 1.3, 0, 0, 40, 40))
    add("maya laughs so hard", lambda: street_base("day", fountain=True, bus=False, camx=0.0), lambda c, t: figure(c, -1.4, 5.0, who(MAYA, pose="shrug", expr="calm", look=(0.4, -0.2))), (1.3, 1.35, -200, -200, 40, 40))
    add("you decide that's", lambda: street_base("day", fountain=True, bus=False, camx=0.0), lambda c, t: figure(c, -1.4, 4.0, who(YOU, pose="arms_down", expr="calm", look=(0.2, 0))), (1.3, 1.35, -200, -200, 40, 40))
    # ---------------- DAY 21 THE ARGUMENT
    add("three weeks in", lambda: (lambda c: (supermarket(c), c)[1])(C()), lambda c, t: figure(c, 1.0, 5.0, who(YOU, pose="head_hand", expr="worried", look=(0.2, 0))), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 21", "THE ARGUMENT"))
    add("my family's house", lambda: (lambda c: (library(c, fire=False, snow_out=False), c)[1])(C()), lambda c, t: figure(c, 0.4, 4.0, who(MAYA, pose="point", expr="worried", look=(-0.5, 0))), (1.2, 1.25, 40, 40, 60, 60))
    add("you want to stay", lambda: (lambda c: (library(c, fire=False, snow_out=False), c)[1])(C()), lambda c, t: figure(c, -0.6, 3.6, who(YOU, pose="shrug", expr="worried", look=(0.5, 0))), (1.25, 1.3, -60, -60, 60, 60))
    add("you both say things", lambda: (lambda c: (library(c, fire=False, snow_out=False), c)[1])(C()), two(-1.6, 1.4, (4.5, 4.6), you=dict(pose="point", expr="shock", look=(0.6, 0)), maya=dict(pose="point", expr="shock", look=(-0.6, 0))), (1.05, 1.1, 0, 0, 40, 40))
    add("in the morning she's", lambda: street_base("dawn", lit=0.0, lamps=False, bus=False), lambda c, t: figure(c, -7.0, 4.4, who(YOU, pose="arms_down", expr="worried", look=(0.6, -0.2))), (1.0, 1.05, 0, 0, 0, 0))
    add("she left a note", lambda: C(), lambda c, t: ins_note(c, t, ["Don't follow me."]), (1.0, 1.05, 0, 0, 0, 0))
    # ---------------- DAY 22 THE STORM
    add("that night the biggest", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: rain(c, t), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 22", "THE STORM"))
    add("lightning hits the bridge", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: (rain(c, t), (S.bolt_scr(c, t) if hasattr(S, "bolt_scr") else None), c.d.rectangle([0, 0, W * SS, H * SS], fill=(255, 255, 240, int(160 * max(0, 1 - t * 2.2))))), (1.0, 1.08, 0, 0, -40, -40))
    add("you don't think about", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: (side_walker(c, -3.0 + 3.4 * t, 9.0, dict(top=TEAL, hcol=(30, 28, 34), seed=1)), bike(c, -2.8 + 3.4 * t, 9.0, (60, 140, 140)), rain(c, t)), (1.0, 1.04, 0, 0, 0, 0))
    add("you find her four", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: (figure(c, 5.0, 8.6, who(MAYA, pose="arms_down", expr="worried", look=(-0.6, 0.2))), bike(c, 3.8, 8.4, (206, 50, 50)), rain(c, t)), (1.5, 1.55, 300, 300, 60, 60))
    add("she doesn't say sorry", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: (two(3.8, 5.0, (7.6, 8.6), you=dict(pose="arms_down", expr="worried", look=(0.6, 0)), maya=dict(pose="arms_down", expr="worried", look=(-0.6, 0)))(c, t), rain(c, t)), (1.5, 1.55, 280, 280, 60, 60))
    add("she just says you", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: (figure(c, 5.0, 4.6, who(MAYA, pose="arms_down", expr="calm", look=(-0.5, 0))), rain(c, t)), (1.6, 1.6, 460, 460, 120, 120))
    add("you walk back together", lambda: (lambda c: (highway_storm(c), c)[1])(C()), lambda c, t: (side_walker(c, -4.0 + 1.3 * t, 10.0, dict(top=TEAL, hcol=(30, 28, 34), seed=1)), bike(c, -3.6 + 1.3 * t, 10.0, (60, 140, 140)), side_walker(c, -5.6 + 1.3 * t, 10.4, dict(top=MAYA["top"], hcol=MAYA["hcol"], seed=2)), bike(c, -5.2 + 1.3 * t, 10.4, (206, 50, 50)), rain(c, t, 90)), (1.0, 1.05, 0, 0, 0, 0))
    # ---------------- DAY 40 THE RADIO
    add("you find a radio", lambda: (lambda c: (electronics(c), c)[1])(C()), lambda c, t: (radio_big(c, 0.0, 6.4, t, glow=False), figure(c, -1.3, 4.6, who(YOU, pose="point", expr="shock", look=(0.6, 0.2)))), (1.05, 1.1, 0, 0, 0, 0), chapter=("DAY 40", "THE RADIO"))
    add("every night you take", lambda: (lambda c: (library(c, fire=True, snow_out=False), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), radio_big(c, 0.6, 6.9, t, glow=False), figure(c, -0.8, 5.0, who(MAYA, pose="arms_down", expr="calm", look=(0.6, 0.2)))), (1.05, 1.1, 0, 0, 0, 0))
    add("you turn the dial", lambda: C(), lambda c, t: ins_dial(c, t), (1.0, 1.05, 0, 0, 0, 0))
    add("but you keep turning", lambda: (lambda c: (library(c, fire=True, snow_out=False), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), figure(c, -0.4, 3.4, who(YOU, pose="phone_down", expr="worried", look=(0.2, 0.6)))), (1.3, 1.35, -40, -40, 80, 80))
    # ---------------- DAY 77 THE KITCHEN
    add("you learn to cook", lambda: (lambda c: (kitchen(c), c)[1])(C()), lambda c, t: (figure(c, -1.0, 5.6, who(YOU, pose="shrug", expr="worried")), figure(c, 1.2, 5.8, who(MAYA, pose="arms_down", expr="calm", look=(-0.6, 0)))), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 77", "THE KITCHEN"))
    add("on day seventy seven", lambda: (lambda c: (kitchen(c), c)[1])(C()), lambda c, t: (fire_glow(c, 0.0, 0.92, 7.4, t, 1.6), figure(c, -1.6, 5.0, who(YOU, pose="head_hand", expr="shock", look=(0.6, 0)))), (1.15, 1.2, 0, 0, 60, 60))
    add("she puts it out", lambda: (lambda c: (kitchen(c), c)[1])(C()), lambda c, t: (fire_glow(c, 0.0, 0.92, 7.4, t, max(0.05, 1.6 - t * 1.2)), figure(c, 1.0, 5.4, who(MAYA, pose="point", expr="worried", look=(-0.5, 0))), [c.ell(*proj(0.4 - j * 0.15, 1.2, 6.6), 30 + 15 * j, 25 + 10 * j, (244, 244, 248), 2) for j in range(int(min(5, t * 3)))]), (1.15, 1.2, 0, 0, 60, 60))
    add("that night she teaches", lambda: (lambda c: (kitchen(c), c)[1])(C()), two(-0.8, 0.6, (4.4, 4.6), you=dict(pose="arms_down", expr="calm", look=(0.5, 0)), maya=dict(pose="point", expr="calm", look=(-0.5, 0))), (1.2, 1.25, 0, 0, 80, 80))
    add("you always flip it", lambda: (lambda c: (kitchen(c), c)[1])(C()), lambda c, t: figure(c, 0.3, 2.8, who(MAYA, pose="arms_down", expr="calm", look=(-0.5, 0))), (1.4, 1.45, 30, 30, 60, 60))
    add("you're not sure she's", lambda: (lambda c: (kitchen(c), c)[1])(C()), lambda c, t: figure(c, -0.3, 2.8, who(YOU, pose="head_hand", expr="shock", look=(0.4, 0))), (1.4, 1.45, -30, -30, 60, 60))
    # ---------------- DAY 100 THE ROOFTOP
    add("for the hundredth day", lambda: (lambda c: (rooftop(c, "sunset", garden=True), c)[1])(C()), two(-1.8, -0.4, (5.0, 5.2), you=dict(pose="arms_down", expr="calm", look=(0.3, 0.4)), maya=dict(pose="phone_down", expr="calm", look=(0, 0.6))), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 100", "THE ROOFTOP"))
    add("at sunset maya asks", lambda: (lambda c: (rooftop(c, "sunset", garden=True), c)[1])(C()), lambda c, t: figure(c, 0.3, 2.7, who(MAYA, pose="arms_down", expr="worried", look=(-0.5, 0))), (1.3, 1.35, 30, 30, 40, 40))
    add("and you tell her the", lambda: (lambda c: (rooftop(c, "sunset", garden=True), c)[1])(C()), lambda c, t: figure(c, -0.3, 2.7, who(YOU, pose="arms_down", expr="worried", look=(0.5, 0))), (1.3, 1.35, -30, -30, 40, 40))
    add("she smiles", lambda: (lambda c: (rooftop(c, "sunset", garden=True), c)[1])(C()), lambda c, t: figure(c, 0.3, 2.4, who(MAYA, pose="arms_down", expr="calm", look=(-0.5, 0))), (1.4, 1.45, 30, 30, 40, 40))
    add("you wrote my name", lambda: C(), lambda c, t: ins_book(c, t), (1.0, 1.04, 0, 0, 0, 0))
    # ---------------- DAY 180 THE WINTER
    add("winter comes hard", lambda: street_base("snow", lit=0.0, lamps=False, snow=True), lambda c, t: snowfall(c, t), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 180", "THE WINTER"))
    add("you move into the library", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), two(-1.0, 0.8, (6.0, 6.2), you=dict(pose="arms_down", expr="calm", look=(0.3, 0)), maya=dict(pose="phone_down", expr="calm", look=(0, 0.6)))(c, t)), (1.0, 1.06, 0, 0, 0, 0))
    add("maya reads hers", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), figure(c, 0.4, 3.0, who(MAYA, pose="phone_down", expr="calm", look=(0, 0.7))), parrot(c, *proj(1.0, 1.7, 3.0), 0.012 * S.ppm(3.0) * 10, t, d=-1)), (1.2, 1.25, 40, 40, 60, 60))
    add("some nights it's so cold", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), figure(c, -0.3, 2.9, who(YOU, pose="arms_down", expr="calm", look=(0.3, 0))), [c.ell(*proj(-0.1 + 0.1 * ((t + j * 0.5) % 1.5), 1.62 + 0.15 * ((t + j * 0.5) % 1.5), 2.6), 18 + 20 * ((t + j * 0.5) % 1.5), 12 + 14 * ((t + j * 0.5) % 1.5), (240, 244, 250), 0) for j in range(3)]), (1.3, 1.35, -30, -30, 60, 60))
    add("but you've stopped counting", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), two(-0.5, 0.5, (5.6, 5.8), you=dict(pose="arms_down", expr="calm", look=(0.5, 0)), maya=dict(pose="arms_down", expr="calm", look=(-0.5, 0)))(c, t)), (1.05, 1.15, 0, 0, 40, 40))
    # ---------------- DAY 250 THE WORD
    add("on day two hundred and fifty", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), parrot(c, *proj(0.0, 0.85, 6.6), 0.012 * S.ppm(6.6) * 10, t, d=1)), (1.6, 1.7, 0, 0, 100, 100), chapter=("DAY 250", "THE WORD"))
    add("morning sam", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (parrot(c, 960, 520, 26, t, talk=True, d=1)), (1.0, 1.04, 0, 0, 0, 0))
    add("neither of you is called", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), two(-0.9, 0.9, (5.2, 5.4), you=dict(pose="arms_down", expr="shock", look=(0.4, 0.3)), maya=dict(pose="arms_down", expr="shock", look=(-0.4, 0.3))), (1.05, 1.1, 0, 0, 40, 40))
    add("so who taught her", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: parrot(c, 960, 520, 26, t, d=-1), (1.0, 1.08, 0, 0, 0, 0))
    # ---------------- DAY 300 THE STATIC
    add("on the radio on an odd", lambda: C(), lambda c, t: ins_dial(c, t), (1.0, 1.04, 0, 0, 0, 0), chapter=("DAY 300", "THE STATIC"))
    add("tap tap tap", lambda: C(), lambda c, t: ins_dial(c, t, tap=True), (1.08, 1.12, 0, 0, 0, 0))
    add("you don't sleep for", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), radio_big(c, 0.6, 6.9, t, glow=False), figure(c, -0.6, 5.0, who(YOU, pose="head_hand", expr="worried", look=(0.6, 0.2)))), (1.1, 1.15, 0, 0, 40, 40))
    # ---------------- DAY 364 THE FOOTPRINTS
    add("the night before your", lambda: street_base("snow", lit=0.0, lamps=False, snow=True), lambda c, t: snowfall(c, t, 200), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 364", "THE FOOTPRINTS"))
    add("in the morning you open", lambda: street_base("snow", lit=0.0, lamps=False, snow=True, camx=-7.0), lambda c, t: figure(c, -8.6, 3.6, who(YOU, pose="arms_down", expr="worried", look=(0.5, 0.5))), (1.1, 1.15, -100, -100, 60, 60))
    add("and there are footprints", lambda: C(), lambda c, t: ins_footprints(c, t), (1.0, 1.06, 0, 0, 0, 0))
    add("not yours not maya's", lambda: C(), lambda c, t: ins_footprints(c, 3), (1.15, 1.25, 0, 0, -40, -40))
    # ---------------- DAY 365 THE NOTE
    add("on the morning of day three", lambda: street_base("snow", lit=0.0, lamps=False, snow=True, camx=-7.0), lambda c, t: two(-8.4, -7.6, (3.6, 3.9), you=dict(pose="arms_down", expr="shock", look=(0, 0.5)), maya=dict(pose="phone_down", expr="shock", look=(0, 0.6)))(c, t), (1.1, 1.15, -100, -100, 60, 60), chapter=("DAY 365", "THE NOTE"))
    add("third period chemistry don't", lambda: C(), lambda c, t: ins_note(c, t, ["Third period.", "Chemistry.", "Don't be late."]), (1.0, 1.05, 0, 0, 0, 0))
    add("maya looks at you", lambda: street_base("snow", lit=0.0, lamps=False, snow=True, camx=-7.0), lambda c, t: figure(c, -7.4, 2.7, who(MAYA, pose="arms_down", expr="shock", look=(-0.6, 0))), (1.3, 1.35, -60, -60, 60, 60))
    add("you look at the school", lambda: C(), lambda c, t: ins_clock(c, t), (1.0, 1.1, 0, 0, 0, 0))
    add("and for the first time since", lambda: street_base("snow", lit=0.0, lamps=False, snow=True), lambda c, t: (snowfall(c, t), [c.d.arc([P(960 - r, 400 - r), P(960 + r, 400 + r)], 200, 340, fill=(255, 255, 255), width=6 * SS) for r in (80 + 60 * ((t * 1.5 + j / 3) % 1) * 3 for j in range(3))]), (1.0, 1.06, 0, 0, 0, 0))
    # ---------------- DAY 365 THE CLASSROOM
    add("you run both of you", lambda: street_base("snow", lit=0.0, lamps=False, snow=True, camx=0.0, bus=False), lambda c, t: (walkers_right([(YOU, -3.0, 7.0), (MAYA, -4.4, 7.4)], speed=3.4)(c, t), snowfall(c, t)), (1.0, 1.05, 0, 0, 0, 0), chapter=("DAY 365", "THE CLASSROOM"))
    add("the hallways are dark", lambda: (lambda c: (hallway(c, dark=True, glow=True), c)[1])(C()), lambda c, t: (figure(c, -0.5, 6 + 1.0 * t, who(YOU, pose="walk", back=True)), figure(c, 0.5, 6.4 + 1.0 * t, who(MAYA, pose="walk", back=True))), (1.0, 1.1, 0, 0, 0, 0))
    add("room fourteen chemistry", lambda: (lambda c: (hallway(c, dark=True, glow=True), c)[1])(C()), NOANIM, (1.6, 1.9, 0, 0, 0, 0))
    add("and sitting at the teacher's", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: (radio_big(c, 2.6, 9.6, t), figure(c, -0.6, 9.2, who(SAM, pose="arms_down", expr="calm", look=(0, 0.4)))), (1.1, 1.3, 0, -40, 40, 80))
    add("he looks up", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: figure(c, 0.0, 3.0, who(SAM, pose="arms_down", expr="calm", look=(0, -0.2 if t > 0.5 else 0.6))), (1.3, 1.35, 0, 0, 60, 60))
    add("you're late he says", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: figure(c, 0.0, 2.7, who(SAM, pose="shrug", expr="calm", look=(0, 0))), (1.35, 1.4, 0, 0, 60, 60))
    # ---------------- SAM
    add("his name is sam", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: (radio_big(c, 2.6, 9.6, t), figure(c, -0.4, 6.5, who(SAM, pose="point", expr="calm", look=(0.4, 0)))), (1.05, 1.1, 0, 0, 0, 0), chapter=("DAY 365", "SAM"))
    add("he was alone in an", lambda: street_base("night", lit=0.02, lamps=False, bus=False), lambda c, t: None, (1.0, 1.06, 0, 0, 0, 0))
    add("then one evening a grey", lambda: street_base("evening", lit=0.0, lamps=False, bus=False, camx=0.0, camh=12.0, hy=420), lambda c, t: (figure(c, 0.6, 4.2, who(SAM, pose="arms_down", expr="shock", look=(-0.5, 0), h=0.9)) if False else None, parrot(c, 300 + 260 * min(1, t / 1.5), 420 + 20 * math.sin(t * 3), 9, t, fly=t < 1.5)), (1.0, 1.06, 0, 0, 0, 0))
    add("she came back the next", lambda: street_base("evening", lit=0.0, lamps=False, bus=False), lambda c, t: (figure(c, -6.8, 3.6, who(SAM, pose="arms_down", expr="calm", look=(0.5, 0))), parrot(c, *proj(-6.2, 1.25, 3.4), 0.012 * S.ppm(3.4) * 10, t, d=-1)), (1.2, 1.25, -160, -160, 60, 60))
    add("she always flew home east", lambda: street_base("evening", lit=0.0, lamps=False, bus=False, camx=0.0), lambda c, t: (parrot(c, 200 + 520 * t, 300 - 30 * t, 7, t, fly=True), side_walker(c, -5.0 + 1.3 * t, 9.0, dict(top=SAM["top"], hcol=SAM["hcol"], seed=3))), (1.0, 1.05, 0, 0, 0, 0))
    # ---------------- THE TAPPING
    add("the tapping on your radio", lambda: C(), lambda c, t: ins_dial(c, t, tap=True), (1.0, 1.05, 0, 0, 0, 0), chapter=("DAY 365", "THE TAPPING"))
    add("morse code", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: (radio_big(c, 0.6, 5.4, t), figure(c, -0.7, 5.0, who(SAM, pose="point", expr="calm", look=(0.6, 0.2)))), (1.15, 1.2, 0, 0, 40, 40))
    add("and the footprints in", lambda: C(), lambda c, t: ins_footprints(c, 3), (1.0, 1.06, 0, 0, 0, 0))
    add("i came to knock", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: figure(c, 0.0, 2.8, who(SAM, pose="shrug", expr="calm", look=(0, 0))), (1.35, 1.4, 0, 0, 60, 60))
    add("then i saw you through", lambda: (lambda c: (library(c, fire=True), c)[1])(C()), lambda c, t: (fire_glow(c, 0, 0.1, 11.3, t), two(-0.6, 0.8, (5.4, 5.6), you=dict(pose="shrug", expr="calm", look=(0.6, 0)), maya=dict(pose="shrug", expr="calm", look=(-0.6, 0)))(c, t), parrot(c, *proj(0.1, 0.85, 6.6), 0.012 * S.ppm(6.6) * 10, t, talk=True)), (1.05, 1.1, 0, 0, 40, 40))
    add("they've waited a year", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: figure(c, 0.0, 2.7, who(SAM, pose="arms_down", expr="calm", look=(0, 0.3))), (1.35, 1.4, 0, 0, 60, 60))
    # ---------------- DAY 366 THE SIGNAL
    add("sam spent the winter", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: (radio_big(c, 1.4, 6.0, t, glow=False), figure(c, -0.4, 5.8, who(SAM, pose="point", expr="calm", look=(0.5, 0)))), (1.05, 1.1, 0, 0, 0, 0), chapter=("DAY 366", "THE SIGNAL"))
    add("he flips a switch", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: (radio_big(c, 0.0, 3.8, t, glow=t > 0.6)), (1.2, 1.3, 0, 0, 40, 40))
    add("and the room fills", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), lambda c, t: (radio_big(c, 1.6, 6.2, t), figure(c, -1.6, 5.2, who(YOU, pose="arms_down", expr="shock", look=(0.6, 0))), figure(c, -0.6, 5.4, who(MAYA, pose="arms_down", expr="shock", look=(0.6, 0))), figure(c, 0.4, 6.2, who(SAM, pose="shrug", expr="calm", look=(-0.5, 0)))), (1.05, 1.1, 0, 0, 0, 0))
    add("a woman in lagos", lambda: C(), lambda c, t: ins_map(c, t * 0.6), (1.0, 1.05, 0, 0, 0, 0))
    add("three hundred and twelve people sam", lambda: C(), lambda c, t: ins_map(c, 3 + t), (1.05, 1.12, 0, 0, 0, 0))
    add("maya grabs your hand", lambda: (lambda c: (classroom(c, warm=True), c)[1])(C()), two(-0.5, 0.45, (3.0, 3.1), you=dict(pose="arms_down", expr="calm", look=(0.5, 0)), maya=dict(pose="arms_down", expr="calm", look=(-0.5, 0))), (1.15, 1.2, 0, 0, 60, 60))
    # ---------------- DAY 400 THE SHIP
    add("thirty four days later", lambda: C(), lambda c, t: ins_ship(c, t), (1.0, 1.06, 0, 0, 0, 0), chapter=("DAY 400", "THE SHIP"))
    add("it'll be at the harbour", lambda: C(), lambda c, t: ins_ship(c, t + 4), (1.1, 1.15, 0, 0, 0, 0))
    add("that night on the library", lambda: (lambda c: (rooftop(c, "night", garden=True), c)[1])(C()), two(-0.8, 0.4, (4.2, 4.4), you=dict(pose="arms_down", expr="calm", look=(0.4, -0.3)), maya=dict(pose="arms_down", expr="worried", look=(-0.4, 0))), (1.0, 1.06, 0, 0, 0, 0))
    add("do we go", lambda: (lambda c: (rooftop(c, "night", garden=True), c)[1])(C()), lambda c, t: figure(c, 0.3, 2.5, who(MAYA, pose="arms_down", expr="worried", look=(-0.5, 0))), (1.35, 1.4, 30, 30, 40, 40))
    add("below you the city", lambda: street_base("night", lit=0.0, lamps=False, bus=False, fountain=True, camx=0.0, camh=14.0, hy=420), NOANIM, (1.0, 1.08, 0, 0, 0, 0))
    add("three hundred and twelve people are", lambda: C(), lambda c, t: ins_map(c, 4), (1.0, 1.06, 0, 0, 0, 0))
    add("and up here there's", lambda: (lambda c: (rooftop(c, "night", garden=True), c)[1])(C()), lambda c, t: (two(-0.8, 0.4, (4.6, 4.8), you=dict(pose="arms_down", expr="calm", look=(0.4, -0.5)), maya=dict(pose="arms_down", expr="calm", look=(-0.4, -0.5)))(c, t), parrot(c, *proj(1.0, 1.05, 4.6), 0.012 * S.ppm(4.6) * 10, t, d=-1)), (1.0, 1.12, 0, 0, 0, 40))
    add("so tell me in the", lambda: C(), lambda c, t: ins_title(c, 2), (1.0, 1.04, 0, 0, 0, 0))
    return [s for s in sh if s]
SHOTS = []
for s in SH():
    try: s["t"] = 0.0 if not SHOTS else at(s["p"], s["n"])
    except KeyError: print("MISSING PHRASE:", s["p"]); continue
    SHOTS.append(s)
SHOTS.sort(key=lambda s: s["t"])
CHAP = [(s["t"], s["chapter"]) for s in SHOTS if s["chapter"]]
_BASES = {}
def base_for(i):
    if i not in _BASES:
        if len(_BASES) > 3: _BASES.pop(next(iter(_BASES)))
        c = SHOTS[i]["base"](); _BASES[i] = (c.im, (S.HY, S.F, S.CAMH, S.CAMX, S.HAZE, S.LITP, S.LAMPON))
    return _BASES[i]
_VIG = None
def grade(im):
    global _VIG
    if _VIG is None:
        v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
        for k in range(40): dv.ellipse([-300 + k * 12, -200 + k * 8, W + 300 - k * 12, H + 200 - k * 8], fill=int(k * 6.3))
        _VIG = v.filter(ImageFilter.GaussianBlur(70)).point(lambda p: min(255, p + 110))
    return Image.composite(im, Image.new("RGB", (W, H), (30, 18, 34)), _VIG)
def chapter_card(im, T):
    cur = [c for c in CHAP if c[0] <= T + 0.01]
    if not cur: return
    t0, (d, nm) = cur[-1]; u = T - t0
    if u > 4.0: return
    a = min(1, u / 0.3) * min(1, (4.0 - u) / 0.4)
    d_ = ImageDraw.Draw(im, "RGBA"); f = FONTB(58); w1 = d_.textlength(d, font=f); w2 = d_.textlength(nm, font=f)
    d_.rounded_rectangle([60, 50, 170 + w1 + w2, 136], radius=20, fill=(20, 20, 30, int(230 * a)))
    d_.text((90, 93), d, font=f, fill=(255, 226, 70, int(255 * a)), anchor="lm"); d_.ellipse([110 + w1, 86, 124 + w1, 100], fill=(255, 255, 255, int(255 * a))); d_.text((140 + w1, 93), nm, font=f, fill=(255, 255, 255, int(255 * a)), anchor="lm")
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s["t"] <= T); s = SHOTS[i]; nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
    t = T - s["t"]; u = min(1, t / max(0.1, nxt - s["t"])); u = u * u * (3 - 2 * u)
    base, camst = base_for(i)
    S.HY, S.F, S.CAMH, S.CAMX, S.HAZE, S.LITP, S.LAMPON = camst; S.TT = T
    c = C(); c.im = base.copy(); c.d = ImageDraw.Draw(c.im, "RGBA")
    s["anim"](c, t)
    z0, z1, x0, x1, y0, y1 = s["cam"]; z = z0 + (z1 - z0) * u
    cx, cy = (960 + x0 + (x1 - x0) * u) * SS, (540 + y0 + (y1 - y0) * u) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    im = c.im.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).resize((W, H), Image.BILINEAR)
    im = grade(im)
    if t < 0.12 and i > 0: im = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), im, 0.5 + t / 0.12 * 0.5)
    chapter_card(im, T)
    if T > END - 1.5: im = Image.blend(Image.new("RGB", (W, H)), im, max(0, (END - T) / 1.5))
    return im
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END; T = s["t"] + (nxt - s["t"]) * 0.6
            try: tl = frame(T).resize((240, 135))
            except Exception as e: tl = Image.new("RGB", (240, 135), (255, 0, 0)); print("ERR shot", i, s["p"], e)
            ImageDraw.Draw(tl).text((4, 4), f"{i} {T:.0f}", fill=(255, 0, 0)); tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        for part in range(0, rows, 8):
            sh = Image.new("RGB", (240 * cols, 135 * min(8, rows - part)))
            for k, tl in enumerate(tiles[part * cols:(part + 8) * cols]): sh.paste(tl, (240 * (k % cols), 135 * (k // cols)))
            sh.save(f"{JOB}/review_{part // 8}.png")
        print(len(SHOTS), "shots", round(END, 1), "s")
    elif sys.argv[1] == "one": frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
