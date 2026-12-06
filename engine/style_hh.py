"""Style test v2 (6 Dec 2026): richer illustrated look for long 'Day 1 to Day 365' videos.
EVERYTHING sits on a real ground plane (world metres -> perspective projection), so people stay on pavements,
cars stay in lanes, and sizes shrink correctly with distance (owner: 'humans in the back, cars on pavement... can't be happening').
Our own character (white round head, black hair, TEAL hoodie) - not Hardy Humans' yellow-coat mascot."""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, SS = 1920, 1080, 2
INK = (28, 24, 30)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "pm.woff")
# ---------------- camera
HY, F, CAMH = 560, 900, 1.6          # horizon y, focal (px), camera height (m)
ROAD, CURB, FACADE = 5.0, 5.2, 9.5   # half-widths (m): road edge, kerb, building line
def proj(X, Y, Z):                    # world metres -> screen px (Y up from ground)
    return (960 + F * X / Z, HY + F * (CAMH - Y) / Z)
def ppm(Z): return F / Z               # pixels per metre at depth Z
def P(x, y): return (x * SS, y * SS)
class C:
    def __init__(s): s.im = Image.new("RGB", (W * SS, H * SS)); s.d = ImageDraw.Draw(s.im, "RGBA")
    def poly(s, pts, fill, w=4, out=INK):
        s.d.polygon([P(*q) for q in pts], fill=fill)
        if w: s.d.line([P(*q) for q in pts + [pts[0]]], fill=out, width=max(1, int(w * SS)), joint="curve")
    def ell(s, x, y, rx, ry, fill, w=4): s.d.ellipse([P(x - rx, y - ry), P(x + rx, y + ry)], fill=fill, outline=INK if w else None, width=max(1, int(w * SS)))
    def line(s, pts, w, col=INK): s.d.line([P(*q) for q in pts], fill=col, width=max(1, int(w * SS)), joint="curve")
def mix(a, b, u): u = max(0, min(1, u)); return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
def shade(c, k=0.72): return tuple(int(v * k) for v in c)
HAZE = (238, 170, 150)
def fog(col, Z): return mix(col, HAZE, min(0.75, (Z - 8) / 260))   # aerial perspective: far things fade into the sunset
def lw(Z): return max(1.2, min(5, 60 / Z))                          # outline width shrinks with distance
# ---------------- layers
def sky(c):
    top, mid, bot = (64, 84, 156), (236, 138, 112), (255, 208, 146)
    for y in range(0, HY + 40):
        u = y / (HY + 40); col = mix(top, mid, u / 0.62) if u < 0.62 else mix(mid, bot, (u - 0.62) / 0.38)
        c.d.line([P(0, y), P(W, y)], fill=col, width=SS + 1)
    for k in range(9): r = 460 - k * 48; c.d.ellipse([P(960 - r, HY - 10 - r), P(960 + r, HY - 10 + r)], fill=(255, 228, 170, 16))
    c.ell(960, HY - 30, 64, 64, (255, 244, 208), 0)
    for cx, cy, s in ((380, 170, 1.3), (1520, 120, 1.0), (1210, 290, 0.65), (690, 330, 0.5)):
        for dx, dy, r in ((-90, 10, 55), (-30, -15, 70), (45, -5, 60), (100, 15, 45)): c.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.72, (255, 214, 198), 0)
def ground(c):
    Zn, Zf = 2.2, 400
    def quad(x0, x1, col): c.poly([proj(x0, 0, Zf), proj(x1, 0, Zf), proj(x1, 0, Zn), proj(x0, 0, Zn)], col, 0)
    quad(-FACADE, -CURB, (176, 160, 152)); quad(CURB, FACADE, (168, 154, 150)); quad(-ROAD, ROAD, (112, 104, 116))
    quad(-CURB, -ROAD, (205, 195, 185)); quad(ROAD, CURB, (205, 195, 185))
    for Z in range(4, 200, 3):   # paving joints
        for sg in (-1, 1): c.line([proj(sg * CURB, 0, Z), proj(sg * FACADE, 0, Z)], lw(Z) * 0.5, (150, 138, 132, 120))
    for k in range(40):           # dashed centre line, true 3 m dashes every 9 m
        Z0 = 3 + k * 9
        if Z0 > 300: break
        c.poly([proj(-0.08, 0, Z0), proj(0.08, 0, Z0), proj(0.08, 0, Z0 + 3), proj(-0.08, 0, Z0 + 3)], (250, 240, 205), 0)
    for k in range(7):            # zebra crossing at 14 m
        x0 = -ROAD + 0.5 + k * 1.4
        c.poly([proj(x0, 0, 14), proj(x0 + 0.7, 0, 14), proj(x0 + 0.7, 0, 17), proj(x0, 0, 17)], (238, 232, 222), 0)
