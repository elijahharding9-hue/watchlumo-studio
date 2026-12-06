"""The girl who fell two miles and lived (Juliane Koepcke). Stick-figure marker style, same look as last_person.py.
One shot per phrase, every shot literal to the line. Self-contained (no import-time paths from other engines)."""
import math, subprocess, sys, json, random, os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, SS = 1080, 1920, 30, 2
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = os.path.join(HERE, "fonts", "pm.woff"); INK = (20, 18, 18)
JOB = os.environ.get("JDIR", "/home/claude/jul")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.1 if len(hits) > n else 0.0   # safe when imported as a library by other videos
END = WORDS[-1][2] + 1.4
SKY, STORM = (130, 205, 240), (70, 76, 112)
G1, G2, G3, G4 = (36, 92, 60), (52, 128, 70), (84, 160, 80), (120, 186, 90)
BROWN, BLONDE, MOMHAIR = (130, 86, 52), (238, 196, 92), (120, 74, 44)
PINK, TEAL, RED = (226, 92, 124), (60, 150, 160), (200, 40, 30)
RIVER = (96, 164, 205)
def lerp(a, b, u): return a + (b - a) * u
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
@lru_cache(None)
def F(sz): return ImageFont.truetype(MARK, int(sz))
class Pen:
    def __init__(s, im, seed): s.im = im; s.d = ImageDraw.Draw(im); s.r = random.Random(seed)
    def j(s, a=3): return s.r.uniform(-a, a) * SS
    def P(s, x, y, a=3): return (x * SS + s.j(a), y * SS + s.j(a))
    def line(s, pts, w=7, col=INK):
        pp = [s.P(x, y) for x, y in pts]; s.d.line(pp, fill=col, width=max(1, int(w * SS)), joint="curve")
        for q in (pp[0], pp[-1]): s.d.ellipse([q[0] - w * SS / 2, q[1] - w * SS / 2, q[0] + w * SS / 2, q[1] + w * SS / 2], fill=col)
    def circle(s, x, y, r, fill=(255, 255, 255), w=7):
        pts = [s.P(x + math.cos(a / 24 * 2 * math.pi) * r, y + math.sin(a / 24 * 2 * math.pi) * r, 1.5) for a in range(25)]
        if fill is not None: s.d.polygon(pts, fill=fill)
        s.d.line(pts, fill=INK, width=max(1, int(w * SS)), joint="curve")
    def poly(s, pts, fill, w=6):
        pp = [s.P(x, y, 2) for x, y in pts]
        if fill is not None: s.d.polygon(pp, fill=fill)
        if w: s.d.line(pp + [pp[0]], fill=INK, width=int(w * SS), joint="curve")
    def text(s, x, y, t, sz, col=INK, stroke=0):
        s.d.text((x * SS, y * SS), t, font=F(sz * SS), fill=col, anchor="mm", stroke_width=int(stroke * SS), stroke_fill=INK)
def rect(p, x0, y0, x1, y1, fill, w=6): p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, w)
def bg(p, col): p.d.rectangle([0, 0, W * SS, H * SS], fill=col)
def label(p, txt, y=260, col=INK, sz=96, stroke=0): p.text(540, y, txt, sz, col, stroke)
def rgba(p): return ImageDraw.Draw(p.im, "RGBA")
def glow(p, x, y, r, col, a):
    d = rgba(p)
    for k in range(6): rr = r * (1 - k / 7); d.ellipse([(x - rr) * SS, (y - rr) * SS, (x + rr) * SS, (y + rr) * SS], fill=col + (int(a / 6),))
def flash(p, a):
    if a > 0: rgba(p).rectangle([0, 0, W * SS, H * SS], fill=(255, 255, 240, int(255 * min(1, a))))
# ---------------------------------------------------------------- heads + people
def curls(p, x, y, r):
    for k in range(13):
        a = math.pi * (0.95 + k / 12 * 1.1); cx, cy = x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95
        p.d.ellipse([(cx - r * 0.3) * SS, (cy - r * 0.3) * SS, (cx + r * 0.3) * SS, (cy + r * 0.3) * SS], fill=INK)
def arcpts(x, y, r, a0, a1, n=14): return [(x + math.cos(math.radians(a0 + (a1 - a0) * k / n)) * r, y + math.sin(math.radians(a0 + (a1 - a0) * k / n)) * r) for k in range(n + 1)]
def head(p, x, y, r, face="calm", look=(0, 0), blink=False, hair="curly", hcol=INK, glasses=False, t=0):
    w = max(3, 7 * (r / 120) ** 0.5)
    if hair == "long": p.poly(arcpts(x, y, r * 1.12, 180, 360) + [(x + r * 1.18, y + r * 1.25), (x + r * 0.55, y + r * 1.15), (x - r * 0.55, y + r * 1.15), (x - r * 1.18, y + r * 1.25)], hcol, w)
    if hair == "up":   # falling: hair streams straight up
        wv = math.sin(t * 14) * r * 0.12
        tips = []
        for k in range(7):
            u = k / 6; bx = x + (u - 0.5) * r * 2.1; L = r * (1.5 + 0.45 * math.sin(k * 1.7)); sway = math.sin(t * 14 + k) * r * 0.18
            tips += [(bx - r * 0.12 + sway * 0.5, y - r * 0.6 - L * 0.55), (bx + sway, y - r * 0.4 - L)]
        p.poly([(x - r * 0.98, y + r * 0.1)] + tips + [(x + r * 0.98, y + r * 0.1)], hcol, w)
        for k in range(4): sx = x + (k - 1.5) * r * 0.45; p.line([(sx, y - r * 0.9), (sx + math.sin(t * 14 + k) * r * 0.15, y - r * 1.6)], w * 0.6, (200, 150, 50))
    if hair == "bun": p.circle(x - r * 0.15, y - r * 1.02, r * 0.42, fill=hcol, w=w)
    p.circle(x, y, r, w=w)
    if hair == "curly": curls(p, x, y, r)
    if hair in ("long", "up", "bun"):
        lo = 0.5 if hair == "bun" else 0.42
        p.poly(arcpts(x, y, r * 1.05, 192, 348) + [(x + r * 0.95, y - r * 0.05), (x + r * 0.75, y - r * lo), (x - r * 0.75, y - r * lo), (x - r * 0.95, y - r * 0.05)], hcol, w * 0.8)
    if hair in ("ranger", "fire", "frizz", "short"):
        if hair == "frizz":
            for k in range(13):
                a = math.radians(195 + k * 12.5); p.line([(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9), (x + math.cos(a + 0.08 * math.sin(t * 20 + k)) * r * 1.45, y + math.sin(a) * r * 1.45)], w * 1.1)
            if r < 200:   # smoke drifts up and off to the RIGHT, never over the face/hat
                for k in range(3):
                    u = (t * 0.8 + k / 3) % 1; p.circle(x + r * 1.1 + u * r * 1.2, y - r * 1.3 - u * r * 1.3, r * (0.15 + 0.2 * u), fill=(150, 150, 150), w=w * 0.5)
        else: p.poly(arcpts(x, y, r * 1.03, 190, 350) + [(x + r * 0.9, y - r * 0.35), (x - r * 0.9, y - r * 0.35)], INK, w * 0.6)
        if hair == "ranger":
            HT = (160, 128, 74); p.poly(arcpts(x, y - r * 0.62, r * 1.55, 0, 360, 20) and [(x + math.cos(math.radians(a)) * r * 1.6, y - r * 0.62 + math.sin(math.radians(a)) * r * 0.22) for a in range(0, 360, 20)], HT, w)
            p.poly([(x - r * 0.62, y - r * 0.66), (x - r * 0.52, y - r * 1.28), (x - r * 0.16, y - r * 1.12), (x, y - r * 1.38), (x + r * 0.16, y - r * 1.12), (x + r * 0.52, y - r * 1.28), (x + r * 0.62, y - r * 0.66)], HT, w)
            p.line([(x - r * 0.6, y - r * 0.78), (x + r * 0.6, y - r * 0.78)], w * 1.5, (70, 50, 30))
        if hair == "fire":
            for k in range(5):
                fx = x + (k - 2) * r * 0.4; fh = r * (0.9 + 0.35 * math.sin(t * 17 + k * 2)) * (1.25 if k == 2 else 1)
                p.poly([(fx - r * 0.24, y - r * 0.7), (fx - r * 0.08 + math.sin(t * 13 + k) * r * 0.1, y - r * 0.7 - fh), (fx + r * 0.24, y - r * 0.7)], (250, 130, 30), w * 0.7)
                p.poly([(fx - r * 0.11, y - r * 0.72), (fx, y - r * 0.72 - fh * 0.5), (fx + r * 0.11, y - r * 0.72)], (255, 225, 80), 0)
    if hair == "hat":
        p.poly(arcpts(x, y - r * 0.2, r * 1.04, 180, 360), (250, 200, 40), w); p.line([(x - r * 1.35, y - r * 0.2), (x + r * 1.35, y - r * 0.2)], w * 1.4)
    for sg in (-1, 1):
        ex, ey = x + sg * r * 0.3 + r * 0.12, y + r * 0.05; er = r * (0.2 if face == "shock" else 0.16)
        if blink or face == "closed": p.line([(ex - er, ey), (ex + er, ey)], w * 0.85)
        else:
            p.circle(ex, ey, er, w=w * 0.7); pr = er * (0.35 if face == "shock" else 0.5)
            p.d.ellipse([(ex + look[0] * er * 0.4 - pr) * SS, (ey + look[1] * er * 0.4 - pr) * SS, (ex + look[0] * er * 0.4 + pr) * SS, (ey + look[1] * er * 0.4 + pr) * SS], fill=INK)
        if glasses:
            gr = er * 1.75; p.circle(ex, ey, gr, fill=None, w=w * 0.6)
    if glasses: p.line([(x + r * 0.12 - r * 0.3 + r * 0.16 * 1.75, y + r * 0.05), (x + r * 0.12 + r * 0.3 - r * 0.16 * 1.75, y + r * 0.05)], w * 0.6)
    mx, my = x + r * 0.12, y + r * 0.5
    if face == "shock": p.circle(mx, my, r * 0.13, fill=INK, w=w * 0.6)
    elif face in ("smile", "happy"): p.d.arc([(mx - r * 0.25) * SS, (my - r * 0.2) * SS, (mx + r * 0.25) * SS, (my + r * 0.12) * SS], 20, 160, fill=INK, width=int(w * 0.9 * SS))
    elif face == "sad": p.d.arc([(mx - r * 0.2) * SS, (my - r * 0.02) * SS, (mx + r * 0.2) * SS, (my + r * 0.25) * SS], 200, 340, fill=INK, width=int(w * 0.9 * SS))
    else: p.line([(mx - r * 0.15, my), (mx + r * 0.15, my - r * 0.02)], w * 0.85)
    if face in ("shock", "sad"):
        for sg in (-1, 1):
            bx = x + sg * r * 0.3 + r * 0.12; up = -1 if face == "shock" else 1
            p.line([(bx - r * 0.16, y - r * 0.38 - (sg * r * 0.05 * up if face == "sad" else 0)), (bx + r * 0.16, y - r * 0.42 + (sg * r * 0.05 * up if face == "sad" else -sg * r * 0.05))], w * 0.8)
