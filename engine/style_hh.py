"""Style test v3 (6 Dec 2026): illustrated look for long 'Day 1 to Day 365' videos.
World-space street (metres -> perspective), camera standing on the LEFT pavement. Fixes from the owner's review of v2:
full-body hero standing on the pavement, phone held in a real hand, clean face (no cut cheek, hair fits the head, eyes on the phone),
one light source (sun at the end of the street = backlight + rim light, shadows fall toward camera),
right-hand traffic (left lane oncoming = front views, right lane = rear views) + traffic lights at the crossing,
varied trees, varied crowd (heights, hair, clothes, poses) with no overlaps, real shop fronts (riser, glass, mullions, door,
awning, sign text in perspective), framed windows with curtains, a real skyline, street furniture, textured road, smooth sky, title separator."""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, SS = 1920, 1080, 2
INK = (28, 24, 30)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "pm.woff")
HY, F, CAMH, CAMX = 520, 1000, 1.6, -5.8
ROAD, CURB, FACADE = 5.0, 5.25, 9.5
SUN = (1090, 470)
TT = 0.0   # animation time (s)
LITP = 0.3  # share of lit windows (0 = power cut)
LAMPON = True
WARM = (255, 206, 140)
def proj(X, Y, Z): return (960 + F * (X - CAMX) / Z, HY + F * (CAMH - Y) / Z)
def ppm(Z): return F / Z
def P(x, y): return (x * SS, y * SS)
def mix(a, b, u): u = max(0, min(1, u)); return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
def shade(c, k=0.75): return tuple(int(v * k) for v in c)
HAZE = (236, 168, 150)
def fog(col, Z): return mix(col, HAZE, min(0.8, max(0, (Z - 10) / 240)))
def lw(Z): return max(1.0, min(5.0, 55 / Z))
class C:
    def __init__(s): s.im = Image.new("RGB", (W * SS, H * SS)); s.d = ImageDraw.Draw(s.im, "RGBA")
    def poly(s, pts, fill, w=4, out=INK):
        s.d.polygon([P(*q) for q in pts], fill=fill)
        if w: s.d.line([P(*q) for q in pts + [pts[0]]], fill=out, width=max(1, int(w * SS)), joint="curve")
    def ell(s, x, y, rx, ry, fill, w=4): s.d.ellipse([P(x - rx, y - ry), P(x + rx, y + ry)], fill=fill, outline=INK if w else None, width=max(1, int(w * SS)))
    def line(s, pts, w, col=INK): s.d.line([P(*q) for q in pts], fill=col, width=max(1, int(w * SS)), joint="curve")
    def limb(s, pts, w, col, ow):
        s.line(pts, w + 2 * ow, INK); s.line(pts, w, col)
        for q in (pts[0], pts[-1]): s.ell(q[0], q[1], w / 2, w / 2, col, 0)
def find_coeffs(dst, src):
    A = []
    for (x, y), (X, Y) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    return np.linalg.solve(np.array(A, float), np.array(src, float).reshape(8)).tolist()
def persp_text(c, quad, txt, col, bg):
    f = ImageFont.truetype(FONT, 90); tw = int(f.getlength(txt)) + 60
    src = Image.new("RGBA", (tw, 130), bg + (255,)); ImageDraw.Draw(src).text((tw / 2, 65), txt, font=f, fill=col, anchor="mm")
    q = [P(*p) for p in quad]; x0, y0 = min(p[0] for p in q), min(p[1] for p in q); x1, y1 = max(p[0] for p in q), max(p[1] for p in q)
    bw, bh = int(x1 - x0) + 2, int(y1 - y0) + 2
    if bw < 6 or bh < 4: return
    co = find_coeffs([(p[0] - x0, p[1] - y0) for p in q], [(0, 0), (tw, 0), (tw, 130), (0, 130)])
    out = src.transform((bw, bh), Image.PERSPECTIVE, co, Image.BICUBIC)
    c.im.paste(out, (int(x0), int(y0)), out)
def sky(c):
    w, h = W * SS, (HY + 60) * SS
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = yy / h
    top, mid, bot = np.array((60, 80, 152)), np.array((232, 134, 112)), np.array((255, 206, 150))
    a = np.clip(u / 0.62, 0, 1)[..., None]; b = np.clip((u - 0.62) / 0.38, 0, 1)[..., None]
    col = np.where(u[..., None] < 0.62, top + (mid - top) * a, mid + (bot - mid) * b)
    d = np.sqrt((xx - SUN[0] * SS) ** 2 + ((yy - SUN[1] * SS) * 1.4) ** 2) / (SS * 520)
    g = np.clip(1 - d, 0, 1)[..., None] ** 2
    col = col + (np.array((255, 236, 190)) - col) * g * 0.85
    c.im.paste(Image.fromarray(col.astype(np.uint8)), (0, 0))
    c.ell(SUN[0], SUN[1], 58, 58, (255, 246, 214), 0)
    for cx, cy, s in ((300, 150, 1.3), (1560, 110, 1.0), (1250, 260, 0.6), (620, 300, 0.5)):
        for dx, dy, r in ((-90, 10, 55), (-30, -15, 70), (45, -5, 60), (100, 15, 45)): c.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.7, (255, 210, 196), 0)
        c.d.ellipse([P(cx - 150 * s, cy + 5 * s), P(cx + 150 * s, cy + 40 * s)], fill=(214, 150, 160, 120))
def skyline(c):
    rr = random.Random(21)
    for k in range(26):
        Z = rr.uniform(330, 480); X = rr.uniform(-70, 60); wdt = rr.uniform(10, 26); Hb = rr.uniform(40, 150)
        base = rr.choice([(150, 110, 130), (170, 120, 125), (130, 105, 130)])
        col = fog(base, Z + 60)
        c.poly([proj(X - wdt / 2, Hb, Z), proj(X + wdt / 2, Hb, Z), proj(X + wdt / 2, 0, Z), proj(X - wdt / 2, 0, Z)], col, 1)
        if rr.random() < 0.4: c.line([proj(X, Hb, Z), proj(X, Hb + 18, Z)], 1.5, col)
        if rr.random() < 0.5: c.poly([proj(X - wdt / 4, Hb + 10, Z), proj(X + wdt / 4, Hb + 10, Z), proj(X + wdt / 4, Hb, Z), proj(X - wdt / 4, Hb, Z)], col, 1)
        for j in range(int(Hb / 8)):
            if rr.random() < 0.4:
                p = proj(X + rr.uniform(-wdt / 2.6, wdt / 2.6), 4 + j * 8, Z); c.d.rectangle([P(p[0] - 1, p[1] - 1), P(p[0] + 1, p[1] + 1)], fill=(255, 222, 160, 200))
def ground(c):
    Zn, Zf = 1.6, 420
    def quad(x0, x1, col): c.poly([proj(x0, 0, Zf), proj(x1, 0, Zf), proj(x1, 0, Zn), proj(x0, 0, Zn)], col, 0)
    quad(-FACADE, -CURB, (178, 164, 156)); quad(CURB, FACADE, (170, 156, 150)); quad(-ROAD, ROAD, (104, 98, 110))
    quad(-CURB, -ROAD, (206, 196, 186)); quad(ROAD, CURB, (206, 196, 186))
    rr = random.Random(4)
    for Z in np.arange(2.0, 150, 1.5):
        for sg in (-1, 1): c.line([proj(sg * CURB, 0, Z), proj(sg * FACADE, 0, Z)], lw(Z) * 0.45, (148, 136, 130, 130))
    for X in (-8.0, -6.6, 6.6, 8.0):
        c.line([proj(X, 0, 2.0), proj(X, 0, 150)], 1.0, (148, 136, 130, 110))
    for k in range(300):
        Z = 2.5 + rr.random() ** 2 * 60; X = rr.uniform(-ROAD + 0.2, ROAD - 0.2); r = 0.08 * ppm(Z)
        a = proj(X, 0, Z); c.d.ellipse([P(a[0] - r, a[1] - r * 0.4), P(a[0] + r, a[1] + r * 0.4)], fill=rr.choice([(88, 82, 94, 120), (130, 124, 134, 110)]))
    for X0, Z0, L in ((1.2, 9, 3), (-3.0, 20, 4)):
        c.poly([proj(X0, 0, Z0), proj(X0 + 1.6, 0, Z0), proj(X0 + 1.6, 0, Z0 + L), proj(X0, 0, Z0 + L)], (92, 88, 100), lw(Z0) * 0.4)
    m = proj(2.2, 0, 12); c.ell(m[0], m[1], 0.35 * ppm(12), 0.35 * ppm(12) * 0.2, (74, 70, 80), 1.5)
    for k in range(40):
        Z0 = 2 + k * 9
        if Z0 > 320: break
        c.poly([proj(-0.08, 0, Z0), proj(0.08, 0, Z0), proj(0.08, 0, Z0 + 3), proj(-0.08, 0, Z0 + 3)], (250, 236, 196), 0)
    for sg in (-1, 1): c.poly([proj(sg * (ROAD - 0.35), 0, 2), proj(sg * (ROAD - 0.25), 0, 2), proj(sg * (ROAD - 0.25), 0, 320), proj(sg * (ROAD - 0.35), 0, 320)], (226, 222, 214), 0)
    for k in range(8):
        x0 = -ROAD + 0.4 + k * 1.2
        c.poly([proj(x0, 0, 16), proj(x0 + 0.6, 0, 16), proj(x0 + 0.6, 0, 19), proj(x0, 0, 19)], (238, 232, 222), 0)
    for Z in np.arange(2, 150, 1.0):
        for sg in (-1, 1): c.line([proj(sg * ROAD, 0, Z), proj(sg * CURB, 0, Z)], lw(Z) * 0.4, (170, 162, 154, 160))