def buildings(c):
    rr = random.Random(5)
    segs = []
    for side in (-1, 1):
        Z = 3.0
        while Z < 260:
            L = rr.uniform(14, 26); Hb = rr.uniform(16, 34); segs.append((side, Z, Z + L, Hb, rr.choice([(186, 104, 78), (160, 96, 92), (196, 150, 112), (150, 120, 128), (172, 128, 96)])))
            Z += L
    for side, Z0, Z1, Hb, col in sorted(segs, key=lambda s: -s[1]):   # far first
        X = side * FACADE; lit = side < 0   # left facades catch the low sun
        base = col if lit else shade(col, 0.8)
        fz = fog(base, Z0); w = lw(Z0)
        c.poly([proj(X, Hb, Z0), proj(X, Hb, Z1), proj(X, 0, Z1), proj(X, 0, Z0)], fz, w)
        if Z0 < 140:
            for yy in range(3, int(Hb), 2):   # brick courses
                c.line([proj(X, yy, Z0), proj(X, yy, Z1)], w * 0.3, fog(shade(base, 0.9), Z0))
        c.poly([proj(X, Hb, Z0), proj(X, Hb, Z1), proj(X, Hb - 0.8, Z1), proj(X, Hb - 0.8, Z0)], fog(shade(base, 0.6), Z0), w * 0.6)
        c.poly([proj(X, 3.6, Z0 + 0.6), proj(X, 3.6, Z1 - 0.6), proj(X, 0, Z1 - 0.6), proj(X, 0, Z0 + 0.6)], fog((96, 120, 150), Z0), w * 0.7)
        if Z0 < 120:
            for zz in (Z0 + 0.6 + (Z1 - Z0) * 0.3, Z0 + 0.6 + (Z1 - Z0) * 0.65): c.line([proj(X, 3.5, zz), proj(X, 0, zz)], w * 0.6)   # window frames
            c.poly([proj(X, 2.6, Z0 + 2.0), proj(X, 2.6, Z0 + 3.2), proj(X, 0, Z0 + 3.2), proj(X, 0, Z0 + 2.0)], fog((110, 74, 52), Z0), w * 0.6)   # door
            c.line([proj(X, 3.2, Z0 + 4), proj(X, 1.6, Z0 + 6)], w * 1.5, (200, 220, 240, 110))   # glass glint
        sc = rr.choice([(210, 70, 60), (60, 140, 100), (230, 180, 60), (70, 110, 190)])
        c.poly([proj(X, 4.4, Z0 + 1.2), proj(X, 4.4, Z1 - 1.2), proj(X, 3.7, Z1 - 1.2), proj(X, 3.7, Z0 + 1.2)], fog(sc, Z0), w * 0.6)
        nz = int((Z1 - Z0 - 1.5) / 3.2)
        for i in range(nz):
            za = Z0 + 1.2 + i * 3.2; zb = za + 1.4
            y = 6.0
            while y + 1.8 < Hb - 1.2:
                on = rr.random() < 0.33
                wc = (255, 210, 130) if on else (64, 76, 108)
                c.poly([proj(X, y + 1.8, za), proj(X, y + 1.8, zb), proj(X, y, zb), proj(X, y, za)], fog(wc, za), w * 0.45)
                y += 3.4
def shadow(c, X, Z, r):
    a, b = proj(X - r, 0, Z), proj(X + r, 0, Z + r * 1.4)
    c.d.ellipse([P(a[0], b[1] - 2), P(b[0], a[1] + 2)], fill=(40, 20, 40, 70))
def lamp(c, X, Z):
    w = lw(Z); top = proj(X, 6.2, Z); bot = proj(X, 0, Z); arm = proj(X - math.copysign(1.4, X), 6.4, Z)
    c.line([bot, top], max(2, ppm(Z) * 0.16), fog((50, 55, 66), Z)); c.line([top, arm], max(2, ppm(Z) * 0.12), fog((50, 55, 66), Z))
    r = max(3, ppm(Z) * 0.32); c.ell(arm[0], arm[1] + r * 0.4, r, r * 0.6, (255, 236, 178), w * 0.6)
    c.d.ellipse([P(arm[0] - r * 4, arm[1] - r * 3), P(arm[0] + r * 4, arm[1] + r * 5)], fill=(255, 220, 150, 28))