JULI = dict(hair="long", hcol=BLONDE, dress=PINK)
MOM = dict(hair="bun", hcol=MOMHAIR, dress=TEAL)
def person(p, x, fy, s, t, face="calm", pose="stand", look=(0, 0), ph=0, flip=1, hair="curly", hcol=INK, dress=None, shirt=None, glasses=False, shoe=(1, 1), blinkok=True):
    blink = blinkok and ((t + ph) % 3.1) < 0.12 and face not in ("shock",)
    bob = 0; W8 = 8 * max(0.6, s) ** 0.3
    if pose == "walk": bob = -abs(math.sin(t * 7)) * 10 * s
    if pose == "run": bob = -abs(math.sin(t * 13)) * 30 * s
    if pose == "jump": bob = -abs(math.sin(t * 6)) * 100 * s
    fy2 = fy + bob; hip = (x, fy2 - 260 * s); neck = (x, fy2 - 520 * s); sw = math.sin(t * 2 + ph) * 6 * s
    A = lambda ex, ey, hx, hy: ((x + ex * s * flip, fy2 - ey * s), (x + hx * s * flip, fy2 - hy * s))
    fr = 13 if pose == "run" else 7; ws = math.sin(t * fr)
    arms = {"stand": [A(-60, 400 - sw, -70, 280), A(60, 400 + sw, 70, 280)],
            "walk": [A(-40 + 40 * ws, 400, -30 + 90 * ws, 290), A(40 - 40 * ws, 400, 30 - 90 * ws, 290)],
            "point": [A(-60, 400, -70, 280), A(150, 460, 290, 470 + sw)],
            "hands_head": [A(-110, 470, -70, 640), A(110, 470, 70, 640)],
            "call": [A(-120, 450, -30, 575), A(120, 450, 95, 575)],
            "wave": [A(-60, 400, -70, 280), A(140, 520, 170 + 30 * math.sin(t * 9), 700)],
            "axe": [A(-60, 400 - sw, -70, 280), A(90, 430, 120, 560)],
            "push": [A(-130, 470, -170, 600 + sw), A(130, 470, 190, 620 - sw)],
            "tired": [A(-50, 380, -60, 250), A(50, 380, 60, 250)],
            "run": [A(-60 + 70 * ws, 430, -20 + 140 * ws, 520 - 60 * abs(ws)), A(60 - 70 * ws, 430, 20 - 140 * ws, 520 - 60 * abs(ws))],
            "fish": [A(50, 400, 150, 430), A(110, 420, 190, 450)],
            "jump": [A(-150, 520, -200, 700), A(150, 520, 200, 700)],
            "hold": [A(-90, 420, 40, 470), A(90, 420, 120, 470)],
            "swing": [A(-60, 400, -70, 280), A(120 - 200 * math.sin(min(1, t * 4) * 1.6) * -0.4, 560, 160 + 120 * min(1, t * 4), 700 - 330 * min(1, t * 4))]}[pose]
    if dress: p.poly([(x - 45 * s, neck[1] + 12 * s), (x + 45 * s, neck[1] + 12 * s), (x + 100 * s, hip[1] + 70 * s), (x - 100 * s, hip[1] + 70 * s)], dress, W8 * 0.8)
    elif shirt: p.poly([(x - 55 * s, neck[1] + 5 * s), (x + 55 * s, neck[1] + 5 * s), (x + 55 * s, hip[1] + 10 * s), (x - 55 * s, hip[1] + 10 * s)], shirt, W8 * 0.8)
    else: p.line([neck, hip], W8)
    for el, ha in arms: p.line([neck, el, ha], W8)
    if pose == "axe":
        hx, hy = x + 120 * s * flip, fy2 - 560 * s; p.line([(hx - 40 * s * flip, hy + 90 * s), (hx + 60 * s * flip, hy - 160 * s)], W8 * 1.2, BROWN)
        p.poly([(hx + 40 * s * flip, hy - 150 * s), (hx + 120 * s * flip, hy - 190 * s), (hx + 120 * s * flip, hy - 90 * s), (hx + 50 * s * flip, hy - 110 * s)], (190, 195, 205), W8 * 0.6)
    feet = []
    if pose in ("walk", "run"):
        st = 120 if pose == "run" else 75
        for sg in (-1, 1): k = math.sin(t * fr + (0 if sg > 0 else math.pi)); feet.append((x + st * k * s, fy2)); p.line([hip, (x + st * 0.45 * k * s + (25 * s if pose == "run" else 0), fy2 - 130 * s), feet[-1]], W8)
    else:
        for sg in (-1, 1): feet.append((x + sg * 75 * s, fy2)); p.line([hip, (x + sg * 55 * s, fy2 - 120 * s), feet[-1]], W8); p.line([feet[-1], (feet[-1][0] + sg * 30 * s, fy2)], W8)
    for k, (fx, fyy) in enumerate(feet):
        if shoe[k]: p.poly([(fx - 22 * s, fyy - 18 * s), (fx + 38 * s, fyy - 18 * s), (fx + 42 * s, fyy + 6 * s), (fx - 26 * s, fyy + 6 * s)], (210, 60, 50), W8 * 0.5)
    head(p, x, fy2 - 640 * s, 120 * s, face, look, blink, hair, hcol, glasses, t)