SIGNS = ["CAFE", "PHONES", "MARKET", "PIZZA", "BOOKS", "LAUNDRY", "DELI", "SHOES", "BAKERY", "PHARMACY"]
def buildings(c):
    rr = random.Random(5); segs = []
    for side in (-1, 1):
        Z = 2.0
        while Z < 270:
            L = rr.uniform(14, 24); Hb = rr.uniform(17, 34)
            segs.append((side, Z, Z + L, Hb, rr.choice([(176, 98, 76), (150, 92, 90), (188, 144, 108), (140, 114, 124), (164, 122, 92), (120, 120, 136)]), rr.random()))
            Z += L
    for side, Z0, Z1, Hb, base, seed in sorted(segs, key=lambda s: -s[1]):
        r2 = random.Random(int(seed * 1e6)); X = side * FACADE; w = lw(Z0)
        bc = shade(base, 0.86)
        c.poly([proj(X, Hb, Z0), proj(X, Hb, Z1), proj(X, 0, Z1), proj(X, 0, Z0)], fog(bc, Z0), w)
        c.d.polygon([P(*proj(X, Hb, Z0)), P(*proj(X, Hb, Z1)), P(*proj(X, Hb * 0.62, Z1)), P(*proj(X, Hb * 0.62, Z0))], fill=WARM + (40,))
        if Z0 < 130:
            for yy in np.arange(5.0, Hb - 1, 1.1): c.line([proj(X, yy, Z0), proj(X, yy, Z1)], max(0.6, w * 0.22), fog(shade(bc, 0.92), Z0) + (150,))
        c.poly([proj(X, Hb + 0.4, Z0), proj(X, Hb + 0.4, Z1), proj(X, Hb - 0.7, Z1), proj(X, Hb - 0.7, Z0)], fog(shade(bc, 0.62), Z0), w * 0.6)
        c.line([proj(X, 4.6, Z0), proj(X, 4.6, Z1)], w * 1.2, fog(shade(bc, 0.6), Z0))
        zA, zB = Z0 + 0.8, Z1 - 0.8
        c.poly([proj(X, 0.6, zA), proj(X, 0.6, zB), proj(X, 0, zB), proj(X, 0, zA)], fog(shade(bc, 0.55), Z0), w * 0.6)
        glass = fog((84, 104, 130), Z0)
        c.poly([proj(X, 3.3, zA), proj(X, 3.3, zB), proj(X, 0.6, zB), proj(X, 0.6, zA)], glass, w * 0.7)
        if Z0 < 120:
            for k in range(3):
                yy = 1.2 + k * 0.6; c.line([proj(X, yy, zA + 0.3), proj(X, yy, zB - 0.3)], w * 0.5, fog((66, 80, 102), Z0))
            n = max(2, int((zB - zA) / 2.6))
            for k in range(1, n): zz = zA + (zB - zA) * k / n; c.line([proj(X, 3.3, zz), proj(X, 0.6, zz)], w * 0.7)
            dz = zA + 1.0; c.poly([proj(X, 2.5, dz), proj(X, 2.5, dz + 1.1), proj(X, 0, dz + 1.1), proj(X, 0, dz)], fog((112, 74, 50), Z0), w * 0.6)
            c.d.polygon([P(*proj(X, 3.2, zA + 2.6)), P(*proj(X, 3.2, zA + 3.4)), P(*proj(X, 0.8, zA + 5.0)), P(*proj(X, 0.8, zA + 4.2))], fill=(220, 236, 250, 60))
            ac = r2.choice([(200, 64, 56), (52, 120, 90), (60, 96, 170), (220, 170, 50)])
            n = 8
            for k in range(n):
                za, zb = zA + (zB - zA) * k / n, zA + (zB - zA) * (k + 1) / n
                col = fog(ac if k % 2 == 0 else (240, 232, 220), Z0)
                c.poly([proj(X, 3.65, za), proj(X, 3.65, zb), proj(X - side * 1.3, 3.0, zb), proj(X - side * 1.3, 3.0, za)], col, 0)
            c.poly([proj(X, 3.65, zA), proj(X, 3.65, zB), proj(X - side * 1.3, 3.0, zB), proj(X - side * 1.3, 3.0, zA)], None, w * 0.7)
            sq = [proj(X, 4.45, zA + 0.5), proj(X, 4.45, zB - 0.5), proj(X, 3.75, zB - 0.5), proj(X, 3.75, zA + 0.5)]
            c.poly(sq, fog((40, 40, 48), Z0), w * 0.6)
            if Z0 < 70:
                tq = sq if side > 0 else [sq[1], sq[0], sq[3], sq[2]]
                persp_text(c, [tq[1], tq[0], tq[3], tq[2]] if side > 0 else sq, r2.choice(SIGNS), (255, 226, 150), fog((40, 40, 48), Z0))
        nz = int((Z1 - Z0 - 1.6) / 3.0)
        for i in range(nz):
            za = Z0 + 1.2 + i * 3.0; zb = za + 1.3; y = 5.4
            while y + 1.8 < Hb - 1.2:
                lit = r2.random() < LITP; wc = (255, 208, 132) if lit else (66, 80, 112)
                q = [proj(X, y + 1.8, za), proj(X, y + 1.8, zb), proj(X, y, zb), proj(X, y, za)]
                c.poly(q, fog(wc, za), w * 0.5)
                if za < 110:
                    zm = (za + zb) / 2; c.line([proj(X, y + 1.8, zm), proj(X, y, zm)], w * 0.35); c.line([proj(X, y + 0.9, za), proj(X, y + 0.9, zb)], w * 0.35)
                    c.poly([proj(X, y, za - 0.15), proj(X, y, zb + 0.15), proj(X, y - 0.15, zb + 0.15), proj(X, y - 0.15, za - 0.15)], fog(shade(bc, 0.7), za), w * 0.3)
                    rv = r2.random()
                    if rv < 0.25: c.poly([proj(X, y + 1.8, za), proj(X, y + 1.8, za + 0.45), proj(X, y + 0.3, za + 0.3), proj(X, y + 0.3, za)], fog(r2.choice([(200, 90, 90), (110, 150, 200), (220, 200, 120)]), za), w * 0.3)
                y += 3.2
        if Z0 < 120 and r2.random() < 0.6:
            ze = Z0 + (Z1 - Z0) * 0.55
            for yy in np.arange(8.0, Hb - 3, 3.2): c.line([proj(X, yy, ze), proj(X, yy, ze + 2.8)], w * 0.8, (44, 42, 50))
            c.line([proj(X, 8.0, ze + 0.2), proj(X, Hb - 4, ze + 2.6)], w * 0.5, (44, 42, 50))
def shadow(c, X, Z, r, L=None):
    L = L or r * 2.2
    if Z - L < 0.8: L = max(0.2, Z - 0.8)
    pts = [proj(X + r * math.cos(a), 0, Z - L / 2 + L / 2 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16)]
    c.d.polygon([P(*q) for q in pts], fill=(50, 26, 46, 55))
def lamp(c, X, Z):
    k = ppm(Z); w = lw(Z); col = fog((48, 54, 64), Z)
    top = proj(X, 6.0, Z); arm = proj(X - math.copysign(1.3, X), 6.2, Z)
    c.limb([proj(X, 0, Z), top], max(1.5, k * 0.13), col, w * 0.3); c.limb([top, arm], max(1.2, k * 0.09), col, w * 0.3)
    r = max(2.5, k * 0.28); c.ell(arm[0], arm[1] + r * 0.4, r, r * 0.55, (255, 238, 186) if LAMPON else (90, 90, 100), w * 0.5)