def tree(c, X, Z):
    w = lw(Z); k = ppm(Z); shadow(c, X, Z, 1.6)
    c.line([proj(X, 0, Z), proj(X, 3.2, Z)], max(2, k * 0.32), fog((110, 76, 50), Z))
    for dx, dy, r, col in ((-0.9, 4.2, 1.6, (86, 136, 78)), (0.9, 4.4, 1.7, (96, 146, 84)), (0, 5.4, 1.8, (112, 164, 92))):
        cx, cy = proj(X + dx, dy, Z); c.ell(cx, cy, r * k, r * k * 0.9, fog(col, Z), w)
def car(c, X, Z, col):
    """rear view of a stopped car: 1.8 m wide, 1.45 m tall, standing on the road"""
    w = lw(Z); shadow(c, X, Z, 1.1)
    x0, x1 = X - 0.9, X + 0.9
    c.poly([proj(x0, 0.35, Z), proj(x1, 0.35, Z), proj(x1, 0.95, Z), proj(x0, 0.95, Z)], fog(col, Z), w)
    c.poly([proj(x0 + 0.15, 0.95, Z), proj(x1 - 0.15, 0.95, Z), proj(x1 - 0.32, 1.45, Z), proj(x0 + 0.32, 1.45, Z)], fog(col, Z), w)
    c.poly([proj(x0 + 0.26, 1.0, Z), proj(x1 - 0.26, 1.0, Z), proj(x1 - 0.38, 1.38, Z), proj(x0 + 0.38, 1.38, Z)], fog((120, 170, 205), Z), w * 0.6)
    for sx in (x0 + 0.12, x1 - 0.32): c.poly([proj(sx, 0.7, Z), proj(sx + 0.2, 0.7, Z), proj(sx + 0.2, 0.85, Z), proj(sx, 0.85, Z)], (240, 60, 50), 0)
    for wx in (x0 + 0.1, x1 - 0.35): c.poly([proj(wx, 0, Z), proj(wx + 0.25, 0, Z), proj(wx + 0.25, 0.38, Z), proj(wx, 0.38, Z)], (40, 40, 46), w * 0.6)
    if col == (246, 196, 50): c.poly([proj(X - 0.3, 1.45, Z), proj(X + 0.3, 1.45, Z), proj(X + 0.3, 1.62, Z), proj(X - 0.3, 1.62, Z)], (250, 250, 240), w * 0.5)
def person(c, X, Z, shirt, hair, pose, seed):
    """1.75 m figure standing ON the pavement at (X, Z). pose: 'phone' (staring down at a dead phone) or 'up' (holding it up for signal)"""
    w = lw(Z); k = ppm(Z); shadow(c, X, Z, 0.35)
    legc = fog((52, 58, 84), Z)
    for sg in (-1, 1): c.line([proj(X + sg * 0.1, 0.85, Z), proj(X + sg * 0.12, 0.02, Z)], max(1.5, k * 0.13), legc)
    for sg in (-1, 1): a = proj(X + sg * 0.12, 0.04, Z); c.ell(a[0] + sg * k * 0.04, a[1], k * 0.09, k * 0.05, fog((235, 235, 235), Z), w * 0.5)
    c.poly([proj(X - 0.21, 1.42, Z), proj(X + 0.21, 1.42, Z), proj(X + 0.24, 0.82, Z), proj(X - 0.24, 0.82, Z)], fog(shirt, Z), w * 0.8)
    c.poly([proj(X + 0.02, 1.42, Z), proj(X + 0.21, 1.42, Z), proj(X + 0.24, 0.82, Z), proj(X + 0.04, 0.82, Z)], fog(shade(shirt, 0.78), Z), 0)
    hx, hy = proj(X, 1.6, Z); hr = 0.19 * k
    if pose == "up":
        hand = proj(X + 0.3, 2.0, Z); c.line([proj(X + 0.18, 1.38, Z), proj(X + 0.32, 1.65, Z), hand], max(1.5, k * 0.1), fog(shirt, Z))
        c.poly([(hand[0] - k * 0.05, hand[1] - k * 0.16), (hand[0] + k * 0.05, hand[1] - k * 0.16), (hand[0] + k * 0.05, hand[1]), (hand[0] - k * 0.05, hand[1])], (30, 30, 40), w * 0.4)
        c.line([proj(X - 0.18, 1.38, Z), proj(X - 0.26, 1.0, Z)], max(1.5, k * 0.1), fog(shirt, Z))
        look = -0.3
    else:
        ph = proj(X, 1.2, Z)
        for sg in (-1, 1): c.line([proj(X + sg * 0.18, 1.38, Z), proj(X + sg * 0.2, 1.12, Z), (ph[0] + sg * k * 0.04, ph[1])], max(1.5, k * 0.1), fog(shirt, Z))
        c.poly([(ph[0] - k * 0.06, ph[1] - k * 0.1), (ph[0] + k * 0.06, ph[1] - k * 0.1), (ph[0] + k * 0.06, ph[1] + k * 0.02), (ph[0] - k * 0.06, ph[1] + k * 0.02)], (30, 30, 40), w * 0.4)
        look = 0.5
    c.ell(hx, hy, hr, hr, fog((250, 246, 240), Z * 0.6), w * 0.8)
    c.d.chord([P(hx - hr, hy - hr), P(hx + hr, hy + hr)], 180, 360, fill=fog(hair, Z) + (255,))
    if k > 25:
        for sg in (-1, 1): c.ell(hx + sg * hr * 0.35, hy + hr * (0.1 + look * 0.3), hr * 0.12, hr * 0.12, INK, 0)