def juli(p, x, fy, s, t, face="calm", pose="stand", **k): person(p, x, fy, s, t, face, pose, **{**JULI, **k})
def mom(p, x, fy, s, t, face="calm", pose="stand", **k): person(p, x, fy, s, t, face, pose, **{**MOM, **k})
def seated(p, x, cy, s, t, face="calm", look=(0, 0), hands="lap", glasses=False, who=JULI, ph=0):
    """Front view, sitting on a cushion whose top is at cy."""
    W8 = 8 * max(0.6, s) ** 0.3; hip = (x, cy + 10 * s); neck = (x, cy - 250 * s)
    p.poly([(x - 45 * s, neck[1] + 12 * s), (x + 45 * s, neck[1] + 12 * s), (x + 95 * s, cy + 60 * s), (x - 95 * s, cy + 60 * s)], who["dress"], W8 * 0.8)
    for sg in (-1, 1): p.line([(x + sg * 40 * s, cy + 50 * s), (x + sg * 55 * s, cy + 200 * s), (x + sg * 55 * s + sg * 25 * s, cy + 200 * s)], W8)
    hp = {"lap": [((-85, -120), (-30, 30)), ((85, -120), (30, 30))], "grip": [((-90, -130), (-115, 0)), ((90, -130), (115, 0))]}[hands]
    for (ex, ey), (hx, hy) in hp: p.line([neck, (x + ex * s, cy + ey * s), (x + hx * s, cy + hy * s)], W8)
    blink = ((t + ph) % 3.3) < 0.12
    head(p, x, cy - 370 * s, 120 * s, face, look, blink, who["hair"], who["hcol"], glasses, t)
# ---------------------------------------------------------------- props
def cloud(p, x, y, s, col=(255, 255, 255)):
    puffs = [(-120, 20, 70), (-50, -20, 90), (40, -35, 100), (120, 10, 75), (0, 30, 80)]
    for dx, dy, r in puffs: p.d.ellipse([(x + dx * s - r * s - 7) * SS, (y + dy * s - r * s - 7) * SS, (x + dx * s + r * s + 7) * SS, (y + dy * s + r * s + 7) * SS], fill=INK)
    for dx, dy, r in puffs: p.d.ellipse([(x + dx * s - r * s) * SS, (y + dy * s - r * s) * SS, (x + dx * s + r * s) * SS, (y + dy * s + r * s) * SS], fill=col)
def rot(x, y, s, a):
    c, sn = math.cos(a), math.sin(a); return lambda lx, ly: (x + (lx * c - ly * sn) * s, y + (lx * sn + ly * c) * s)
def seat_row(p, x, y, s, a, t, girl=True, face="shock", hair="up", grip=True):
    f = rot(x, y, s, a); W8 = 8 * max(0.6, s) ** 0.3
    for k in range(3):
        cx = (k - 1) * 210
        p.line([f(cx - 70, 60), f(cx - 80, 170)], W8, (120, 120, 130)); p.line([f(cx + 70, 60), f(cx + 80, 170)], W8, (120, 120, 130))
        p.poly([f(cx - 95, -300), f(cx + 95, -300), f(cx + 95, 0), f(cx - 95, 0)], (62, 110, 190), W8 * 0.8)
        p.poly([f(cx - 70, -300), f(cx + 70, -300), f(cx + 70, -245), f(cx - 70, -245)], (245, 245, 245), W8 * 0.6)
        p.poly([f(cx - 102, 0), f(cx + 102, 0), f(cx + 102, 62), f(cx - 102, 62)], (48, 88, 160), W8 * 0.8)
        if k != 1 or not girl:   # empty belt hanging
            sw = math.sin(t * 8 + k) * 20; p.line([f(cx - 60, 30), f(cx - 40 + sw, 110)], W8 * 0.9, (150, 150, 160)); p.line([f(cx + 60, 30), f(cx + 40 - sw, 110)], W8 * 0.9, (150, 150, 160))
    for sx in (-315, -105, 105, 315): p.line([f(sx, -120), f(sx, 0)], W8 * 1.6)
    if not girl: return
    fl = math.sin(t * 11) * 14
    p.poly([f(-45, -238), f(45, -238), f(85, 40), f(-85, 40)], PINK, W8 * 0.8)
    for sg in (-1, 1):
        p.line([f(sg * 38, 40), f(sg * 48 + fl * sg, 140), f(sg * 52 - fl * 0.5, 240)], W8)
        if grip: p.line([f(0, -250), f(sg * 92, -150), f(sg * 112, -40)], W8)
        else: p.line([f(0, -250), f(sg * 130, -300), f(sg * 160 + fl, -420)], W8)
    p.line([f(-95, 15), f(95, 15)], W8 * 1.4, (150, 150, 160)); p.poly([f(-18, 4), f(18, 4), f(18, 26), f(-18, 26)], (210, 210, 220), W8 * 0.5)
    hx, hy = f(0, -360); head(p, hx, hy, 105 * s, face, (0, 0.4), False, hair, BLONDE, False, t)
def plane(p, x, y, s, t, split=0.0, a=0.0):
    zig = [(0, 70), (-12, 45), (10, 18), (-10, -12), (12, -40), (0, -70)]
    front = [(0, -70), (-330, -70), (-400, -50), (-440, 0), (-400, 45), (-330, 70)] + zig
    back = [(0, -70), (330, -70), (420, -215), (485, -215), (465, -40), (440, 40), (330, 70)] + zig[::-1][:-1]
    for half, pts, ox, oy, ra in (("f", front, -230, -60, -0.35), ("b", back, 240, 140, 0.55)):
        f0 = rot(x - ox * split * s, y + oy * split * s, s, a - ra * split); f = lambda lx, ly, f0=f0: f0(-lx, ly)   # mirrored: nose points RIGHT (owner rule: things move right)
        if half == "f": p.poly([f(-150, 30), f(-50, 30), f(90, 170), f(20, 170)], (150, 155, 165), 6)
        else: p.poly([f(330, -10), f(420, -10), f(470, 30), f(390, 30)], (150, 155, 165), 5)
        p.poly([f(*q) for q in pts], (240, 240, 245), 7)
        p.line([f(-380 if half == "f" else 14, 28), f(-14 if half == "f" else 420, 28)], 10, RED)
        for wx in range(-320, 330, 52):
            if (half == "f") == (wx < -20) and abs(wx) > 22: q = f(wx, -18); p.circle(q[0], q[1], 13 * s, fill=(120, 190, 235), w=4)
        if half == "f": q = f(-400, -22); p.poly([f(-415, -40), f(-385, -40), f(-372, -14), f(-420, -14)], (120, 190, 235), 4)
        if split > 0.05:   # smoke + sparks from the torn edge
            for k in range(4):
                q = f(rnd := (k * 7 % 5) * 6, -50 + k * 30); rr = 30 + ((t * 80 + k * 30) % 60)
                p.circle(q[0] + (40 if half == "b" else -40) * k * 0.3, q[1] - rr, rr * 0.7 * s, fill=(110, 110, 115), w=4)
def bolt(p, x0, y0, x1, y1, seed, w=1.0):
    rr = random.Random(seed); pts = [(x0, y0)]; n = 7
    for k in range(1, n): u = k / n; pts.append((lerp(x0, x1, u) + rr.uniform(-60, 60), lerp(y0, y1, u)))
    pts.append((x1, y1)); p.line(pts, 30 * w); p.line(pts, 16 * w, (255, 236, 90))
def leaf(p, x, y, L, a, col, w=5):
    c, s_ = math.cos(a), math.sin(a)
    pts = [(x + (u * c - v * s_), y + (u * s_ + v * c)) for u, v in ((0, 0), (L * 0.35, -L * 0.28), (L, 0), (L * 0.35, L * 0.28))]
    p.poly(pts, col, w); p.line([pts[0], pts[2]], w * 0.7)
def tree(p, x, base, h, s, col=G2):
    p.poly([(x - 26 * s, base), (x - 16 * s, base - h), (x + 16 * s, base - h), (x + 26 * s, base)], BROWN, 6)
    for dx, dy, r in ((-90, 0, 110), (80, -20, 120), (0, -90, 130), (-40, 60, 90), (60, 60, 95)): p.circle(x + dx * s, base - h + dy * s, r * s, fill=col, w=6)