def traffic_light(c, X, Z):
    k = ppm(Z); w = lw(Z); col = fog((40, 44, 52), Z)
    c.limb([proj(X, 0, Z), proj(X, 3.2, Z)], max(1.5, k * 0.1), col, w * 0.3)
    q = [proj(X - 0.18, 4.0, Z), proj(X + 0.18, 4.0, Z), proj(X + 0.18, 3.0, Z), proj(X - 0.18, 3.0, Z)]; c.poly(q, col, w * 0.6)
    for j, lc in enumerate(((235, 60, 50), (90, 70, 40), (40, 70, 50))):
        p = proj(X, 3.82 - j * 0.32, Z); c.ell(p[0], p[1], 0.11 * k, 0.11 * k, lc, w * 0.3)
    p = proj(X, 3.82, Z); c.d.ellipse([P(p[0] - 0.4 * k, p[1] - 0.4 * k), P(p[0] + 0.4 * k, p[1] + 0.4 * k)], fill=(255, 80, 60, 40))
def tree(c, X, Z, s, cols):
    k = ppm(Z); w = lw(Z); shadow(c, X, Z, 1.3 * s)
    c.poly([proj(X - 0.6, 0.02, Z), proj(X + 0.6, 0.02, Z), proj(X + 0.6, 0.02, Z + 1.2), proj(X - 0.6, 0.02, Z + 1.2)], fog((120, 100, 80), Z), w * 0.3)
    c.limb([proj(X, 0, Z), proj(X, 3.0 * s, Z)], max(1.5, k * 0.26 * s), fog((106, 74, 50), Z), w * 0.3)
    c.limb([proj(X, 2.6 * s, Z), proj(X - 0.7 * s, 3.5 * s, Z)], max(1, k * 0.12 * s), fog((106, 74, 50), Z), w * 0.3)
    rr = random.Random(int(Z * 100 + X * 7))
    for j in range(rr.randint(4, 6)):
        dx, dy, r = rr.uniform(-1.0, 1.0) * s + 0.07 * math.sin(TT * 1.3 + Z + j), rr.uniform(3.6, 5.4) * s, rr.uniform(1.0, 1.6) * s
        p = proj(X + dx, dy, Z); col = fog(cols[j % len(cols)], Z)
        c.ell(p[0], p[1], r * k, r * k * 0.88, col, w * 0.8)
        c.d.chord([P(p[0] - r * k * 0.9, p[1] - r * k * 0.8), P(p[0] + r * k * 0.9, p[1] + r * k * 0.8)], 200, 320, fill=WARM + (45,))
def bench(c, X, Z):
    k = ppm(Z); w = lw(Z); col = fog((120, 82, 52), Z); dark = fog((50, 50, 58), Z)
    for zz in (Z, Z + 1.8): c.line([proj(X, 0, zz), proj(X, 0.45, zz)], max(1, ppm(zz) * 0.06), dark)
    c.poly([proj(X - 0.25, 0.47, Z), proj(X - 0.25, 0.47, Z + 1.8), proj(X + 0.25, 0.42, Z + 1.8), proj(X + 0.25, 0.42, Z)], col, w * 0.5)
    sb = math.copysign(0.28, X)
    c.poly([proj(X + sb, 0.95, Z), proj(X + sb, 0.95, Z + 1.8), proj(X + sb, 0.6, Z + 1.8), proj(X + sb, 0.6, Z)], col, w * 0.5)
def bin_(c, X, Z):
    w = lw(Z); col = fog((60, 90, 70), Z); shadow(c, X, Z, 0.3)
    c.poly([proj(X - 0.28, 0.95, Z), proj(X + 0.28, 0.95, Z), proj(X + 0.24, 0, Z), proj(X - 0.24, 0, Z)], col, w * 0.6)
    c.poly([proj(X - 0.31, 1.02, Z), proj(X + 0.31, 1.02, Z), proj(X + 0.31, 0.92, Z), proj(X - 0.31, 0.92, Z)], shade(col, 0.7), w * 0.5)
def hydrant(c, X, Z):
    k = ppm(Z); w = lw(Z); col = fog((200, 56, 46), Z)
    c.poly([proj(X - 0.13, 0.62, Z), proj(X + 0.13, 0.62, Z), proj(X + 0.15, 0, Z), proj(X - 0.15, 0, Z)], col, w * 0.5)
    p = proj(X, 0.66, Z); c.ell(p[0], p[1], 0.15 * k, 0.09 * k, col, w * 0.5)
    for sg in (-1, 1): q = proj(X + sg * 0.2, 0.42, Z); c.ell(q[0], q[1], 0.07 * k, 0.06 * k, col, w * 0.4)
def bus_stop(c, X, Z):
    w = lw(Z); frame = fog((60, 64, 72), Z); sb = math.copysign(1.0, X)
    for zz in (Z, Z + 3.5): c.line([proj(X, 0, zz), proj(X, 2.5, zz)], max(1, ppm(zz) * 0.06), frame)
    c.d.polygon([P(*proj(X, 2.4, Z)), P(*proj(X, 2.4, Z + 3.5)), P(*proj(X, 0.3, Z + 3.5)), P(*proj(X, 0.3, Z))], fill=(190, 220, 240, 70))
    c.poly([proj(X - sb * 1.2, 2.6, Z), proj(X - sb * 1.2, 2.6, Z + 3.5), proj(X, 2.5, Z + 3.5), proj(X, 2.5, Z)], fog((70, 76, 86), Z), w * 0.6)
    c.line([proj(X - sb * 1.4, 0, Z - 0.6), proj(X - sb * 1.4, 2.9, Z - 0.6)], max(1, ppm(Z) * 0.05), frame)
    p = proj(X - sb * 1.4, 3.05, Z - 0.6); c.ell(p[0], p[1], 0.25 * ppm(Z), 0.25 * ppm(Z), fog((230, 60, 50), Z), w * 0.5)
def car(c, X, Z, col, front):
    w = lw(Z); x0, x1 = X - 0.9, X + 0.9; shadow(c, X, Z, 1.0, 3.0)
    c.poly([proj(x0, 0.32, Z), proj(x1, 0.32, Z), proj(x1, 0.95, Z), proj(x0, 0.95, Z)], fog(col, Z), w)
    c.poly([proj(x0 + 0.14, 0.95, Z), proj(x1 - 0.14, 0.95, Z), proj(x1 - 0.32, 1.45, Z), proj(x0 + 0.32, 1.45, Z)], fog(col, Z), w)
    c.poly([proj(x0 + 0.25, 1.0, Z), proj(x1 - 0.25, 1.0, Z), proj(x1 - 0.38, 1.38, Z), proj(x0 + 0.38, 1.38, Z)], fog((128, 176, 210), Z), w * 0.6)
    if front:
        for sx in (x0 + 0.1, x1 - 0.36): c.poly([proj(sx, 0.62, Z), proj(sx + 0.26, 0.62, Z), proj(sx + 0.26, 0.8, Z), proj(sx, 0.8, Z)], (255, 246, 200), w * 0.4)
        c.poly([proj(X - 0.35, 0.45, Z), proj(X + 0.35, 0.45, Z), proj(X + 0.35, 0.65, Z), proj(X - 0.35, 0.65, Z)], fog((60, 60, 66), Z), w * 0.4)
    else:
        for sx in (x0 + 0.1, x1 - 0.32): c.poly([proj(sx, 0.68, Z), proj(sx + 0.22, 0.68, Z), proj(sx + 0.22, 0.84, Z), proj(sx, 0.84, Z)], (236, 56, 46), w * 0.3)
    for wx in (x0 + 0.08, x1 - 0.33): c.poly([proj(wx, 0, Z), proj(wx + 0.25, 0, Z), proj(wx + 0.25, 0.36, Z), proj(wx, 0.36, Z)], (38, 38, 44), w * 0.5)
    if col == (246, 196, 50): c.poly([proj(X - 0.3, 1.45, Z), proj(X + 0.3, 1.45, Z), proj(X + 0.3, 1.62, Z), proj(X - 0.3, 1.62, Z)], (250, 250, 236), w * 0.5)