def hero(c, x, y, s):
    """our character close-up: white round head, black hair, TEAL hoodie, shocked at a NO INTERNET phone"""
    TEAL = (40, 160, 160)
    c.poly([(x - 240 * s, y + 470 * s), (x - 205 * s, y + 40 * s), (x + 205 * s, y + 40 * s), (x + 240 * s, y + 470 * s)], TEAL, 7)
    c.poly([(x + 30 * s, y + 40 * s), (x + 205 * s, y + 40 * s), (x + 240 * s, y + 470 * s), (x + 50 * s, y + 470 * s)], shade(TEAL, 0.78), 0)
    c.d.line([P(x - 205 * s, y + 40 * s), P(x - 240 * s, y + 470 * s)], fill=(255, 205, 140), width=int(8 * s * SS))
    c.poly([(x - 95 * s, y + 40 * s), (x + 95 * s, y + 40 * s), (x + 62 * s, y + 125 * s), (x - 62 * s, y + 125 * s)], shade(TEAL, 0.6), 5)
    for sg in (-1, 1): c.line([(x + sg * 40 * s, y + 125 * s), (x + sg * 48 * s, y + 235 * s)], 6, (235, 235, 235))
    c.line([(x - 120 * s, y + 520 * s), (x - 150 * s, y + 330 * s)], 74 * s, INK); c.line([(x - 120 * s, y + 520 * s), (x - 150 * s, y + 330 * s)], 60 * s, TEAL)
    px0, py0, px1, py1 = x - 250 * s, y + 90 * s, x - 70 * s, y + 360 * s
    c.d.rounded_rectangle([P(px0, py0), P(px1, py1)], radius=24 * s * SS, fill=(30, 30, 40), outline=INK, width=6 * SS)
    c.d.rounded_rectangle([P(px0 + 14 * s, py0 + 18 * s), P(px1 - 14 * s, py1 - 18 * s)], radius=14 * s * SS, fill=(245, 245, 250))
    cx, cy = (px0 + px1) / 2, py0 + 100 * s
    for r in (58, 38, 18): c.d.arc([P(cx - r * s, cy - r * s), P(cx + r * s, cy + r * s)], 220, 320, fill=(150, 150, 160), width=int(8 * s * SS))
    c.ell(cx, cy + 4 * s, 7 * s, 7 * s, (150, 150, 160), 0); c.line([(cx - 52 * s, cy - 52 * s), (cx + 48 * s, cy + 24 * s)], 10 * s, (225, 50, 45))
    f = ImageFont.truetype(FONT, int(19 * s * SS)); c.d.text(P(cx, cy + 82 * s), "NO", font=f, fill=(225, 50, 45), anchor="mm"); c.d.text(P(cx, cy + 112 * s), "INTERNET", font=f, fill=(225, 50, 45), anchor="mm")
    c.ell(x - 150 * s, py1 - 5 * s, 52 * s, 40 * s, (250, 246, 240), 5)
    c.ell(x, y - 120 * s, 176 * s, 170 * s, (252, 249, 244), 8)
    c.d.chord([P(x - 30 * s, y - 285 * s), P(x + 176 * s, y + 48 * s)], 290, 70, fill=(234, 228, 224))
    c.d.arc([P(x - 170 * s, y - 284 * s), P(x + 170 * s, y + 44 * s)], 150, 240, fill=(255, 210, 150), width=int(12 * s * SS))
    hp = [(x + math.cos(math.radians(a)) * 180 * s, y - 120 * s + math.sin(math.radians(a)) * 176 * s) for a in range(172, 369, 8)]
    hp += [(x + 150 * s, y - 172 * s), (x + 95 * s, y - 212 * s), (x + 60 * s, y - 188 * s), (x + 10 * s, y - 222 * s), (x - 40 * s, y - 192 * s), (x - 95 * s, y - 225 * s), (x - 150 * s, y - 172 * s)]
    c.poly(hp, (30, 28, 34), 6)
    for sg in (-1, 1):
        ex = x + sg * 62 * s - 12 * s; c.ell(ex, y - 108 * s, 30 * s, 36 * s, (255, 255, 255), 5); c.ell(ex - 12 * s, y - 94 * s, 12 * s, 12 * s, INK, 0)
        c.line([(ex - 32 * s, y - 172 * s - sg * 6 * s), (ex + 28 * s, y - 180 * s + sg * 6 * s)], 9 * s)
    c.ell(x - 12 * s, y - 8 * s, 26 * s, 34 * s, (90, 30, 40), 6)
    c.d.polygon([P(x + 148 * s, y - 160 * s), P(x + 164 * s, y - 122 * s), P(x + 132 * s, y - 122 * s)], fill=(140, 200, 245))