def canopy(p, y, s, cols, seed, dx=0):
    rr = random.Random(seed); x = -120 + dx % 160
    while x < W + 160: r = rr.uniform(70, 110) * s; p.circle(x, y + rr.uniform(-25, 25) * s, r, fill=rr.choice(cols), w=6); x += r * 1.3
def jungle(p, t, floor=1460, drift=0.0, light=True, leaves=True):
    bg(p, (28, 70, 50))
    for k in range(9): x = (k * 150 + drift * 0.4) % 1350 - 120; p.poly([(x - 20, floor), (x - 12, 0), (x + 12, 0), (x + 20, floor)], (60, 48, 38), 0)
    canopy(p, 120, 1.4, [G1, (30, 80, 52)], 4, drift * 0.3); canopy(p, 330, 1.1, [G1, G2], 5, drift * 0.5)
    for k in range(7): vx = (k * 170 + 60 + drift * 0.6) % 1300 - 100; p.line([(vx + 12 * math.sin(yy / 60 + k + t), yy) for yy in range(250, 700 + (k % 3) * 220, 40)], 6, (70, 120, 50))
    if light:
        d = rgba(p)
        for k, bx in enumerate((260, 620, 900)): d.polygon([((bx - 30) * SS, 300 * SS), ((bx + 40) * SS, 300 * SS), ((bx + 200) * SS, floor * SS), ((bx + 40) * SS, floor * SS)], fill=(255, 245, 190, 40))
    for k in range(5): tree(p, (k * 280 + 80 + drift * 0.7) % 1450 - 180, floor, 560 + (k % 2) * 160, 1.0, [G2, G3][k % 2])
    p.d.rectangle([0, floor * SS, W * SS, H * SS], fill=(78, 92, 46)); p.line([(0, floor), (W, floor)], 6)
    rr = random.Random(9)
    for k in range(14): lx = (rr.uniform(0, W) + drift) % (W + 200) - 100; leaf(p, lx, floor + rr.uniform(40, 420), rr.uniform(60, 110), rr.uniform(-3, 0), rr.choice([(150, 120, 60), (110, 130, 60), (170, 140, 70)]), 4)
    if leaves:
        for k, (lx, ly, a) in enumerate(((-30, 650, -0.4), (-40, 1050, 0.3), (1110, 820, math.pi + 0.3), (1110, 1250, math.pi - 0.4))):
            leaf(p, lx, ly, 260, a + 0.06 * math.sin(t * 2 + k), [G3, G4][k % 2], 7)
def falling_leaves(p, t, n=6, seed=3):
    rr = random.Random(seed)
    for k in range(n):
        x0, sp = rr.uniform(0, W), rr.uniform(120, 220); y = (rr.uniform(0, H) + t * sp) % (H + 100) - 50
        leaf(p, x0 + 40 * math.sin(t * 2 + k), y, 46, t * 2 + k, G4, 4)
def water(p, y0, y1, t, col=RIVER, speed=200):
    p.d.rectangle([0, y0 * SS, W * SS, y1 * SS], fill=col); p.line([(0, y0), (W, y0)], 6)
    rr = random.Random(2)
    for k in range(12):
        yy = rr.uniform(y0 + 20, y1 - 10); xx = (rr.uniform(0, W) + t * speed) % (W + 200) - 100
        p.line([(xx, yy), (xx + 40, yy - 8), (xx + 80, yy)], 5, (225, 240, 250))
def hut(p, x, base, s):
    for px in (-170, -60, 60, 170): p.line([(x + px * s, base), (x + px * s, base - 140 * s)], 9, BROWN)
    rect(p, x - 200 * s, base - 160 * s, x + 200 * s, base - 130 * s, (170, 120, 70), 6)
    rect(p, x - 180 * s, base - 380 * s, x - 150 * s, base - 160 * s, BROWN, 5); rect(p, x + 150 * s, base - 380 * s, x + 180 * s, base - 160 * s, BROWN, 5)
    p.poly([(x - 260 * s, base - 360 * s), (x, base - 560 * s), (x + 260 * s, base - 360 * s)], (214, 180, 100), 7)
    for k in range(6): p.line([(x - 200 * s + k * 80 * s, base - 370 * s), (x - 170 * s + k * 70 * s, base - 410 * s)], 5, (170, 130, 60))
def boat(p, x, y, s, t):
    b = 6 * math.sin(t * 3)
    p.poly([(x - 170 * s, y - 40 * s + b), (x + 170 * s, y - 40 * s + b), (x + 120 * s, y + 20 * s + b), (x - 140 * s, y + 20 * s + b)], (150, 90, 50), 6)
    rect(p, x + 150 * s, y - 90 * s + b, x + 200 * s, y - 30 * s + b, (60, 60, 65), 5)
def house(p, x, base, s, col):
    rect(p, x - 80 * s, base - 120 * s, x + 80 * s, base, col, 6); p.poly([(x - 105 * s, base - 115 * s), (x, base - 200 * s), (x + 105 * s, base - 115 * s)], (214, 180, 100), 6); rect(p, x - 20 * s, base - 70 * s, x + 20 * s, base, BROWN, 4)
def storm_bg(p, t, col=STORM):
    bg(p, col)
    for k in range(5): cloud(p, (k * 300 - t * 120) % 1500 - 200, 200 + (k % 3) * 520, 1.4, (110, 115, 140))
    for k in range(40):
        rx = (k * 97 + t * 60) % W; ry = (k * 211 + t * 1400) % H; p.line([(rx, ry), (rx - 14, ry + 60)], 4, (190, 200, 230))
# ---------------------------------------------------------------- shots
def s_hook(p, t):   # frame 1: girl strapped in a seat row, tumbling through clouds
    bg(p, (120, 180, 235))
    for k in range(7): cloud(p, (k * 330 + 140) % 1300 - 110, (k * 380 - t * 1100) % 2500 - 300, 1.3 + 0.3 * (k % 2))
    for k in range(18): lx = (k * 137) % W; ly = (k * 293 - t * 2400) % 2300 - 200; p.line([(lx, ly), (lx, ly + 160)], 5, (235, 245, 255))
    seat_row(p, 540 + 30 * math.sin(t * 1.3), 1230, 1.12, 0.22 * math.sin(t * 1.7) + 0.08, t)
    label(p, "SHE FELL", 190, (255, 255, 255), 104, 8); label(p, "2 MILES", 325, RED, 165, 8)
def s_hook2(p, t):   # wide: tiny seat row high above the endless jungle
    bg(p, (150, 200, 240)); canopy(p, 1500, 0.8, [G1, G2, G3], 7, -t * 40); canopy(p, 1640, 1.0, [G2, G3], 8, -t * 70); canopy(p, 1820, 1.3, [G1, G2, G4], 9, -t * 100)
    for k in range(4): cloud(p, (k * 380 + 100) % 1300 - 100, (k * 300 + 300 - t * 500) % 1400 - 100, 0.9)
    seat_row(p, 560, 520 + t * 220, 0.33, t * 1.4, t)
    label(p, "OUT OF THE SKY", 220, INK, 92)
def s_strap(p, t):   # close: the lap belt, hands gripping, clouds streaking past
    bg(p, (120, 180, 235))
    for k in range(10): lx = (k * 173) % W; ly = (k * 293 - t * 2600) % 2300 - 200; p.line([(lx, ly), (lx, ly + 200)], 7, (240, 248, 255))
    rect(p, 40, 300, 1040, 1180, (62, 110, 190), 9); rect(p, 0, 1180, W, 1500, (48, 88, 160), 9)
    p.poly([(250, 300), (830, 300), (920, 1420), (160, 1420)], PINK, 9)
    for sg in (-1, 1):
        p.line([(540 + sg * 300, 650), (540 + sg * 420, 950), (540 + sg * 470, 1210)], 26)
        p.circle(540 + sg * 470, 1215, 62)
    sq = 8 * math.sin(t * 20)
    p.poly([(60, 1230 + sq * 0.3), (1020, 1230 - sq * 0.3), (1020, 1330 - sq * 0.3), (60, 1330 + sq * 0.3)], (150, 150, 160), 8)
    rect(p, 450, 1200, 630, 1360, (215, 215, 225), 8); rect(p, 485, 1240, 595, 1320, (160, 160, 170), 5)
    label(p, "STILL STRAPPED IN", 200, INK, 84)