TEAL = (38, 156, 158)
SIL = False   # Look-2 'minimal dark' heads: black head, warm rim, white eyes (owner ref: Freeze Time / Woke Up Earlier)
RIM = (226, 170, 110)
def sil_face(c, cx, cy, r, w, look=(0, 0), expr="calm", hair="short", blink=False):
    if hair == "bun": c.ell(cx, cy - r * 1.02, r * 0.38, r * 0.34, (14, 14, 18), w)
    if hair == "long": c.poly([(cx + math.cos(math.radians(a)) * r * 1.1, cy + math.sin(math.radians(a)) * r * 1.1) for a in range(180, 361, 10)] + [(cx + r * 1.12, cy + r * 1.1), (cx - r * 1.12, cy + r * 1.1)], (14, 14, 18), 0)
    c.ell(cx, cy, r * 1.06, r * 1.06, RIM, 0); c.ell(cx, cy, r, r, (14, 14, 18), 0)
    if r < 5: return
    er = r * (0.2 if expr == "shock" else 0.17)
    for sg in (-1, 1):
        ex, ey = cx + sg * r * 0.3, cy - r * 0.02
        if blink: c.line([(ex - er, ey), (ex + er, ey)], max(1, r * 0.06), (255, 255, 255)); continue
        c.ell(ex, ey, er, er * 1.15, (255, 255, 255), 0); pr = er * 0.5; c.ell(ex + look[0] * er * 0.4, ey + look[1] * er * 0.45, pr, pr, (14, 14, 18), 0)
        if r > 14:
            by = ey - er * 1.7 - (er * 0.3 if expr in ("shock", "worried") else 0); tilt = (er * 0.35 * sg) if expr == "worried" else 0
            c.d.arc([P(ex - er * 1.1, by - er * 0.4 - tilt), P(ex + er * 1.1, by + er * 0.6 - tilt)], 200, 340, fill=(255, 255, 255), width=max(1, int(r * 0.05 * SS)))
    mx, my = cx, cy + r * 0.45
    if expr == "shock": c.ell(mx, my, r * 0.1, r * 0.13, (255, 255, 255), 0)
    elif expr == "happy": c.d.chord([P(mx - r * 0.2, my - r * 0.1), P(mx + r * 0.2, my + r * 0.2)], 0, 180, fill=(255, 255, 255))
    elif expr in ("worried", "cry"): c.d.arc([P(mx - r * 0.14, my), P(mx + r * 0.14, my + r * 0.16)], 200, 340, fill=(255, 255, 255), width=max(1, int(r * 0.05 * SS)))
    else: c.line([(mx - r * 0.1, my), (mx + r * 0.1, my)], max(1, r * 0.05), (255, 255, 255))
    if expr == "cry":
        for sg in (-1, 1): c.ell(cx + sg * r * 0.32, cy + r * (0.3 + 0.25 * ((TT * 0.8 + (sg > 0) * 0.5) % 1)), r * 0.05, r * 0.08, (120, 190, 240), 0)
def face(c, cx, cy, r, w, look=(0, 0), expr="calm", hair="short", hcol=(30, 28, 34), blink=False):
    if SIL: return sil_face(c, cx, cy, r, w, look, expr, hair, blink)
    if hair == "long":
        c.poly([(cx + math.cos(math.radians(a)) * r * 1.08, cy + math.sin(math.radians(a)) * r * 1.08) for a in range(180, 361, 10)] + [(cx + r * 1.12, cy + r * 1.05), (cx - r * 1.12, cy + r * 1.05)], hcol, w)
    if hair == "bun": c.ell(cx, cy - r * 1.02, r * 0.38, r * 0.34, hcol, w)
    c.ell(cx, cy, r, r, (250, 245, 239), w)
    if r > 6:
        m = Image.new("L", (int(2 * r * SS) + 4, int(2 * r * SS) + 4), 0); dm = ImageDraw.Draw(m)
        dm.ellipse([2, 2, 2 + 2 * r * SS, 2 + 2 * r * SS], fill=170); dm.ellipse([2, 2 + r * 0.16 * SS, 2 + 2 * r * SS, 2 + 2 * r * SS + r * 0.16 * SS], fill=0)
        c.im.paste(Image.new("RGB", m.size, (255, 214, 156)), (int((cx - r) * SS) - 2, int((cy - r) * SS) - 2), m)
        c.d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=INK, width=max(1, int(w * SS)))
    if hair in ("short", "long", "bun", "spiky"):
        top = [(cx + math.cos(math.radians(a)) * r * 1.04, cy + math.sin(math.radians(a)) * r * 1.04) for a in range(186, 355, 6)]
        fr = [(cx + r * 0.99, cy - r * 0.12)]
        for j in range(7):
            u = 1 - j / 6; xx = cx + (u * 2 - 1) * r * 0.9; yy = cy - r * (0.36 + 0.1 * math.cos((u * 2 - 1) * 1.4)) + (r * 0.12 if j % 2 else 0)
            fr.append((xx, yy))
        fr.append((cx - r * 0.99, cy - r * 0.12))
        c.poly(top + fr, hcol, w)
    elif hair == "cap":
        c.poly([(cx + math.cos(math.radians(a)) * r * 1.05, cy + math.sin(math.radians(a)) * r * 1.05) for a in range(180, 361, 10)] + [(cx + r * 1.05, cy - r * 0.2), (cx - r * 1.05, cy - r * 0.2)], hcol, w)
        c.poly([(cx - r * 0.2, cy - r * 0.28), (cx + r * 1.3, cy - r * 0.28), (cx + r * 1.2, cy - r * 0.12), (cx - r * 0.2, cy - r * 0.12)], shade(hcol, 0.8), w)
    if r < 7: return
    er = r * (0.2 if expr == "shock" else 0.16)
    for sg in (-1, 1):
        ex, ey = cx + sg * r * 0.34, cy + r * 0.06
        if blink:
            c.line([(ex - er, ey), (ex + er, ey)], max(1, w * 0.8)); by = ey - er * 1.55; c.line([(ex - er * 1.0, by + sg * er * 0.15), (ex + er * 1.0, by - sg * er * 0.15)], max(1, w * 0.9)); continue
        c.ell(ex, ey, er, er * 1.18, (255, 255, 255), w * 0.7)
        pr = er * (0.42 if expr == "shock" else 0.55); c.ell(ex + look[0] * er * 0.45, ey + look[1] * er * 0.5, pr, pr, INK, 0)
        if r > 25: c.ell(ex + look[0] * er * 0.45 - pr * 0.35, ey + look[1] * er * 0.5 - pr * 0.35, pr * 0.3, pr * 0.3, (255, 255, 255), 0)
        by = ey - er * 1.55 - (er * 0.3 if expr == "shock" else 0)
        c.line([(ex - er * 1.0, by + sg * er * 0.15), (ex + er * 1.0, by - sg * er * 0.15)], max(1, w * 0.9))
    mx, my = cx + look[0] * r * 0.05, cy + r * 0.5
    if expr == "shock": c.ell(mx, my, r * 0.13, r * 0.17, (110, 40, 50), w * 0.7)
    elif expr == "happy": c.d.chord([P(mx - r * 0.26, my - r * 0.12), P(mx + r * 0.26, my + r * 0.3)], 0, 180, fill=(110, 40, 50), outline=INK, width=max(1, int(w * 0.7 * SS)))
    elif expr == "cry":
        c.d.arc([P(mx - r * 0.18, my), P(mx + r * 0.18, my + r * 0.2)], 200, 340, fill=INK, width=max(1, int(w * 0.8 * SS)))
        for sg in (-1, 1): c.ell(cx + sg * r * 0.36, cy + r * (0.32 + 0.25 * ((TT * 0.8 + (sg > 0) * 0.5) % 1)), r * 0.05, r * 0.08, (120, 190, 240), 0)
    elif expr == "worried": c.d.arc([P(mx - r * 0.18, my), P(mx + r * 0.18, my + r * 0.2)], 200, 340, fill=INK, width=max(1, int(w * 0.8 * SS)))
    else: c.line([(mx - r * 0.12, my), (mx + r * 0.12, my)], max(1, w * 0.8))