def grade(im):
    im = im.resize((W, H), Image.LANCZOS)
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    for k in range(40): dv.ellipse([-300 + k * 12, -200 + k * 8, W + 300 - k * 12, H + 200 - k * 8], fill=int(k * 6.3))
    im = Image.composite(im, Image.new("RGB", (W, H), (40, 20, 40)), v.filter(ImageFilter.GaussianBlur(60)).point(lambda p: min(255, p + 95)))
    return Image.blend(im, Image.new("RGB", (W, H), (255, 170, 90)), 0.06)
def title(im, t1, t2):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 60); w1 = d.textlength(t1 + "  ", font=f); w2 = d.textlength(t2, font=f)
    d.rounded_rectangle([60, 50, 120 + w1 + w2, 140], radius=20, fill=(20, 20, 30))
    d.text((90, 95), t1, font=f, fill=(255, 226, 70), anchor="lm"); d.text((90 + w1, 95), t2, font=f, fill=(255, 255, 255), anchor="lm")
def scene():
    c = C(); sky(c)
    for bx, bh in ((900, 120), (935, 170), (975, 140), (1010, 160), (1045, 110)):
        c.poly([(bx - 16, HY - bh), (bx + 16, HY - bh), (bx + 16, HY + 2), (bx - 16, HY + 2)], (214, 156, 160), 0)
    ground(c); buildings(c)
    rr = random.Random(11); objs = []
    for Z in range(10, 160, 16):
        for sg in (-1, 1): objs.append((Z, "lamp", sg * (CURB + 0.4)))
    TZ = list(range(18, 160, 16))
    for Z in TZ:
        for sg in (-1, 1): objs.append((Z, "tree", sg * (CURB + 1.4)))
    for X, Z, col in ((2.5, 22, (246, 196, 50)), (-2.5, 34, (225, 225, 230)), (2.5, 55, (70, 110, 180)), (-2.5, 80, (246, 196, 50)), (2.5, 110, (190, 60, 50))):
        objs.append((Z, "car", X, col))   # every car in a lane, never on the pavement
    shirts = [(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150), (235, 235, 235), (90, 90, 100)]
    hairs = [(30, 28, 34), (120, 80, 50), (230, 200, 120), (170, 90, 50)]
    placed = []
    while len(placed) < 26:
        sg = rr.choice((-1, 1)); X = sg * rr.uniform(CURB + 0.5, FACADE - 0.6); Z = rr.uniform(6.5, 45)
        if abs(abs(X) - (CURB + 1.4)) < 0.8 and any(abs(Z - tz) < 1.2 for tz in TZ): continue   # not inside a tree
        if any(abs(X - px) < 0.7 and abs(Z - pz) < 1.0 for px, pz in placed): continue        # no two people in one spot
        placed.append((X, Z)); objs.append((Z, "person", X, rr.choice(shirts), rr.choice(hairs), rr.choice(["phone", "phone", "up"]), len(placed)))
    for o in sorted(objs, key=lambda o: -o[0]):
        if o[1] == "lamp": lamp(c, o[2], o[0])
        elif o[1] == "tree": tree(c, o[2], o[0])
        elif o[1] == "car": car(c, o[2], o[0], o[3])
        else: person(c, o[2], o[0], o[3], o[4], o[5], o[6])
    hero(c, 430, 640, 1.22)
    im = grade(c.im); title(im, "DAY 1", "NO SIGNAL"); return im
if __name__ == "__main__":
    out = os.environ.get("OUT", "/home/claude/style_hh.png"); scene().save(out); print(out)