def s_lived(p, t):   # eyes snap open: alive
    bg(p, G1); canopy(p, 1700, 1.4, [G2, G3], 3); canopy(p, 120, 1.4, [G2, G3], 5)
    head(p, 540, 1020, 420, "closed" if t < 0.45 else "shock", (0, -0.4), False, "long", BLONDE)
    if t > 0.45:
        for k in range(8): a = k / 8 * 2 * math.pi; r0 = 470 + 30 * math.sin(t * 8); p.line([(540 + math.cos(a) * r0, 1020 + math.sin(a) * r0), (540 + math.cos(a) * (r0 + 70), 1020 + math.sin(a) * (r0 + 70))], 10, (255, 230, 90))
    label(p, "AND SHE LIVED", 320, (255, 230, 90), 104, 7)
def s_xmas(p, t):   # plane over the Amazon, Christmas Eve 1971
    bg(p, SKY); canopy(p, 1450, 0.9, [G1, G2], 1, -t * 30); canopy(p, 1600, 1.1, [G2, G3], 2, -t * 50); canopy(p, 1790, 1.4, [G1, G3, G4], 3, -t * 80)
    for k in range(3): cloud(p, (k * 420 - t * 160) % 1500 - 200, 700 + k * 140, 0.8)
    plane(p, lerp(250, 760, t / 2.6), 960, 0.95, t)  # nose points right, flies right
    p.d.rectangle([0, 0, W * SS, 420 * SS], fill=(130, 205, 240))
    label(p, "CHRISTMAS EVE", 210, (40, 120, 60), 104); label(p, "1971", 345, RED, 140)
    for k in range(10): sx = 120 + k * 95; sy = (k * 77 + t * 120) % 420; p.circle(sx, sy, 7, fill=(255, 255, 255), w=0)
def s_window(p, t):   # POV out of the plane window: the Amazon
    bg(p, (225, 222, 210))
    win = [(540 + math.cos(a / 30 * 2 * math.pi) * 330, 900 + math.sin(a / 30 * 2 * math.pi) * 470) for a in range(30)]
    p.d.polygon([(x * SS, y * SS) for x, y in win], fill=(150, 200, 240))
    lay = Image.new("RGB", p.im.size); lp = Pen(lay, 3); lp.d.rectangle([0, 0, W * SS, H * SS], fill=(150, 200, 240))
    canopy(lp, 900, 0.7, [G1, G2], 3, -t * 60); lp.d.rectangle([0, 960 * SS, W * SS, H * SS], fill=G2); canopy(lp, 1000, 0.6, [G1, G3], 4, -t * 80); canopy(lp, 1150, 0.7, [G2, G4], 5, -t * 100); canopy(lp, 1300, 0.8, [G1, G3], 6, -t * 120)
    rv = [(x, 1100 + 120 * math.sin((x + t * 120) / 140)) for x in range(-50, W + 60, 40)]; lp.line(rv, 26, RIVER)
    cloud(lp, 400 - t * 90, 620, 0.5); cloud(lp, 800 - t * 60, 760, 0.4)
    m = Image.new("L", p.im.size, 0); ImageDraw.Draw(m).polygon([(x * SS, y * SS) for x, y in win], fill=255); p.im.paste(lay, (0, 0), m)
    p.d.line([(x * SS, y * SS) for x, y in win + [win[0]]], fill=(190, 190, 195), width=40 * SS); p.line(win + [win[0]], 9)
    label(p, "THE AMAZON", 230, (40, 120, 60), 110)
def cabin(p, t):
    bg(p, (232, 226, 212)); rect(p, -20, 120, W + 20, 330, (205, 200, 190), 7)
    for k in range(4): p.line([(k * 280 + 60, 330), (k * 280 + 60, 230)], 5)
    win = [(140 + math.cos(a / 24 * 2 * math.pi) * 90, 640 + math.sin(a / 24 * 2 * math.pi) * 130) for a in range(24)]
    p.poly(win, (150, 200, 240), 9); p.circle(140, 700, 60, fill=G2, w=0)
    rect(p, -20, 1560, W + 20, H + 20, (120, 110, 120), 6)
    for k, sx in enumerate((330, 700, 1070)):
        rect(p, sx - 170, 520, sx + 170, 1180, (62, 110, 190), 8); rect(p, sx - 120, 520, sx + 120, 600, (245, 245, 245), 6)
        rect(p, sx - 185, 1180, sx + 185, 1290, (48, 88, 160), 8)
    for ax in (145, 515, 885): rect(p, ax - 25, 1000, ax + 25, 1180, (80, 80, 90), 6)
def s_cabin(p, t):   # sitting next to her mom
    cabin(p, t)
    seated(p, 330, 1180, 1.2, t, "smile", (1, 0), glasses=True)
    seated(p, 700, 1180, 1.2, t, "smile", (-1, 0), who=MOM, ph=1.3)
    if t > 0.5: p.poly([(560, 300), (930, 300), (930, 430), (600, 430), (560, 480), (575, 430), (560, 430)], (255, 255, 255), 6); p.text(745, 365, "MOM", 92, RED)
def s_bolt(p, t):   # lightning hits the plane
    storm_bg(p, t); sh = 10 * math.sin(t * 50) * (t > 0.3)
    plane(p, 560 + sh, 1050, 1.0, t)
    if 0.3 < t < 0.75 or 0.9 < t < 1.05: bolt(p, 760, -20, 520, 1090, int(t * 20)); flash(p, max(0, 0.55 - (t - 0.3) * 1.4))
    label(p, "LIGHTNING", 250, (255, 236, 90), 130, 7)
def s_break(p, t):   # the plane breaks apart mid-air
    storm_bg(p, t, (60, 62, 96)); u = ease(t / 1.4)
    plane(p, 540, 1000, 1.15, t, split=u * 0.6, a=0.05)
    rr = random.Random(6)
    for k in range(16):
        ang = rr.uniform(0, 2 * math.pi); dist = u * rr.uniform(150, 650); x, y = 540 + math.cos(ang) * dist, 1000 + math.sin(ang) * dist + u * 200
        f = rot(x, y, 1, t * rr.uniform(3, 8)); p.poly([f(-18, -10), f(18, -14), f(14, 12), f(-16, 10)], rr.choice([(240, 240, 245), (62, 110, 190), (150, 155, 165)]), 4)
    flash(p, max(0, 0.6 - t * 2))
    label(p, "MID-AIR", 260, (255, 255, 255), 140, 7)
def s_hands(p, t):   # holding her mom's hand
    bg(p, (232, 226, 212)); win = [(150 + math.cos(a / 24 * 2 * math.pi) * 90, 560 + math.sin(a / 24 * 2 * math.pi) * 130) for a in range(24)]; p.poly(win, (150, 200, 240), 9)
    rect(p, 280, 380, 560, 1000, (62, 110, 190), 8); rect(p, 600, 380, 880, 1000, (62, 110, 190), 8); rect(p, 320, 380, 520, 460, (245, 245, 245), 6); rect(p, 640, 380, 840, 460, (245, 245, 245), 6)
    rect(p, -20, 980, W + 20, H + 20, (48, 88, 160), 0); p.line([(0, 980), (W, 980)], 7)
    sq = 6 * math.sin(t * 4)
    p.poly([(-40, 1290), (470, 1180 + sq), (470, 1290 + sq), (-40, 1420)], TEAL, 8)
    p.poly([(W + 40, 1300), (600, 1200 - sq), (600, 1310 - sq), (W + 40, 1430)], PINK, 8)
    p.circle(495, 1235 + sq, 105); p.circle(585, 1250 - sq, 105)
    for k in range(3): p.line([(480 + k * 30, 1160), (500 + k * 30, 1200)], 6)
    p.d.ellipse([(530 - 18) * SS, (1000 - 18 + 4 * math.sin(t * 5)) * SS, (530 + 18) * SS, (1000 + 18 + 4 * math.sin(t * 5)) * SS], fill=RED)
    p.poly([(510, 990), (530, 1040 + 4 * math.sin(t * 5)), (550, 990)], RED, 0)