POSES = {
    "phone_down": ((-0.27, 0.95), (-0.07, 1.06), (0.27, 0.95), (0.07, 1.06), "both"),
    "phone_up": ((-0.30, 0.95), (-0.31, 0.74), (0.40, 1.48), (0.44, 1.86), "R"),
    "shrug": ((-0.40, 1.02), (-0.52, 1.20), (0.40, 1.02), (0.52, 1.20), None),
    "head_hand": ((-0.32, 0.92), (-0.14, 1.12), (0.44, 1.40), (0.26, 1.62), "L"),
    "point": ((-0.30, 0.95), (-0.31, 0.74), (0.45, 1.30), (0.62, 1.42), None),
    "arms_down": ((-0.30, 0.98), (-0.31, 0.76), (0.30, 0.98), (0.31, 0.76), None),
    "walk": ((-0.30, 0.98), (-0.31, 0.76), (0.30, 0.98), (0.31, 0.76), None),
}
def sil_figure(c, X, Z, spec, hero=False):
    """Look-2 build (owner ref): flat rounded torso, black stick arms and legs, black head with rim. No clothes detail."""
    s = spec.get("h", 1.0); k = ppm(Z) * s; sd = spec.get("seed", 0)
    walking = spec.get("pose") == "walk"; ph = TT * 7.5 + sd
    bob = 0.025 * abs(math.sin(ph)) if walking else 0.008 * math.sin(TT * 3 + sd)
    SIT = 0.4 if spec.get("sit") else 0.0; back = spec.get("back")
    fy = lambda y: (y - 0.12 + bob - SIT) if y >= 0.8 else y * 0.85
    U = lambda dx, y: proj(X + dx * s, fy(y) * s, Z)
    LW = max(1.5, k * 0.045); BLK = (14, 14, 18)
    shadow(c, X, Z, 0.25 * s, 0.4 * s)
    for sg in (-1, 1):   # legs
        if SIT:
            kn = proj(X + sg * 0.1 * s, 0.45 * s, Z - 0.25 * (-1 if back else 1)); ft = proj(X + sg * 0.11 * s, 0.03 * s, Z - 0.3 * (-1 if back else 1))
            c.line([U(sg * 0.07, 0.82), kn, ft], LW, BLK); continue
        pp = ph + (0 if sg > 0 else math.pi); lift = 0.1 * max(0, math.sin(pp)) if walking else 0
        dz = -0.3 * math.cos(pp) if walking else 0; fz = Z + dz * (-1 if back else 1)
        ft = proj(X + sg * 0.09 * s, (0.03 + lift) * s, fz); c.line([U(sg * 0.07, 0.82), ft], LW, BLK)
        c.line([ft, (ft[0] + sg * 0.05 * k, ft[1])], LW, BLK)
    pname = spec.get("pose", "arms_down"); pose = list(POSES.get(pname, POSES["arms_down"]))
    if pname == "head_hand": pose[3] = (0.26 + 0.035 * math.sin(TT * 13), 1.62)
    elif pname == "shrug": u = 0.05 * abs(math.sin(TT * 2 + sd)); pose[1] = (-0.52, 1.2 + u); pose[3] = (0.52, 1.2 + u)
    elif pname == "walk":
        for i_, sg in ((1, -1), (3, 1)): pose[i_] = (sg * 0.31, 0.76 + 0.07 * math.sin(ph + (math.pi if sg > 0 else 0)))
    elif pname == "point": pose[3] = (0.62 + 0.03 * math.sin(TT * 3 + sd), 1.42 + 0.03 * math.sin(TT * 6 + sd))
    if spec.get("arms"): pose = list(spec["arms"])
    top = spec["top"]; x0, y0 = U(-0.19, 1.3); x1, y1 = U(0.19, 0.8)
    c.d.rounded_rectangle([P(min(x0, x1), min(y0, y1)), P(max(x0, x1), max(y0, y1))], radius=max(1, int(abs(x1 - x0) * 0.35 * SS)), fill=top)
    for (el, ha, sh) in ((pose[0], pose[1], (-0.17, 1.24)), (pose[2], pose[3], (0.17, 1.24))):
        c.line([U(*sh), U(*el), U(*ha)], max(1.2, k * 0.035), BLK)
    if pose[4] in ("R", "L", "both"):
        hx, hy = {"both": (0, 1.1), "R": pose[3], "L": pose[1]}[pose[4]]; p = U(hx, hy); c.d.rounded_rectangle([P(p[0] - 0.04 * k, p[1] - 0.07 * k), P(p[0] + 0.04 * k, p[1] + 0.07 * k)], radius=2, fill=(30, 30, 40))
    if spec.get("prop"): spec["prop"](c, U(*pose[3]), k)
    hc = U(0, 1.58); r = 0.3 * k
    if back: c.ell(hc[0], hc[1], r * 1.06, r * 1.06, RIM, 0); c.ell(hc[0], hc[1], r, r, BLK, 0); return
    sil_face(c, hc[0], hc[1], r, 1, spec.get("look", (0, 0.5)), spec.get("expr", "calm"), spec.get("hair", "short"), bool(spec.get("blink")) or ((TT + sd * 0.37) % 2.6) < 0.12)
def figure(c, X, Z, spec, hero=False):
    if SIL: return sil_figure(c, X, Z, spec, hero)
    s = spec.get("h", 1.0); k = ppm(Z) * s; w = lw(Z) * (1.6 if hero else 1.0)
    sd = spec.get('seed', 0); bob = 0.008 * math.sin(TT * 3 + sd)
    walking = spec.get("pose") == "walk"; ph = TT * 7.5 + sd
    if walking: bob = 0.025 * abs(math.sin(ph))
    SIT = 0.4 if spec.get('sit') else 0.0
    fy = lambda y: (y - 0.12 + bob - SIT) if y >= 0.8 else y * 0.85
    U = lambda dx, y: proj(X + dx * s, fy(y) * s, Z)
    shadow(c, X, Z, 0.3 * s, 0.5 * s)
    top, pants, shoe = spec["top"], spec.get("pants", (54, 62, 90)), spec.get("shoe", (238, 238, 238))
    if SIT:   # seated: knees up, shins down to the ground
        top, pants, shoe = spec["top"], spec.get("pants", (54, 62, 90)), spec.get("shoe", (238, 238, 238))
        for sg in (-1, 1):
            c.poly([U(sg * 0.02, 0.82), U(sg * 0.2, 0.82), U(sg * 0.2, 0.62 + SIT / 0.85 * 0 ), U(sg * 0.03, 0.62)], fog(pants, Z), w * 0.7) if False else None
            kn = proj(X + sg * 0.12 * s, 0.48 * s, Z - 0.25 * (-1 if spec.get("back") else 1)); c.limb([U(sg * 0.1, 0.82), kn, proj(X + sg * 0.13 * s, 0.05 * s, Z - 0.3 * (-1 if spec.get("back") else 1))], max(1.5, k * 0.17), fog(pants, Z), w * 0.6)
            a = proj(X + sg * 0.14 * s, 0.03 * s, Z - 0.3 * (-1 if spec.get("back") else 1)); c.ell(a[0], a[1], 0.12 * k, 0.06 * k, fog(shoe, Z), w * 0.6)
    for sg in ((-1, 1) if not SIT else ()):
        pp = ph + (0 if sg > 0 else math.pi)
        lift = 0.1 * max(0, math.sin(pp)) if walking else 0
        dz = -0.3 * math.cos(pp) if walking else 0   # foot steps toward/away from camera
        fz = Z + dz * (-1 if spec.get("back") else 1)
        fp = lambda dx, y: proj(X + dx * s, fy(y) * s, fz)
        c.poly([U(sg * 0.02, 0.82), U(sg * 0.19, 0.82), fp(sg * 0.15, 0.06 + lift), fp(sg * 0.05, 0.06 + lift)], fog(pants, Z), w * 0.7)
        a = fp(sg * 0.1, 0.04 + lift); c.ell(a[0] + sg * k * 0.03, a[1], 0.12 * k, 0.06 * k, fog(shoe, Z), w * 0.6)
    if spec.get("skirt"): c.poly([U(-0.2, 0.86), U(0.2, 0.86), U(0.3, 0.5), U(-0.3, 0.5)], fog(spec["skirt"], Z), w * 0.7)
    t = [U(-0.26, 1.26), U(0.26, 1.26), U(0.29, 1.12), U(0.22, 0.80), U(-0.22, 0.80), U(-0.29, 1.12)]
    c.poly(t, fog(top, Z), w * 0.8)
    c.line([U(-0.29, 1.12), U(-0.26, 1.26), U(0.26, 1.26), U(0.29, 1.12)], max(1, w * 0.7), fog(WARM, Z))
    if spec.get("hood"):
        c.poly([U(-0.12, 1.26), U(0.12, 1.26), U(0.08, 1.12), U(-0.08, 1.12)], fog(shade(top, 0.62), Z), w * 0.5)
        for sg in (-1, 1): c.line([U(sg * 0.06, 1.13), U(sg * 0.07, 0.98)], max(1, w * 0.5), (236, 236, 236))
        c.poly([U(-0.14, 0.98), U(0.14, 0.98), U(0.16, 0.86), U(-0.16, 0.86)], fog(shade(top, 0.85), Z), w * 0.4)
    if spec.get("scarf"):
        sc_ = fog(spec["scarf"], Z); c.poly([U(-0.2, 1.3), U(0.2, 1.3), U(0.18, 1.2), U(-0.18, 1.2)], sc_, w * 0.6); c.poly([U(0.06, 1.22), U(0.16, 1.22), U(0.15, 0.98), U(0.07, 0.98)], sc_, w * 0.6)
    if spec.get("bag"): c.line([U(-0.24, 1.25), U(0.2, 0.86)], max(1, k * 0.04), fog((90, 60, 40), Z))
    pname = spec.get("pose", "arms_down"); pose = list(POSES[pname])
    if pname == "head_hand": pose[3] = (0.26 + 0.035 * math.sin(TT * 13), 1.62 + 0.02 * math.cos(TT * 13))
    elif pname == "phone_up": pose[3] = (0.44 + 0.04 * math.sin(TT * 2.5 + sd), 1.86 + 0.06 * math.sin(TT * 5 + sd)); pose[2] = (0.40, 1.48 + 0.03 * math.sin(TT * 5 + sd))
    elif pname == "shrug": u = 0.05 * abs(math.sin(TT * 2 + sd)); pose[1] = (-0.52, 1.2 + u); pose[3] = (0.52, 1.2 + u)
    elif pname == "walk":
        for i_, sg in ((1, -1), (3, 1)): pose[i_] = (sg * 0.31, 0.76 + 0.07 * math.sin(ph + (math.pi if sg > 0 else 0)))
    elif pname == "point": pose[3] = (0.62 + 0.03 * math.sin(TT * 3 + sd), 1.42 + 0.03 * math.sin(TT * 6 + sd))
    if spec.get("arms"): pose = list(spec["arms"])
    for (el, ha, sh) in ((pose[0], pose[1], (-0.25, 1.2)), (pose[2], pose[3], (0.25, 1.2))):
        c.limb([U(*sh), U(*el), U(*ha)], max(1.5, k * 0.09), fog(top, Z), max(0.5, w * 0.35))
        p = U(*ha); c.ell(p[0], p[1], 0.055 * k, 0.055 * k, fog((250, 245, 239), Z), w * 0.5)
    if spec.get("prop"): spec["prop"](c, U(*pose[3]), k)
    ph = pose[4]
    if ph:
        hx, hy = {"both": (0, 1.1), "R": pose[3], "L": pose[1]}[ph]
        sc = 2.1 if hero else 1.0
        p = U(hx, hy + 0.05); pw, phh = 0.05 * k * sc, 0.09 * k * sc
        c.d.rounded_rectangle([P(p[0] - pw, p[1] - phh), P(p[0] + pw, p[1] + phh)], radius=max(1, pw * 0.3 * SS), fill=(30, 30, 40), outline=INK, width=max(1, int(w * 0.5 * SS)))
        c.d.rectangle([P(p[0] - pw * 0.78, p[1] - phh * 0.84), P(p[0] + pw * 0.78, p[1] + phh * 0.84)], fill=(236, 240, 248))
        if hero:
            ix, iy = p[0], p[1] - phh * 0.15
            for j_, rr_ in enumerate((0.22, 0.42, 0.62)): c.d.arc([P(ix - pw * rr_, iy - pw * rr_), P(ix + pw * rr_, iy + pw * rr_)], 220, 320, fill=(60, 140, 230) if int(TT * 5) % 4 == j_ else (170, 170, 180), width=max(1, int(pw * 0.1 * SS)))
            c.line([(ix - pw * 0.6, iy - pw * 0.6), (ix + pw * 0.55, iy + pw * 0.25)], max(1, pw * 0.12), (225, 50, 45))
            ft = ImageFont.truetype(FONT, max(8, int(pw * 0.27 * SS))); c.d.text(P(ix, p[1] + phh * 0.38), "NO", font=ft, fill=(225, 50, 45), anchor="mm"); c.d.text(P(ix, p[1] + phh * 0.62), "INTERNET", font=ft, fill=(225, 50, 45), anchor="mm")
            c.ell(p[0] - pw * 1.05, p[1] + phh * 0.7, 0.05 * k, 0.06 * k, (250, 245, 239), w * 0.5)   # fingers wrapped round the phone's left edge
        if ph == "both":
            for q in (U(-0.07, 1.06), U(0.07, 1.06)): c.ell(q[0], q[1], 0.055 * k, 0.055 * k, fog((250, 245, 239), Z), w * 0.5)
    hc = U(0, 1.6)
    if spec.get("back"):
        r = 0.33 * k
        if SIL: c.ell(hc[0], hc[1], r * 1.06, r * 1.06, RIM, 0); c.ell(hc[0], hc[1], r, r, (14, 14, 18), 0); return
        c.ell(hc[0], hc[1], r, r, fog(spec.get("hcol", (30, 28, 34)), Z * 0.5), w * 0.9); return
    face(c, hc[0], hc[1], 0.33 * k, w * 0.9, spec.get("look", (0, 0.5)), spec.get("expr", "worried"), spec.get("hair", "short"), fog(spec.get("hcol", (30, 28, 34)), Z * 0.5), blink=bool(spec.get("blink")) or ((TT + sd * 0.37) % 2.6) < 0.12)
    if spec.get("beard"):
        r = 0.33 * k; c.d.chord([P(hc[0] - r * 0.9, hc[1] - r * 0.2), P(hc[0] + r * 0.9, hc[1] + r * 1.05)], 10, 170, fill=fog(spec.get("hcol", (190, 190, 195)), Z * 0.5)); c.d.ellipse([P(hc[0] - r * 0.1, hc[1] + r * 0.42), P(hc[0] + r * 0.14, hc[1] + r * 0.56)], fill=(110, 40, 50))
    if hero:
        r = 0.33 * k; c.d.polygon([P(hc[0] + r * 1.08, hc[1] - r * 0.25), P(hc[0] + r * 1.2, hc[1] + r * 0.05), P(hc[0] + r * 0.96, hc[1] + r * 0.05)], fill=(140, 200, 245))
def grade(im):
    im = im.resize((W, H), Image.LANCZOS)
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    for k in range(40): dv.ellipse([-300 + k * 12, -200 + k * 8, W + 300 - k * 12, H + 200 - k * 8], fill=int(k * 6.3))
    im = Image.composite(im, Image.new("RGB", (W, H), (40, 20, 40)), v.filter(ImageFilter.GaussianBlur(70)).point(lambda p: min(255, p + 105)))
    return Image.blend(im, Image.new("RGB", (W, H), (255, 170, 90)), 0.05)
def title(im, t1, t2):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 60); w1 = d.textlength(t1, font=f); w2 = d.textlength(t2, font=f)
    d.rounded_rectangle([60, 50, 170 + w1 + w2, 140], radius=20, fill=(20, 20, 30))
    d.text((90, 95), t1, font=f, fill=(255, 226, 70), anchor="lm"); d.ellipse([110 + w1, 89, 124 + w1, 103], fill=(255, 255, 255)); d.text((140 + w1, 95), t2, font=f, fill=(255, 255, 255), anchor="lm")
_BASE = None
def side_walker(c, X, Z, spec):
    """crossing the road, side view, facing and moving RIGHT (owner rule)"""
    if SIL:
        k = ppm(Z); sd = spec.get("seed", 0); ph = TT * 7.5 + sd; U = lambda dx, y: proj(X + dx, y, Z); BLK = (14, 14, 18); LW = max(1.2, k * 0.04)
        shadow(c, X, Z, 0.25, 0.4); hip = 0.7 + 0.02 * abs(math.sin(ph))
        for sg in (1, -1):
            a = 0.45 * math.sin(ph + (0 if sg > 0 else math.pi)); kx = math.sin(a) * 0.36; ky = hip - math.cos(a) * 0.36
            c.line([U(0, hip), U(kx, ky), U(kx + math.sin(a) * 0.3, max(0.04, ky - 0.33))], LW, BLK)
        x0, y0 = U(-0.12, hip + 0.56); x1, y1 = U(0.12, hip); c.d.rounded_rectangle([P(x0, y0), P(x1, y1)], radius=max(1, int(abs(x1 - x0) * 0.35 * SS)), fill=spec["top"])
        sw = 0.32 * math.sin(ph + math.pi); c.line([U(0, hip + 0.5), U(math.sin(sw) * 0.3, hip + 0.5 - math.cos(sw) * 0.3), U(math.sin(sw) * 0.3 + 0.12, hip + 0.28 - math.cos(sw) * 0.3)], LW * 0.8, BLK)
        hc = U(0.02, hip + 0.82); r = 0.28 * k; c.ell(hc[0], hc[1], r * 1.06, r * 1.06, RIM, 0); c.ell(hc[0], hc[1], r, r, BLK, 0)
        if r > 7: c.ell(hc[0] + r * 0.45, hc[1] - r * 0.05, r * 0.16, r * 0.19, (255, 255, 255), 0); c.ell(hc[0] + r * 0.5, hc[1] - r * 0.03, r * 0.07, r * 0.07, BLK, 0)
        return
    k = ppm(Z); w = lw(Z); sd = spec.get("seed", 0); ph = TT * 7.5 + sd
    U = lambda dx, y: proj(X + dx, y, Z)
    shadow(c, X, Z, 0.3, 0.5)
    hip = 0.70 + 0.02 * abs(math.sin(ph)); top, pants = spec["top"], spec.get("pants", (54, 62, 90))
    for sg in (1, -1):   # far leg first
        a = 0.45 * math.sin(ph + (0 if sg > 0 else math.pi)); kx = math.sin(a) * 0.36; ky = hip - math.cos(a) * 0.36
        fx = kx + math.sin(a - 0.25 * max(0, -math.sin(ph + (0 if sg > 0 else math.pi)))) * 0.34; fy_ = max(0.04, ky - 0.33)
        c.limb([U(0, hip), U(kx, ky), U(fx, fy_)], max(1.5, k * 0.11), fog(shade(pants, 0.85 if sg > 0 else 1.0), Z), w * 0.35)
        p = U(fx + 0.06, fy_); c.ell(p[0], p[1], 0.11 * k, 0.05 * k, fog((236, 236, 236), Z), w * 0.5)
    c.poly([U(-0.13, hip + 0.56), U(0.13, hip + 0.56), U(0.14, hip - 0.02), U(-0.14, hip - 0.02)], fog(top, Z), w * 0.7)
    c.line([U(-0.13, hip + 0.56), U(-0.14, hip - 0.02)], max(1, w * 0.7), fog(WARM, Z))
    sw = 0.32 * math.sin(ph + math.pi)
    c.limb([U(0, hip + 0.5), U(math.sin(sw) * 0.3, hip + 0.5 - math.cos(sw) * 0.3), U(math.sin(sw) * 0.3 + 0.12, hip + 0.5 - math.cos(sw) * 0.3 - 0.22)], max(1.5, k * 0.09), fog(top, Z), w * 0.35)
    hc = U(0.02, hip + 0.84); r = 0.31 * k
    if SIL:
        c.ell(hc[0], hc[1], r * 1.06, r * 1.06, RIM, 0); c.ell(hc[0], hc[1], r, r, (14, 14, 18), 0)
        if r > 7: c.ell(hc[0] + r * 0.45, hc[1] - r * 0.05, r * 0.16, r * 0.19, (255, 255, 255), 0); c.ell(hc[0] + r * 0.5, hc[1] - r * 0.03, r * 0.07, r * 0.07, (14, 14, 18), 0)
        return
    c.ell(hc[0], hc[1], r, r, fog((250, 245, 239), Z * 0.6), w * 0.9)
    c.d.chord([P(hc[0] - r * 1.04, hc[1] - r * 1.04), P(hc[0] + r * 1.04, hc[1] + r * 1.04)], 160, 330, fill=fog(spec.get("hcol", (30, 28, 34)), Z * 0.5) + (255,))
    if r > 7: c.ell(hc[0] + r * 0.55, hc[1] + r * 0.05, r * 0.15, r * 0.18, (255, 255, 255), w * 0.5); c.ell(hc[0] + r * 0.6, hc[1] + r * 0.07, r * 0.07, r * 0.07, INK, 0)