def s_alone(p, t):   # the next: her hand is empty, she's alone in the storm
    storm_bg(p, t, (40, 42, 70))
    p.poly([(W + 40, 1300), (600, 1200), (600, 1310), (W + 40, 1430)], PINK, 8); gx = 560 - 25 * math.sin(t * 9)
    p.circle(gx, 1255, 105)
    for k in range(3): p.line([(gx - 90 - k * 10, 1180 + k * 50), (gx - 150 - k * 20, 1170 + k * 55)], 8)
    if t < 0.35: p.circle(495 - t * 1500, 1235 + t * 600, 105); p.poly([(-40 - t * 1500, 1290), (470 - t * 1500, 1180 + t * 600), (470 - t * 1500, 1290 + t * 600), (-40 - t * 1500, 1420)], TEAL, 8)
    for k in range(6): wy = 500 + k * 170; wx = (k * 211 + t * 1600) % 1500 - 300; p.line([(wx, wy), (wx + 220, wy)], 6, (200, 205, 230))
    label(p, "ALONE", 420, (255, 255, 255), 170, 8)
def s_spin(p, t):   # spinning toward the jungle; the canopy rushes up
    bg(p, (150, 200, 240)); g = 1 + t * 0.6
    canopy(p, 1650 - 200 * t, 1.0 * g, [G1, G2, G3], 7); canopy(p, 1800 - 220 * t, 1.25 * g, [G2, G3, G4], 8); p.d.rectangle([0, int((1880 - 230 * t) * SS), W * SS, H * SS], fill=G1)
    for k in range(20): lx = (k * 137) % W; ly = (k * 293 - t * 2600) % 2300 - 200; p.line([(lx, ly), (lx, ly + 180)], 5, (240, 248, 255))
    seat_row(p, 540, 900, 0.75, t * 4.2, t)
    for k in range(3): a = t * 4.2 + k * 2.1; p.d.arc([(540 - 420) * SS, (900 - 420) * SS, (540 + 420) * SS, (900 + 420) * SS], math.degrees(a), math.degrees(a) + 50, fill=INK, width=8 * SS)
    label(p, "SPINNING", 230, INK, 120)
def s_row(p, t):   # a row of three seats, two of them empty
    bg(p, (150, 200, 240))
    for k in range(4): cloud(p, (k * 350 + 120) % 1300 - 100, (k * 420 - t * 900) % 2100 - 200, 1.0)
    seat_row(p, 540, 1080, 1.15, 0.12 * math.sin(t * 3), t, face="shock")
    for sx, lab in ((290, "EMPTY"), (790, "EMPTY")):
        p.text(sx, 590, lab, 60, RED); p.line([(sx, 630), (sx, 700)], 7, RED); p.poly([(sx - 25, 690), (sx + 25, 690), (sx, 730)], RED, 0)
    label(p, "A ROW OF 3 SEATS", 300, INK, 90)
def s_wake(p, t):   # wakes up on the jungle floor next to the seats
    jungle(p, t, floor=1260, leaves=False)
    f = rot(820, 1330, 0.75, -1.25)
    for k in range(3):
        cx = (k - 1) * 210; p.poly([f(cx - 95, -300), f(cx + 95, -300), f(cx + 95, 0), f(cx - 95, 0)], (62, 110, 190), 6); p.poly([f(cx - 102, 0), f(cx + 102, 0), f(cx + 102, 62), f(cx - 102, 62)], (48, 88, 160), 6)
    # lying on her back
    x, y, s = 200, 1540, 1.0
    p.poly([(x + 120, y - 40), (x + 380, y - 45), (x + 420, y + 40), (x + 110, y + 40)], PINK, 7)
    p.line([(x + 130, y - 20), (x + 260, y + 50), (x + 380, y + 40)], 8)
    p.line([(x + 390, y + 10), (x + 520, y - 70), (x + 640, y + 10)], 8); p.line([(x + 390, y + 20), (x + 560, y + 30), (x + 680, y + 20)], 8)
    head(p, x, y - 10, 110, "closed" if t < 0.7 else "shock", (0.3, -1), False, "long", BLONDE)
    falling_leaves(p, t, 5)
    if t > 0.7: p.text(200, 1310, "!", 140, RED)
def s_bone(p, t):   # broken collarbone (x-ray)
    bg(p, (18, 30, 52)); BONE = (225, 235, 245)
    for k in range(0, W, 60): p.d.line([(k * SS, 0), (k * SS, H * SS)], fill=(26, 42, 70), width=2 * SS)
    p.circle(540, 640, 230, fill=(40, 60, 92), w=7)
    for k in range(5): rect(p, 515, 880 + k * 70, 565, 930 + k * 70, BONE, 5)
    for sg in (-1, 1):
        p.line([(540 + sg * 40, 1000), (540 + sg * 200, 980), (540 + sg * 380, 1010)], 34); p.line([(540 + sg * 40, 1000), (540 + sg * 200, 980), (540 + sg * 380, 1010)], 22, BONE)
        p.circle(540 + sg * 400, 1020, 50, fill=BONE, w=6)
        p.line([(540 + sg * 400, 1070), (540 + sg * 440, 1500)], 30); p.line([(540 + sg * 400, 1070), (540 + sg * 440, 1500)], 18, BONE)
        for k in range(4): p.d.arc([(540 - 120 - k * 30) * SS, (1080 + k * 90) * SS, (540 + 120 + k * 30) * SS, (1200 + k * 90) * SS], 200 if sg < 0 else 270, 270 if sg < 0 else 340, fill=BONE, width=12 * SS)
    p.line([(720, 940), (700, 975), (735, 990), (712, 1030)], 9, RED)
    pr = 110 + 15 * math.sin(t * 10); p.circle(720, 985, pr, fill=None, w=9); p.d.ellipse([(720 - pr) * SS, (985 - pr) * SS, (720 + pr) * SS, (985 + pr) * SS], outline=RED, width=9 * SS)
    label(p, "BROKEN", 230, (255, 255, 255), 110); label(p, "COLLARBONE", 350, RED, 120)
def s_shoe(p, t):   # one shoe
    jungle(p, t, floor=1350)
    juli(p, 540, 1400, 1.45, t, "sad", "tired", look=(0, 1), shoe=(0, 1))
    pr = 80 + 8 * math.sin(t * 9); p.d.ellipse([(431 - pr) * SS, (1395 - pr) * SS, (431 + pr) * SS, (1395 + pr) * SS], outline=RED, width=9 * SS)
    label(p, "ONE SHOE", 1640, (255, 255, 255), 120, 8)