def side_stand(c, X, Z, spec):
    """standing side-on (facing left or right), looking at a phone or talking"""
    k = ppm(Z) * spec.get("h", 1.0); w = lw(Z); d = spec.get("dir", 1); s = spec.get("h", 1.0); sd = spec.get("seed", 0)
    U = lambda dx, y: proj(X + dx * d * s, y * s, Z)
    shadow(c, X, Z, 0.3, 0.5); top, pants = spec["top"], spec.get("pants", (54, 62, 90))
    for off in (0.05, -0.05): c.limb([U(off, 0.70), U(off + 0.02, 0.36), U(off, 0.05)], max(1.5, k * 0.11), fog(pants, Z), w * 0.35); p = U(off + 0.06, 0.04); c.ell(p[0], p[1], 0.11 * k, 0.05 * k, fog((236, 236, 236), Z), w * 0.5)
    c.poly([U(-0.13, 1.26), U(0.13, 1.26), U(0.14, 0.68), U(-0.14, 0.68)], fog(top, Z), w * 0.7)
    talk = spec.get("talk", False); g = 0.05 * math.sin(TT * 4 + sd) if talk else 0
    c.limb([U(0, 1.2), U(0.12, 0.98), U(0.3, 1.05 + g)], max(1.5, k * 0.09), fog(top, Z), w * 0.35)
    if not talk:
        p = U(0.32, 1.1); c.d.rectangle([P(p[0] - 0.03 * k, p[1] - 0.06 * k), P(p[0] + 0.03 * k, p[1] + 0.06 * k)], fill=(30, 30, 40))
    hc = U(0.02, 1.52 - (0.04 if not talk else 0)); r = 0.31 * k
    c.ell(hc[0], hc[1], r, r, fog((250, 245, 239), Z * 0.6), w * 0.9)
    a0, a1 = (160, 330) if d > 0 else (210, 20)
    c.d.chord([P(hc[0] - r * 1.04, hc[1] - r * 1.04), P(hc[0] + r * 1.04, hc[1] + r * 1.04)], a0, a1, fill=fog(spec.get("hcol", (30, 28, 34)), Z * 0.5) + (255,))
    if r > 6:
        ex = hc[0] + d * r * 0.55; ey = hc[1] + r * (0.18 if not talk else 0.02)
        c.ell(ex, ey, r * 0.15, r * 0.18, (255, 255, 255), w * 0.5); c.ell(ex + d * r * 0.05, ey + r * (0.06 if not talk else 0), r * 0.07, r * 0.07, INK, 0)
        if talk: m = hc[0] + d * r * 0.62; c.ell(m, hc[1] + r * 0.5, r * 0.08, r * (0.04 + 0.06 * abs(math.sin(TT * 9 + sd))), (110, 40, 50), w * 0.4)
def pigeon(c, X, Z, t0, flies):
    k = ppm(Z); w = lw(Z)
    if flies and TT > t0:   # takes off to the right and up
        u = TT - t0; X = X + 2.6 * u; Y = 0.15 + 1.6 * u + 0.6 * u * u; f = 0.12 * math.sin(TT * 26)
        p = proj(X, Y, Z); c.line([(p[0] - 0.2 * k, p[1] - f * k), (p[0], p[1]), (p[0] + 0.2 * k, p[1] - f * k)], max(1.5, k * 0.04), (120, 120, 130)); return
    peck = max(0, math.sin(TT * 5 + X * 3)) * 0.06
    b = proj(X, 0.12, Z); c.ell(b[0], b[1], 0.16 * k, 0.09 * k, (140, 140, 152), w * 0.4)
    h = proj(X + 0.13, 0.2 - peck, Z); c.ell(h[0], h[1], 0.06 * k, 0.06 * k, (110, 110, 124), w * 0.4)
    c.line([(h[0] + 0.05 * k, h[1]), (h[0] + 0.1 * k, h[1] + 0.01 * k)], max(1, k * 0.015), (230, 170, 80))
    for sg in (-0.03, 0.03): q = proj(X + sg, 0.03, Z); c.line([q, proj(X + sg, 0.0, Z)], max(1, k * 0.012), (230, 120, 90))
def litter(c, X0, Z):
    k = ppm(Z); X = X0 + TT * 1.5; Y = 0.06 + 0.3 * abs(math.sin(TT * 3.2))   # blows left to right, enters from the left edge, exits off the road side
    a = TT * 5; ca, sa = math.cos(a), math.sin(a); fold = 0.5 + 0.5 * math.sin(TT * 9)
    for half, sgn in ((0, -1), (1, 1)):   # two pages hinged at the fold, flapping
        f = [(0, -0.14), (sgn * 0.22, -0.14 + 0.06 * fold * sgn), (sgn * 0.22, 0.14 + 0.06 * fold * sgn), (0, 0.14)]
        pts = [proj(X + px * ca, Y + py * 0.7 + px * sa * 0.35, Z) for px, py in f]
        c.poly(pts, (240, 236, 222) if half else (222, 218, 204), lw(Z) * 0.4)
        for j in range(3):
            q0, q1 = proj(X + sgn * 0.04 * ca, Y + (-0.08 + j * 0.07) * 0.7, Z), proj(X + sgn * 0.18 * ca, Y + (-0.08 + j * 0.07) * 0.7 + sgn * 0.18 * sa * 0.35, Z)
            c.line([q0, q1], max(1, ppm(Z) * 0.012), (120, 116, 110))
def birds(c):
    for k in range(5):   # left to right (owner rule)
        x = 1010 + ((TT * 70 + k * 55) % 320); y = 120 + k * 26 + 8 * math.sin(TT * 3 + k); f = 8 * math.sin(TT * 14 + k)
        c.line([(x - 11, y - f), (x, y), (x + 11, y - f)], 2.5)
def scene():
    global _BASE
    if _BASE is None:
        c0 = C(); sky(c0); skyline(c0); ground(c0); buildings(c0); _BASE = c0.im
    c = C(); c.im = _BASE.copy(); c.d = ImageDraw.Draw(c.im, "RGBA"); birds(c)
    rr = random.Random(11); objs = []; occ = []
    def free(X, Z, r): return all((X - a) ** 2 + ((Z - b) * 0.8) ** 2 > (r + rb) ** 2 for a, b, rb in occ)
    def take(X, Z, r): occ.append((X, Z, r))
    take(-7.4, 2.9, 1.0)
    for Z in np.arange(9, 170, 18.0):
        for sg in (-1, 1): X = sg * (CURB + 0.35); objs.append((Z, "lamp", X)); take(X, Z, 0.3)
    take(-(CURB + 0.35), 15.2, 0.3); take(CURB + 0.35, 15.4, 0.3)
    objs += [(15.2, "tlight", -(CURB + 0.35)), (15.4, "tlight", CURB + 0.35)]
    palettes = [[(80, 132, 74), (98, 150, 84), (116, 168, 92)], [(70, 120, 80), (90, 140, 70), (130, 170, 90)], [(96, 140, 70), (120, 160, 80), (84, 128, 76)]]
    Z = 20.0
    while Z < 170:
        for sg in (-1, 1):
            if rr.random() < 0.82:
                zz = Z + rr.uniform(-3, 3); X = sg * (CURB + 1.5)
                if free(X, zz, 1.0): objs.append((zz, "tree", X, rr.uniform(0.8, 1.2), rr.choice(palettes))); take(X, zz, 1.0)
        Z += rr.uniform(11, 17)
    for kind, X, Z in (("bench", -8.6, 11.0), ("bin", -(CURB + 0.5), 12.6), ("hydrant", CURB + 0.5, 10.5), ("bus", 8.7, 24.0), ("bin", CURB + 0.5, 30.0), ("bench", -8.6, 36.0), ("hydrant", -(CURB + 0.5), 42.0)):
        objs.append((Z, kind, X)); take(X, Z + (1.5 if kind in ("bench", "bus") else 0), 1.8 if kind == "bus" else (1.0 if kind == "bench" else 0.4))
    cars = [(-2.5, 21.0, (225, 225, 230), True), (-2.5, 27.5, (246, 196, 50), True), (-2.5, max(34.0, 70 - 11 * TT), (90, 90, 100), True),   # oncoming: queued at the red light / slowing to join
            (2.5, 22 + 7.5 * TT, (246, 196, 50), False), (2.5, 46 + 7.5 * TT, (70, 110, 180), False), (2.5, 92 + 7 * TT, (190, 60, 50), False)]   # far lane drives away
    for X, Z, col, front in cars: objs.append((Z, "car", X, col, front))
    for i_, (Z0, sp) in enumerate(((13.0, 1.3), (24.0, 1.4), (37.0, 1.2))):   # walkers coming toward camera on the left pavement
        Z = Z0 - sp * TT
        objs.append((Z, "person", -6.5, dict(top=[(200, 80, 70), (90, 120, 170), (230, 180, 60)][i_], pants=(54, 62, 90), hair=["short", "long", "cap"][i_], hcol=[(110, 72, 44), (30, 28, 34), (60, 60, 70)][i_], pose="walk", h=[1.0, 0.95, 1.03][i_], expr="worried", look=(0, 0.7), seed=i_ * 2.1)))
    for i_, (Z0, sp, back) in enumerate(((9.0, 1.3, True), (20.0, -1.2, False), (31.0, 1.35, True))):   # right pavement: some walk away (backs), some toward
        Z = Z0 + sp * TT
        objs.append((Z, "person", 7.0, dict(top=[(120, 160, 90), (150, 90, 150), (236, 236, 236)][i_], pants=(40, 40, 48), hair="short", hcol=[(30, 28, 34), (170, 86, 48), (226, 196, 120)][i_], pose="walk", h=[0.98, 1.02, 0.94][i_], expr="calm", look=(0, 0.5), seed=5 + i_, back=back)))
    for i_, X0 in enumerate((-7.8, -4.2, 0.6)):   # walk off the left pavement, across the zebra, onto the right pavement (LEFT to RIGHT)
        X = X0 + 1.35 * TT
        if X < 9.2: objs.append((17.5 + i_ * 0.6, "side", X, dict(top=[(210, 120, 60), (60, 140, 140), (86, 86, 96)][i_], hcol=[(30, 28, 34), (226, 196, 120), (110, 72, 44)][i_], seed=i_ * 1.3)))
    for i_, (X, Z) in enumerate(((-6.1, 6.0), (-5.9, 6.6), (-6.3, 7.1), (-5.7, 7.6))):
        t0 = (13.0 - (Z + 2.2)) / 1.3 + i_ * 0.12   # takes off when the walker is ~2 m away
        objs.append((Z, "pigeon", X, t0, True))
    objs.append((4.2, "litter", -10.2))
    tops = [(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150), (236, 236, 236), (86, 86, 96), (210, 120, 60), (60, 140, 140)]
    pants = [(54, 62, 90), (40, 40, 48), (120, 100, 80), (80, 90, 110)]
    hairs = ["short", "short", "long", "bun", "cap", "spiky"]; hcols = [(30, 28, 34), (110, 72, 44), (226, 196, 120), (170, 86, 48), (90, 90, 96)]
    poses = ["phone_down", "phone_down", "phone_up", "shrug", "point", "head_hand", "arms_down"]
    n = 0; tries = 0
    while n < 30 and tries < 4000:
        tries += 1; sg = rr.choice((-1, 1)); X = sg * rr.uniform(CURB + 0.5, FACADE - 0.5); Z = rr.uniform(5.5, 60) if rr.random() < 0.8 else rr.uniform(60, 110)
        if not free(X, Z, 0.45): continue
        if (abs(X + 6.5) < 0.7 or abs(X - 7.0) < 0.7) and Z < 60: continue   # keep the walking lanes clear
        if Z < 9 and X < 0 and X > -6.4: continue                             # keep the pigeons' patch clear
        if X < 0 and Z < 7.5: continue                                         # nobody crowds the hero
        take(X, Z, 0.45); n += 1; sd = n * 1.7
        hair = rr.choice(hairs)
        spec = dict(top=rr.choice(tops), pants=rr.choice(pants), hair=hair, hcol=rr.choice(hcols), pose=rr.choice(poses), h=rr.uniform(0.9, 1.06),
                    hood=rr.random() < 0.4, bag=rr.random() < 0.3, expr=rr.choice(["worried", "shock", "calm"]), seed=sd)
        if hair in ("long", "bun") and rr.random() < 0.5: spec["skirt"] = rr.choice([(60, 60, 80), (150, 60, 80), (90, 120, 160)])
        if spec["pose"] in ("phone_down", "head_hand"): spec["look"] = (0, 0.7)
        elif spec["pose"] == "phone_up": spec["look"] = (0.5, -0.7)
        else: spec["look"] = (rr.choice((-0.6, 0.6)), 0)
        roll = rr.random()
        if roll < 0.3:   # side-on, looking at their phone
            spec["dir"] = rr.choice((-1, 1)); objs.append((Z, "sidestand", X, spec))
        elif roll < 0.45 and free(X + 0.9, Z, 0.4):   # a pair talking, facing each other
            spec["dir"] = 1; spec["talk"] = True; objs.append((Z, "sidestand", X, spec))
            sp2 = dict(spec); sp2.update(dir=-1, top=rr.choice(tops), hcol=rr.choice(hcols), seed=sd + 0.8); take(X + 0.9, Z, 0.4); objs.append((Z, "sidestand", X + 0.9, sp2))
        else: objs.append((Z, "person", X, spec))
    hero_spec = dict(top=TEAL, pants=(48, 58, 92), hair="short", pose="head_hand", h=1.0, hood=True, expr="shock", look=(-0.55, 0.6), seed=0.9)
    objs.append((2.9, "hero", -7.4, hero_spec))
    for o in sorted(objs, key=lambda o: -o[0]):
        k = o[1]
        if k == "lamp": lamp(c, o[2], o[0])
        elif k == "tlight": traffic_light(c, o[2], o[0])
        elif k == "tree": tree(c, o[2], o[0], o[3], o[4])
        elif k == "bench": bench(c, o[2], o[0])
        elif k == "bin": bin_(c, o[2], o[0])
        elif k == "hydrant": hydrant(c, o[2], o[0])
        elif k == "bus": bus_stop(c, o[2], o[0])
        elif k == "car": car(c, o[2], o[0], o[3], o[4])
        elif k == "person": figure(c, o[2], o[0], o[3])
        elif k == "hero": figure(c, o[2], o[0], o[3], hero=True)
        elif k == "side": side_walker(c, o[2], o[0], o[3])
        elif k == "sidestand": side_stand(c, o[2], o[0], o[3])
        elif k == "pigeon": pigeon(c, o[2], o[0], o[3], o[4])
        elif k == "litter": litter(c, o[2], o[0])
    return c.im
def frame(t, dur=5.0):
    global TT
    TT = t; big = scene()
    u = t / dur; u = u * u * (3 - 2 * u); z = 1.0 + 0.07 * u   # slow push-in toward the hero
    cx, cy = (960 - 120 * u) * SS, (540 + 40 * u) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    im = grade(big.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).resize((W * SS, H * SS)))
    title(im, "DAY 1", "NO SIGNAL"); return im
if __name__ == "__main__":
    import sys, subprocess
    if len(sys.argv) > 1 and sys.argv[1] == "clip":
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fr in range(a, b): pr.stdin.write(frame(fr / 30).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", out)
    else:
        out = os.environ.get("OUT", "/home/claude/style_hh.png"); frame(float(os.environ.get("T", "0"))).save(out); print(out)