def s_blur(p, t):   # POV with no glasses: the jungle is a blur
    jungle(p, t, floor=1300, drift=t * 40)
    sm = p.im.resize((W // 10, H // 10), Image.BILINEAR).filter(ImageFilter.GaussianBlur(2.5 + 1.5 * math.sin(t * 3))); p.im.paste(sm.resize(p.im.size, Image.BILINEAR)); p.d = ImageDraw.Draw(p.im)
    for sg in (-1, 1): p.circle(540 + sg * 150, 1500, 105, fill=None, w=10)
    p.line([(495, 1500), (585, 1500)], 10); p.line([(330, 1430), (430, 1580)], 8, RED); p.line([(650, 1580), (750, 1430)], 8, RED)
    label(p, "NO GLASSES", 270, (255, 255, 255), 120, 8)
def s_mom(p, t):   # calling for her mom: nobody
    jungle(p, t, floor=1500)
    juli(p, 420, 1700, 1.25, t, "sad", "call", look=(1, -0.3), shoe=(0, 1))
    for k in range(3):
        u = ((t * 0.9 + k / 3) % 1); p.d.arc([(560 + 200 * u - 60) * SS, (870 - 80 - 60 * u) * SS, (560 + 200 * u + 60) * SS, (870 + 80 + 60 * u) * SS], -50, 50, fill=(255, 255, 255), width=7 * SS)
    p.text(740, 560, "MOM?!", 150, (255, 255, 255), 8); p.text(880, 760, "mom?", 70, (200, 220, 200))
def s_rule(p, t):   # flashback: her parents teach her the rule by a river
    bg(p, (236, 214, 168)); rect(p, -20, 1250, W + 20, H + 20, (196, 172, 120), 6); water(p, 1350, 1560, t, (150, 170, 170), 120)
    tree(p, 150, 1250, 600, 1.0, (150, 160, 110)); tree(p, 960, 1250, 520, 0.9, (140, 150, 100))
    person(p, 360, 1300, 1.0, t, "calm", "point", look=(1, 0.5), hair="curly", shirt=(150, 140, 120), glasses=True)
    mom(p, 820, 1300, 0.95, t, "smile", "stand", look=(-1, 0), dress=(140, 160, 150), hcol=(110, 90, 70))
    juli(p, 600, 1300, 0.62, t, "calm", "stand", look=(-1, -0.6), dress=(200, 150, 140), hcol=(210, 180, 110))
    for k in range(18): p.d.ellipse([(k * 60 + 10) * SS, 0, (k * 60 + 40) * SS, 30 * SS], fill=INK); p.d.ellipse([(k * 60 + 10) * SS, (H - 30) * SS, (k * 60 + 40) * SS, H * SS], fill=INK)
    label(p, "ONE RULE", 290, BROWN, 140)
def s_water(p, t):   # find water: a trickling creek
    jungle(p, t, floor=1100, leaves=False)
    cr = [(x, 1500 + 160 * math.sin(x / 210)) for x in range(-40, W + 60, 40)]
    p.line(cr, 150); p.line(cr, 134, RIVER)
    for k in range(10): u = ((k / 10 + t * 0.6) % 1); x = -40 + u * (W + 100); y = 1500 + 160 * math.sin(x / 210); p.line([(x - 20, y), (x + 20, y - 6)], 6, (230, 245, 255))
    juli(p, 820, 1340, 0.95, t, "shock", "point", look=(-1, 1), flip=-1, shoe=(0, 1))
    label(p, "FIND WATER", 260, (150, 210, 255), 130, 8)
def s_follow(p, t):   # overhead map: creek -> river -> people
    bg(p, G2); rr = random.Random(4)
    for k in range(40): p.circle(rr.uniform(0, W), rr.uniform(400, H), rr.uniform(40, 80), fill=rr.choice([G1, G3]), w=5)
    path = [(200 + 120 * math.sin(y / 180), y) for y in range(420, 1500, 30)] + [(200 + k * 30, 1500 + 120 * math.sin(k / 6)) for k in range(1, 25)]
    for k in range(len(path) - 1): p.line([path[k], path[k + 1]], 12 + k * 0.9); p.line([path[k], path[k + 1]], 6 + k * 0.7, RIVER)
    for hx in (840, 960): house(p, hx, 1560, 0.8, (230, 220, 190))
    u = ease(t / 1.0); q = path[min(len(path) - 1, int(u * (len(path) - 1)))]; p.circle(q[0], q[1], 30, fill=RED, w=6)
    label(p, "FOLLOW IT", 250, (255, 255, 255), 130, 8)
def s_people(p, t):   # that's where people are
    bg(p, SKY); rect(p, -20, 1150, W + 20, H + 20, (110, 160, 80), 6); water(p, 1450, 1700, t)
    for k, hx in enumerate((180, 450, 760, 980)): house(p, hx, 1150 + (k % 2) * 30, 1.1, [(230, 220, 190), (220, 190, 160)][k % 2])
    for k, px in enumerate((300, 600, 880)): person(p, px, 1430, 0.42, t + k, "smile", "wave" if k != 1 else "walk", ph=k, shirt=[(200, 80, 60), (60, 120, 200), (230, 180, 60)][k])
    boat(p, 540 + 40 * math.sin(t), 1560, 0.8, t)
    label(p, "PEOPLE", 300, RED, 150)
def s_walk(p, t):   # so she walks, ankle-deep in the creek
    jungle(p, t, floor=1300, drift=-t * 260, leaves=False); water(p, 1500, H, t, speed=-260)
    juli(p, 520, 1640, 1.15, t, "sad", "walk", look=(1, 0), shoe=(0, 1))
    for k in range(3): xs = 520 + (k - 1) * 70; p.d.arc([(xs - 40) * SS, (1620) * SS, (xs + 40) * SS, 1660 * SS], 180, 360, fill=(230, 245, 255), width=6 * SS)
    leaf(p, -30, 760, 300, -0.3 + 0.05 * math.sin(t * 3), G4, 7)
def s_days(p, t):   # for days: day/night cycling over the river, tally marks
    cyc = (t * 2.2) % 1; day = 0.5 + 0.5 * math.cos(cyc * 2 * math.pi)
    sky = tuple(int(lerp(a, b, day)) for a, b in zip((25, 30, 70), (130, 205, 240))); bg(p, sky)
    a = cyc * 2 * math.pi
    p.circle(540 - math.sin(a) * 420, 1100 - math.cos(a) * 520, 80, fill=(255, 215, 70), w=7); p.circle(540 + math.sin(a) * 420, 1100 + math.cos(a) * 520, 60, fill=(235, 235, 245), w=6)
    canopy(p, 1250, 1.2, [G1, G2], 3); p.d.rectangle([0, 1300 * SS, W * SS, H * SS], fill=G1); water(p, 1450, 1650, t)
    juli(p, 540, 1520, 0.5, t, "sad", "walk", shoe=(0, 1))
    n = min(8, 1 + int(t * 6))
    for k in range(n):
        if k == 4: p.line([(190, 340), (450, 230)], 11, RED); continue
        x = 220 + k * 60 if k < 4 else 560 + (k - 5) * 60
        p.line([(x, 200), (x + 8, 370)], 11, RED)
    label(p, "FOR DAYS", 500, (255, 255, 255), 120, 8)
def s_day9(p, t):   # ninth day: pushing through the leaves, she sees something
    jungle(p, t, floor=1450)
    juli(p, 470, 1700, 1.2, t, "sad" if t < 0.5 else "shock", "push", look=(1, 0), shoe=(0, 1))
    for k, a in enumerate((0.25, -0.25)): leaf(p, 1130 + 80 * ease(t / 0.6), 760 + k * 520, 400, math.pi + a + 0.35 * ease(t / 0.6) * (1 if k else -1), [G3, G4][k], 8)
    label(p, "DAY 9", 260, (255, 230, 90), 150, 8)
def s_hut(p, t):   # a hut by the river
    bg(p, (150, 200, 230)); canopy(p, 380, 1.3, [G1, G2], 2); p.d.rectangle([0, 440 * SS, W * SS, 1300 * SS], fill=G1)
    tree(p, 120, 1300, 650, 1.0, G2); tree(p, 1000, 1300, 560, 1.0, G3)
    rect(p, -20, 1300, W + 20, 1420, (120, 110, 60), 6); water(p, 1420, H, t, speed=80)
    hut(p, 620, 1330, 1.2); boat(p, 540, 1560, 1.0, t)
    juli(p, lerp(80, 220, t / 1.6), 1330, 0.55, t, "smile", "walk", shoe=(0, 1))
    label(p, "A HUT", 230, (255, 255, 255), 140, 8)
def s_wait(p, t):   # and waits: alone in the hut at night, rain
    bg(p, (30, 34, 66))
    for k in range(50): rx = (k * 97) % W; ry = (k * 211 + t * 1500) % H; p.line([(rx, ry), (rx - 10, ry + 50)], 4, (150, 160, 210))
    rect(p, 80, 480, 1000, 1520, (90, 66, 46), 8); rect(p, 140, 540, 940, 1460, (40, 34, 40), 0)
    p.poly([(0, 520), (540, 160), (W, 520)], (150, 124, 70), 8); rect(p, -20, 1520, W + 20, H + 20, (110, 80, 50), 6)
    glow(p, 540, 1200, 380, (255, 220, 160), 50)
    x, cy = 540, 1400; s = 1.15
    p.poly([(x - 140 * s, cy - 40 * s), (x + 140 * s, cy - 40 * s), (x + 150 * s, cy + 100 * s), (x - 150 * s, cy + 100 * s)], PINK, 7)
    for sg in (-1, 1): p.line([(x + sg * 30, cy - 330), (x + sg * 120, cy - 120), (x + sg * 70, cy - 60)], 8)
    for sg in (-1, 1): p.line([(x + sg * 60, cy + 60), (x + sg * 100, cy - 160), (x + sg * 140, cy + 100)], 8)
    head(p, x, cy - 430, 140, "sad", (0, 0.6), ((t % 2.4) < 0.12), "long", BLONDE)
    label(p, "AND WAITS", 330, (255, 255, 255), 120, 8)
def s_lumber(p, t):   # the lumberjacks arrive
    jungle(p, t, floor=1500, leaves=False)
    hut(p, 280, 1530, 1.0)
    x, cy = 280, 1300; head(p, x, cy - 130, 70, "shock", (1, 0), False, "long", BLONDE); p.poly([(x - 60, cy - 60), (x + 60, cy - 60), (x + 75, cy + 30), (x - 75, cy + 30)], PINK, 5)
    for k, (bx, sh) in enumerate(((580, (60, 110, 170)), (750, (200, 120, 50)), (920, (90, 140, 70)))):
        person(p, bx + lerp(260, 0, ease(t / 1.0)), 1720 - (k % 2) * 30, 0.72, t + k, "calm", "walk" if t < 1.0 else ("axe" if k == 1 else "stand"), look=(-1, 0), flip=-1, hair="hat", shirt=sh, ph=k)
    label(p, "LUMBERJACKS", 250, (255, 230, 90), 120, 8)
def s_spirit(p, t):   # they think she's a spirit
    jungle(p, t, floor=1500, light=False, leaves=False); rgba(p).rectangle([0, 0, W * SS, H * SS], fill=(10, 20, 40, 110))
    glow(p, 330, 1250, 420, (220, 240, 255), 180 + 40 * math.sin(t * 5))
    juli(p, 330, 1660, 1.0, t, "sad", "stand", look=(1, 0), shoe=(0, 1), dress=(235, 230, 245), hcol=(245, 235, 200))
    for k in range(5): wy = 900 + k * 120; wx = 330 + 230 * math.sin(t * 2 + k); p.line([(wx - 40, wy), (wx + 40, wy - 10)], 5, (230, 240, 255))
    for k, (bx, sh) in enumerate(((720, (60, 110, 170)), (900, (200, 120, 50)))):
        person(p, bx, 1740, 0.9, t, "shock", "hands_head", look=(-1, 0), flip=-1, hair="hat", shirt=sh)
    label(p, "A SPIRIT?!", 270, (255, 255, 255), 150, 8)
def s_name(p, t):   # name card
    bg(p, (240, 225, 190)); g = ease(t / 0.5)
    p.circle(540, 820, 360, fill=G3, w=10)
    head(p, 540, 830, 250, "smile", (0, 0), ((t % 2.8) < 0.12), "long", BLONDE, glasses=True)
    p.poly([(400, 1080), (680, 1080), (760, 1180), (320, 1180)], PINK, 8)
    rect(p, 80, 1290, 1000, 1560, (255, 255, 255), 9)
    p.text(540, 1370, "JULIANE", 120 * (0.8 + 0.2 * g), RED); p.text(540, 1490, "KOEPCKE", 120 * (0.8 + 0.2 * g), INK)
    p.text(540, 330, "AGE 17", 90, INK)
def s_92(p, t):   # out of 92 people on that plane
    bg(p, (232, 226, 212)); n = min(92, int(t / 1.6 * 92) + 1)
    for k in range(n):
        r, c = divmod(k, 8); x = 120 + c * 120 + (240 if r == 11 else 0); y = 520 + r * 98
        p.circle(x, y, 38, w=4); p.d.ellipse([(x - 4) * SS, (y - 2) * SS, (x + 4) * SS, (y + 6) * SS], fill=INK); p.d.ellipse([(x + 12) * SS, (y - 2) * SS, (x + 20) * SS, (y + 6) * SS], fill=INK)
    label(p, f"{n} ON BOARD", 300, INK, 120)
def s_one(p, t):   # she was the only one who survived
    bg(p, (30, 30, 40)); u = ease(t / 0.8)
    for k in range(92):
        r, c = divmod(k, 8); x = 120 + c * 120 + (240 if r == 11 else 0); y = 520 + r * 98
        if k == 43: continue
        g = int(lerp(255, 70, u)); p.circle(x, y, 38, fill=(g, g, g), w=4)
    k = 43; r, c = divmod(k, 8); x, y = 120 + c * 120, 520 + r * 98
    glow(p, x, y, 200 + 20 * math.sin(t * 5), (255, 220, 120), 200 * u)
    head(p, x, y, 38 + 40 * u, "calm", (0, 0), False, "long", BLONDE)
    label(p, "1 SURVIVED", 300, (255, 220, 90), 140, 8)
S = [("a seventeen", s_hook, 1.0, 1.1, 0), ("out of the sky", s_hook2, 1.0, 1.12, 0), ("still strapped", s_strap, 1.12, 1.0, 4), ("and she lived", s_lived, 1.0, 1.12, 0),
     ("it's christmas", s_xmas, 1.0, 1.06, 0), ("she's on a plane", s_window, 1.0, 1.1, 0), ("sitting next", s_cabin, 1.1, 1.0, 0), ("then lightning", s_bolt, 1.0, 1.1, 10),
     ("it breaks", s_break, 1.0, 1.04, 14), ("one second", s_hands, 1.15, 1.0, 0), ("the next", s_alone, 1.0, 1.12, 6), ("spinning toward", s_spin, 1.0, 1.15, 5),
     ("in a row", s_row, 1.12, 1.0, 3), ("she wakes", s_wake, 1.0, 1.1, 0), ("broken collarbone", s_bone, 1.0, 1.12, 0), ("one shoe", s_shoe, 1.0, 1.2, 0),
     ("her glasses", s_blur, 1.0, 1.08, 0), ("her mom is", s_mom, 1.12, 1.0, 0), ("but her parents", s_rule, 1.0, 1.08, 0), ("find water", s_water, 1.0, 1.1, 0),
     ("and follow it", s_follow, 1.0, 1.1, 0), ("that's where", s_people, 1.08, 1.0, 0), ("so she walks", s_walk, 1.0, 1.06, 0), ("for days", s_days, 1.0, 1.08, 0),
     ("on the ninth", s_day9, 1.0, 1.12, 0), ("she finds a", s_hut, 1.0, 1.1, 0), ("and waits", s_wait, 1.1, 1.0, 0), ("when the lumberjacks", s_lumber, 1.0, 1.08, 0),
     ("they think", s_spirit, 1.0, 1.12, 3), ("her name is", s_name, 1.0, 1.1, 0), ("out of ninety", s_92, 1.0, 1.05, 0), ("she was the", s_one, 1.0, 1.15, 0)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 4 or x[0][-1:] in '.,?!":': GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 58)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T)
    ImageDraw.Draw(o).text((W / 2, 1790), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i)
    st[1](p, t)
    z = lerp(st[2], st[3], ease(u)); shk = st[4] * math.exp(-t * 1.5)
    ox, oy = shk * math.sin(T * 63), shk * math.cos(T * 47)
    cx, cy = W * SS / 2 + ox * SS, H * SS / 2 + oy * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    if z < 1.02 and shk > 0.5: z2 = 1.02; hw, hh = W * SS / 2 / z2, H * SS / 2 / z2; cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    o = im.resize((W, H), Image.LANCZOS, box=(cx - hw, cy - hh, cx + hw, cy + hh))
    if t < 0.12 and i > 0: o = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), o, 0.55 + t / 0.12 * 0.45)   # quick white pop on each cut
    subtitle(o, T)
    return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END; T = s[0] + (nxt - s[0]) * 0.7
            tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (180 * cols, 320 * rows)); [sh.paste(tl, (180 * (k % cols), 320 * (k // cols))) for k, tl in enumerate(tiles)]; sh.save(f"{JOB}/review.png"); print(len(SHOTS), END)
    elif sys.argv[1] == "one":
        frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            T = fr / FPS; o = frame(T)
            if T > END - 0.4: o = Image.blend(Image.new("RGB", (W, H)), o, max(0, (END - T) / 0.4))
            pr.stdin.write(o.tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
