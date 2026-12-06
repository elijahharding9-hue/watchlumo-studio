"""LONG VIDEO: What If You Were The Last Person On Earth? (Full Version). 16:9 landscape, stickman marker style.
Shared helpers from juliane.py (patched to 1920x1080). Owner rule: everything that moves goes LEFT TO RIGHT."""
import math, subprocess, sys, json, random, os
os.environ.setdefault("JDIR", "/home/claude/jul")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import juliane as J
W, H, FPS, SS = 1920, 1080, 30, 2
J.W, J.H = W, H
from juliane import Pen, rect, rgba, glow, head, person, cloud, bolt, leaf, tree, canopy, lerp, ease, INK, RED, MARK, F
JOB = os.environ.get("LDIR", "/home/claude/lplong")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    q = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(q)] == q]; return WORDS[hits[n]][1] - 0.1
END = WORDS[-1][2] + 2.0
YEL, SKY, NIGHT, ROAD, GRASS, BROWN = (255, 226, 70), (130, 205, 240), (24, 28, 58), (110, 110, 118), (110, 165, 85), (130, 86, 52)
HOOD = (70, 120, 200); SUIT = (235, 238, 242)
def bg(p, col): p.d.rectangle([0, 0, W * SS, H * SS], fill=col)
def band(p, y0, y1, col, line=True):
    p.d.rectangle([0, y0 * SS, W * SS, y1 * SS], fill=col)
    if line: p.line([(0, y0), (W, y0)], 6)
def label(p, txt, y=110, col=INK, sz=86, stroke=0): p.text(W / 2, y, txt, sz, col, stroke)
def tag(p, txt, col=(255, 255, 255), sz=86): label(p, txt, 110, col, sz, 8)
def flash(p, a):
    if a > 0: rgba(p).rectangle([0, 0, W * SS, H * SS], fill=(255, 255, 240, int(255 * min(1, a))))
def dark(p, a):
    if a > 0: rgba(p).rectangle([0, 0, W * SS, H * SS], fill=(8, 10, 30, int(255 * min(1, a))))
def you(p, x, fy, s, t, face="calm", pose="stand", **k): person(p, x, fy, s, t, face, pose, **{"hair": "curly", "shirt": HOOD, **k})
def astro(p, x, fy, s, t, face="smile", pose="stand", **k): person(p, x, fy, s, t, face, pose, **{"hair": "short", "shirt": SUIT, **k})
def stars(p, n=120, seed=1, tw=0.0, ymax=None):
    rr = random.Random(seed)
    for k in range(n):
        x, y = rr.uniform(0, W), rr.uniform(0, ymax or H); r = rr.uniform(1.5, 4); a = 0.6 + 0.4 * math.sin(tw * 3 + k)
        c = int(255 * a); p.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=(c, c, min(255, c + 10)))
def buildings(p, base, lights=1.0, overgrow=0.0, night=False, drift=0.0, seed=3, ivy=0.0):
    rr = random.Random(seed); x = -40 - int(drift % 400)
    while x < W + 40:
        bw = rr.randint(170, 260); bh = rr.randint(380, 700); col = rr.choice([(170, 160, 175), (190, 150, 130), (150, 160, 180), (200, 190, 170)])
        if night: col = tuple(int(c * 0.42) for c in col)
        rect(p, x, base - bh, x + bw, base, col)
        for wy in range(base - bh + 45, base - 60, 85):
            for wx in range(x + 25, x + bw - 40, 58):
                on = rr.random() < lights
                rect(p, wx, wy, wx + 32, wy + 46, (255, 225, 120) if on else ((55, 65, 95) if night else (150, 200, 230)), 4)
        if overgrow > 0:
            for k in range(3):
                vx = x + 20 + k * bw / 3; top = base - bh * overgrow * rr.uniform(0.5, 1)
                pts = [(vx + 16 * math.sin(yy / 40 + k), yy) for yy in range(int(base), int(top), -30)]
                if len(pts) > 1: p.line(pts, 7, (70, 140, 60))
                for (lx, ly) in pts[::2]: p.circle(lx + 12, ly, 12, fill=(100, 170, 80), w=3)
        x += bw + rr.randint(10, 40)
def street(p, t, base=720, night=False, lights=0.0, drift=0.0, overgrow=0.0, sky=None, cracks=False):
    bg(p, sky or (NIGHT if night else SKY))
    if night: stars(p, 90, 2, t, ymax=base)
    buildings(p, base, lights, overgrow, night, drift)
    band(p, base, H, (60, 60, 66) if night else ROAD)
    for k in range(9): xx = (k * 240 - drift * 1.6) % (W + 300) - 150; rect(p, xx, base + 190, xx + 110, base + 205, (230, 230, 230) if not night else (120, 120, 120), 0)
    if cracks:
        for cx in (300, 900, 1500):
            p.line([(cx, base + 60), (cx + 40, base + 120), (cx + 10, base + 200), (cx + 60, base + 300)], 6)
            for b in range(5): p.line([(cx + 30 + b * 10, base + 120 + b * 30), (cx + 20 + b * 10 + 8 * math.sin(t * 2 + b), base + 70 + b * 30)], 6, (80, 160, 60))
def car(p, x, y, s, col=(220, 40, 40), t=0, door=False, spin=0.0):   # faces RIGHT
    p.poly([(x - 230 * s, y - 40 * s), (x - 170 * s, y - 120 * s), (x + 40 * s, y - 120 * s), (x + 150 * s, y - 55 * s), (x + 235 * s, y - 45 * s), (x + 235 * s, y + 20 * s), (x - 230 * s, y + 20 * s)], col, 7)
    p.poly([(x - 150 * s, y - 108 * s), (x + 30 * s, y - 108 * s), (x + 120 * s, y - 55 * s), (x - 170 * s, y - 55 * s)], (170, 220, 245), 5)
    p.circle(x + 222 * s, y - 20 * s, 12 * s, fill=(255, 240, 150), w=3)
    if door: p.poly([(x - 60 * s, y - 55 * s), (x - 60 * s, y + 10 * s), (x - 150 * s, y + 40 * s), (x - 150 * s, y - 20 * s)], col, 6)
    for wx in (-140, 140):
        p.circle(x + wx * s, y + 25 * s, 48 * s, fill=(50, 50, 55), w=6); a = spin
        p.line([(x + wx * s - math.cos(a) * 28 * s, y + 25 * s - math.sin(a) * 28 * s), (x + wx * s + math.cos(a) * 28 * s, y + 25 * s + math.sin(a) * 28 * s)], 5, (180, 180, 185))
def phone(p, x, y, s, lines, buzz=0.0, t=0, screen=(250, 250, 250)):
    x += math.sin(t * 60) * 6 * buzz
    p.poly([(x - 150 * s, y - 280 * s), (x + 150 * s, y - 280 * s), (x + 150 * s, y + 280 * s), (x - 150 * s, y + 280 * s)], (40, 40, 45), 8)
    p.poly([(x - 128 * s, y - 250 * s), (x + 128 * s, y - 250 * s), (x + 128 * s, y + 250 * s), (x - 128 * s, y + 250 * s)], screen, 5)
    for k, (txt, sz, col) in enumerate(lines): p.text(x, y - 150 * s + k * 95 * s, txt, sz * s, col)
    if buzz:
        for sg in (-1, 1):
            for k in range(2): p.line([(x + sg * (175 + k * 30) * s, y - 80 * s), (x + sg * (190 + k * 30) * s, y - 20 * s)], 6)
def bubble(p, x, y, w, h, txt, sz=70, col=INK, tail=-1):
    p.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x + 40 * tail * -1 + 20, y + h / 2), (x + 70 * tail, y + h / 2 + 60), (x + 20, y + h / 2), (x - w / 2, y + h / 2)], (255, 255, 255), 6)
    p.text(x, y, txt, sz, col)
def iss(p, x, y, s, t, glowa=0):
    if glowa: glow(p, x, y, 300 * s, (255, 250, 220), glowa)
    p.line([(x - 420 * s, y), (x + 420 * s, y)], 16 * s ** 0.5, (200, 200, 205))
    for sx in (-380, -250, 250, 380):
        for sg in (-1, 1):
            rect(p, x + (sx - 50) * s, y + sg * 30 * s, x + (sx + 50) * s, y + sg * 230 * s, (200, 150, 60), 5)
            for k in range(1, 4): p.line([(x + (sx - 50) * s, y + sg * (30 + k * 50) * s), (x + (sx + 50) * s, y + sg * (30 + k * 50) * s)], 3, (120, 90, 40))
    rect(p, x - 170 * s, y - 40 * s, x + 170 * s, y + 40 * s, (235, 235, 240), 6); rect(p, x - 40 * s, y - 110 * s, x + 40 * s, y + 110 * s, (225, 225, 232), 6)
    for k in range(4): p.circle(x - 120 * s + k * 80 * s, y, 12 * s, fill=(255, 230, 140), w=3)
def capsule(p, x, y, s, t, fire=0.0, hatch=0.0):
    if fire > 0:
        for k in range(6): a = math.pi * (0.15 + k * 0.14); L = 260 * s * fire * (1 + 0.2 * math.sin(t * 20 + k))
        p.poly([(x - 170 * s, y + 120 * s), (x - 60 * s - 80 * s * math.sin(t * 9), y + 120 * s + 0), (x - 260 * s, y - 220 * s * fire - 40)], (255, 140, 40), 5)
        p.poly([(x - 150 * s, y + 100 * s), (x - 330 * s, y - 120 * s * fire), (x - 210 * s, y + 140 * s)], (255, 210, 80), 0)
    p.poly([(x - 170 * s, y + 120 * s), (x - 90 * s, y - 130 * s), (x + 90 * s, y - 130 * s), (x + 170 * s, y + 120 * s)], (240, 240, 245), 8)
    p.poly([(x - 90 * s, y - 130 * s), (x - 60 * s, y - 175 * s), (x + 60 * s, y - 175 * s), (x + 90 * s, y - 130 * s)], (220, 220, 228), 7)
    rect(p, x - 175 * s, y + 110 * s, x + 175 * s, y + 140 * s, (60, 55, 55), 6)
    for wx in (-80, 80): p.circle(x + wx * s, y - 20 * s, 22 * s, fill=(60, 80, 110), w=5)
    if hatch > 0:
        hw = 70 * s; p.poly([(x - hw, y - 60 * s), (x + hw, y - 60 * s), (x + hw, y + 80 * s), (x - hw, y + 80 * s)], (30, 30, 40), 6)
        p.poly([(x + hw, y - 60 * s), (x + hw + 120 * s * hatch, y - 80 * s), (x + hw + 120 * s * hatch, y + 100 * s), (x + hw, y + 80 * s)], (235, 235, 240), 6)
def parachutes(p, x, y, s, n=4, open_=1.0, t=0):
    for k in range(n):
        ox = (k - (n - 1) / 2) * 170 * s; oy = -abs(k - (n - 1) / 2) * 30 * s; r = 110 * s * open_
        cx, cy = x + ox + 10 * math.sin(t * 2 + k), y - 420 * s + oy
        p.line([(x, y - 60 * s), (cx - r, cy)], 3); p.line([(x, y - 60 * s), (cx + r, cy)], 3)
        pts = [(cx + math.cos(math.radians(a)) * r, cy + math.sin(math.radians(a)) * r * 0.7) for a in range(180, 361, 15)]
        p.poly(pts, (240, 240, 240) if k % 2 else (220, 70, 60), 5)
def ocean(p, y0, t, col=(60, 120, 180), night=False):
    c = col if not night else (25, 45, 80); band(p, y0, H, c)
    for k in range(16): xx = (k * 157 + t * 40) % (W + 200) - 100; yy = y0 + 30 + (k * 53) % (H - y0 - 40); p.line([(xx, yy), (xx + 30, yy - 10), (xx + 60, yy)], 5, (200, 225, 245) if not night else (90, 120, 170))
def boat(p, x, y, s, t, col=(240, 240, 245)):   # faces RIGHT
    b = 8 * math.sin(t * 2.5)
    p.poly([(x - 230 * s, y - 50 * s + b), (x + 260 * s, y - 50 * s + b), (x + 190 * s, y + 40 * s + b), (x - 210 * s, y + 40 * s + b)], col, 7)
    rect(p, x - 60 * s, y - 150 * s + b, x + 80 * s, y - 50 * s + b, (200, 205, 215), 6); rect(p, x - 40 * s, y - 135 * s + b, x + 60 * s, y - 90 * s + b, (150, 200, 235), 4)
    rect(p, x - 260 * s, y - 70 * s + b, x - 220 * s, y + 10 * s + b, (50, 50, 55), 5)
def house(p, x, base, s, col=(230, 220, 190), lit=False, chimney=False):
    rect(p, x - 160 * s, base - 240 * s, x + 160 * s, base, col, 7)
    p.poly([(x - 200 * s, base - 230 * s), (x, base - 400 * s), (x + 200 * s, base - 230 * s)], (170, 80, 60), 7)
    if chimney: rect(p, x + 80 * s, base - 380 * s, x + 130 * s, base - 290 * s, (150, 70, 50), 6)
    for wx in (-90, 90): rect(p, x + (wx - 40) * s, base - 190 * s, x + (wx + 40) * s, base - 110 * s, (255, 225, 120) if lit else (150, 200, 230), 5)
    rect(p, x - 35 * s, base - 110 * s, x + 35 * s, base, BROWN, 5)
def dog(p, x, y, s, t, col=(150, 110, 70), walk=True):   # faces RIGHT
    ph = t * 9 if walk else 0
    for lx, o in ((-60, 0), (-35, math.pi), (40, 0.5), (65, math.pi + 0.5)): fx = x + (lx + 18 * math.sin(ph + o)) * s; p.line([(x + lx * s, y - 60 * s), (fx, y)], 9 * s ** 0.5)
    p.d.ellipse([(x - 90 * s) * SS, (y - 120 * s) * SS, (x + 80 * s) * SS, (y - 50 * s) * SS], fill=col, outline=INK, width=int(6 * SS))
    p.line([(x - 85 * s, y - 100 * s), (x - 130 * s, y - 140 * s + 10 * math.sin(t * 12))], 8 * s ** 0.5)
    p.circle(x + 95 * s, y - 130 * s, 42 * s, fill=col, w=6); p.poly([(x + 80 * s, y - 165 * s), (x + 70 * s, y - 210 * s), (x + 105 * s, y - 170 * s)], col, 5)
    p.d.ellipse([(x + 105 * s) * SS, (y - 145 * s) * SS, (x + 117 * s) * SS, (y - 133 * s) * SS], fill=(255, 220, 90))
def deer(p, x, y, s, t, walk=True):   # faces RIGHT
    BR = (175, 112, 60); ph = t * 6 if walk else 0
    for lx, o in ((-95, 0), (-55, math.pi), (60, 0.5), (100, math.pi + 0.5)): fx = x + (lx + 22 * math.sin(ph + o)) * s; p.line([(x + lx * s, y - 170 * s), (fx, y)], 12 * s ** 0.5)
    p.d.ellipse([(x - 140 * s) * SS, (y - 290 * s) * SS, (x + 140 * s) * SS, (y - 150 * s) * SS], fill=BR, outline=INK, width=int(7 * SS))
    p.poly([(x + 90 * s, y - 270 * s), (x + 135 * s, y - 400 * s), (x + 185 * s, y - 390 * s), (x + 140 * s, y - 230 * s)], BR, 6)
    p.d.ellipse([(x + 120 * s) * SS, (y - 450 * s) * SS, (x + 250 * s) * SS, (y - 370 * s) * SS], fill=BR, outline=INK, width=int(6 * SS))
    for ex in (175, 205): p.d.ellipse([(x + ex * s - 9) * SS, (y - 420 * s - 9) * SS, (x + ex * s + 9) * SS, (y - 420 * s + 9) * SS], fill=INK)
    for sg in (-1, 1): p.line([(x + 165 * s, y - 448 * s), (x + (165 + sg * 35) * s, y - 540 * s), (x + (165 + sg * 75) * s, y - 575 * s)], 7, (110, 70, 40))
def fire(p, x, y, t, s=1.0):
    for k in range(3): p.line([(x - 80 * s + k * 20 * s, y + 10), (x + 80 * s - k * 20 * s, y - 20 + k * 15)], 12, (110, 70, 40))
    h = 150 + 25 * math.sin(t * 9); p.poly([(x - 70 * s, y), (x - 30 * s, y - h * 0.6 * s), (x, y - h * s), (x + 35 * s, y - h * 0.65 * s), (x + 70 * s, y)], (250, 140, 40), 6)
    p.poly([(x - 30 * s, y), (x, y - h * 0.55 * s), (x + 30 * s, y)], (255, 220, 90), 4)
def room(p, wall=(238, 222, 192), floor=(170, 120, 80), fy=860, night=False):
    w_ = tuple(int(c * 0.45) for c in wall) if night else wall; bg(p, w_); band(p, fy, H, tuple(int(c * (0.5 if night else 1)) for c in floor))
def window(p, x0, y0, x1, y1, inside):
    lay = Image.new("RGB", p.im.size, (150, 210, 245)); q = Pen(lay, 5); inside(q)
    m = Image.new("L", p.im.size, 0); ImageDraw.Draw(m).rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=255); p.im.paste(lay, (0, 0), m); p.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], 7); p.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], 7); p.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 9)
def bulb(p, x, y, on=True, t=0):
    p.line([(x, 0), (x, y - 40)], 5)
    if on: glow(p, x, y, 300, (255, 220, 140), 120)
    p.circle(x, y, 40, fill=(255, 235, 140) if on else (200, 200, 200), w=6); rect(p, x - 18, y - 60, x + 18, y - 35, (120, 120, 120), 4)
def can(p, x, y, s, col, txt):
    rect(p, x - 55 * s, y - 140 * s, x + 55 * s, y, col, 6); rect(p, x - 55 * s, y - 100 * s, x + 55 * s, y - 40 * s, (250, 245, 230), 4); p.text(x, y - 70 * s, txt, 30 * s, INK)
# ================================================================= SHOTS
def s_hook(p, t):   # alone in the middle of the busiest street on Earth (billboards, blank)
    street(p, t, 700, drift=0)
    for k, (bx, c) in enumerate(((120, (230, 80, 70)), (1440, (250, 200, 70)))): rect(p, bx, 190, bx + 360, 420, c, 8); p.text(bx + 180, 305, "...", 80, (255, 255, 255))
    for k, (cx, col) in enumerate(((330, (220, 40, 40)), (1560, (240, 200, 60)))): car(p, cx, 900, 0.9, col, door=True)
    you(p, 960, 1000, 0.95, t, "shock", "stand", look=(math.sin(t * 1.5), 0))
    for k in range(6): xx = (k * 330 + t * 120) % (W + 200) - 100; p.line([(xx, 640 + k * 9), (xx + 90, 640 + k * 9)], 4, (255, 255, 255))
    tag(p, "THE LAST PERSON ON EARTH", (255, 255, 255), 92)
def s_nocars(p, t):
    street(p, t, 700, drift=t * 40); p.text(W / 2, 880, "NO CARS.", 150, RED, 9)
def s_novoices(p, t):
    street(p, t, 700); you(p, 960, 1000, 0.95, t, "sad", "call", look=(1, -0.3))
    for k in range(3): u = (t * 0.9 + k / 3) % 1; p.d.arc([(1060 + 260 * u - 60) * SS, (420 - 80 - 60 * u) * SS, (1060 + 260 * u + 60) * SS, (420 + 80 + 60 * u) * SS], -50, 50, fill=(255, 255, 255), width=7 * SS)
    tag(p, "NO VOICES.")
def s_noone(p, t):
    street(p, t, 700, sky=(160, 190, 215)); p.text(W / 2, 880, "NO ONE.", 160, (255, 255, 255), 9)
def s_globe(p, t):   # every person on the planet is gone
    bg(p, NIGHT); stars(p, 150, 4, t)
    p.circle(960, 620, 380, fill=(70, 140, 220), w=9)
    for bx, by, r in ((830, 470, 120), (1080, 640, 160), (900, 800, 90), (1200, 450, 70)): p.circle(bx, by, r, fill=(110, 180, 90), w=6)
    rr = random.Random(5)
    for k in range(40):
        a = rr.uniform(0, 6.28); d_ = rr.uniform(0, 330); x, y = 960 + math.cos(a) * d_, 620 + math.sin(a) * d_; f = max(0, 1 - t * 1.2 + rr.uniform(0, 0.6))
        if f > 0: p.circle(x, y - (1 - f) * 40, 10 * f + 1, fill=(255, 255, 255), w=3)
    tag(p, "EVERYONE IS GONE")
def s_except(p, t):   # except you: a single glowing dot, zoom
    bg(p, NIGHT); stars(p, 150, 4, t); p.circle(960, 620, 380, fill=(70, 140, 220), w=9)
    for bx, by, r in ((830, 470, 120), (1080, 640, 160), (900, 800, 90), (1200, 450, 70)): p.circle(bx, by, r, fill=(110, 180, 90), w=6)
    glow(p, 1040, 600, 120 + 20 * math.sin(t * 6), (255, 230, 120), 220); p.circle(1040, 600, 16, fill=(255, 240, 150), w=4)
    p.line([(1060, 580), (1300, 330)], 7, RED); p.text(1380, 290, "YOU", 110, RED, 6)
def s_boatflash(p, t):   # flash-forward: tiny boat at night, staring up
    bg(p, (20, 26, 60)); stars(p, 200, 7, t); ocean(p, 760, t, night=True)
    boat(p, 900, 820, 0.7, t, (210, 210, 220)); you(p, 900, 760, 0.42, t, "shock", "point", look=(0.5, -1))
    p.text(W / 2, 110, "IN ABOUT A YEAR...", 80, (255, 255, 255), 8)
def s_someone(p, t):   # somebody up there is still alive
    bg(p, (20, 26, 60)); stars(p, 200, 7, t)
    x = lerp(300, 1500, t / 4.0); glow(p, x, 300, 90, (255, 255, 230), 200); p.circle(x, 300, 10, fill=(255, 255, 240), w=0)
    ocean(p, 860, t, night=True); boat(p, 960, 900, 0.35, t, (210, 210, 220))
    p.text(W / 2, 600, "SOMEONE UP THERE...", 92, (255, 230, 120), 8)
def s_beginning(p, t):   # let's start at the beginning: rewind
    bg(p, (240, 225, 190)); a = -t * 6
    p.circle(960, 560, 280, w=10)
    for k in range(12): an = k / 12 * 6.28; p.line([(960 + math.sin(an) * 230, 560 - math.cos(an) * 230), (960 + math.sin(an) * 260, 560 - math.cos(an) * 260)], 7)
    p.line([(960, 560), (960 + math.sin(a) * 200, 560 - math.cos(a) * 200)], 10); p.line([(960, 560), (960 + math.sin(a / 12) * 140, 560 - math.cos(a / 12) * 140)], 12)
    p.text(W / 2, 110, "DAY ONE", 110, RED, 0)
def bedroom(p, t, night=False):
    room(p, night=night); window(p, 1180, 170, 1620, 620, lambda q: (buildings(q, 620, 0, 0, night, seed=8) if True else None))
    rect(p, 1100, -10, 1180, 700, (200, 90, 80), 6); rect(p, 1620, -10, 1700, 700, (200, 90, 80), 6)
def s_wake(p, t):   # you wake up, something feels wrong
    bedroom(p, t); up = ease((t - 0.6) / 0.4)
    rect(p, 120, 760, 1000, 900, BROWN, 7)
    if up < 1: head(p, 330, 720 - 80 * up, 95, "calm", blink=True)
    else: you(p, 360, 900, 0.7, t, "shock", "stand", look=(1, 0))
    rect(p, 160, 740, 980, 880, (90, 140, 200), 7)
    if up >= 1: p.text(600, 380, "?!", 140, RED)
def s_alarm(p, t):   # alarm didn't go off
    room(p); rect(p, 500, 760, 1420, 900, BROWN, 7)
    rect(p, 760, 450, 1160, 760, (60, 55, 60), 8); p.text(960, 605, "7:00", 150, (255, 70, 50))
    for sg in (-1, 1): p.circle(960 + sg * 150, 430, 55, fill=(230, 60, 50), w=7)
    p.text(W / 2, 200, "SILENT", 120, INK)
def s_window(p, t):   # no traffic outside
    room(p)
    def ins(q):
        band(q, 560, 900, ROAD, False); buildings(q, 560, 0, 0, False, seed=9)
        for k in range(5): rect(q, 380 + k * 260, 720, 470 + k * 260, 735, (255, 255, 255), 0)
    window(p, 300, 120, 1620, 860, ins)
    you(p, 960, 1500, 1.0, t, "calm", "stand", look=(0, -0.6))
    tag(p, "NO TRAFFIC", RED)
def s_callmom(p, t):   # call your mom: ringing, no answer
    room(p, (225, 220, 235)); phone(p, 960, 560, 1.4, [("CALLING", 46, (120, 120, 120)), ("MOM", 110, INK), ("", 40, INK), ("ringing...", 52, (120, 120, 120))], t=t)
    for k in range(3): u = (t * 1.2 + k / 3) % 1; p.d.arc([(1180 + 160 * u - 50) * SS, (440 - 60 - 60 * u) * SS, (1180 + 160 * u + 50) * SS, (440 + 60 + 60 * u) * SS], -50, 50, fill=INK, width=6 * SS)
def s_rings(p, t):   # rings... and rings: you waiting, worried
    room(p, (225, 220, 235)); you(p, 760, 1000, 0.95, t, "sad", "point", look=(1, 0))
    phone(p, 1260, 520, 0.75, [("MOM", 90, INK)], buzz=1, t=t)
    p.text(1500, 250, "RING...", 70, RED)
def s_outside(p, t):   # cars stopped, doors open (camera pans right)
    street(p, t, 680, drift=t * 80)
    for k, (cx, col) in enumerate(((300, (220, 40, 40)), (900, (90, 120, 200)), (1500, (240, 200, 60)))): car(p, cx - t * 80, 900 + (k % 2) * 40, 0.95, col, door=True)
    you(p, lerp(700, 980, ease(t / 2.5)), 1010, 0.85, t, "shock", "walk", look=(1, 0))
def s_coffee(p, t):   # coffee still warm on a café table
    bg(p, (240, 225, 200)); rect(p, 300, 640, 1620, 700, BROWN, 8); rect(p, 900, 700, 1020, 1100, BROWN, 7)
    rect(p, 820, 470, 1020, 640, (255, 255, 255), 8); p.d.arc([(990) * SS, 500 * SS, 1080 * SS, 600 * SS], 270, 90, fill=INK, width=9 * SS)
    for k in range(3):
        u = (t * 0.7 + k / 3) % 1; xx = 880 + k * 50; p.line([(xx + 15 * math.sin(u * 8 + k), 450 - u * 200), (xx + 15 * math.sin(u * 8 + k + 1), 400 - u * 200)], 7, (150, 150, 150))
    tag(p, "STILL WARM", INK)
def s_phones(p, t):   # phones buzzing on the sidewalk
    bg(p, (190, 190, 195))
    for k in range(10): p.line([(k * 200, 0), (k * 200 - 100, H)], 4, (170, 170, 175))
    for k, (x, y, a) in enumerate(((480, 600, 1), (1000, 430, 0), (1460, 680, 1))): phone(p, x, y, 0.7, [("MISSED", 34, RED), ("CALL", 34, RED)], buzz=1 if (int(t * 4) + k) % 2 else 0, t=t)
def s_shout(p, t):   # you shout, the echo bounces back
    street(p, t, 700); you(p, 700, 1000, 0.95, t, "shock", "call", look=(1, -0.3))
    for k in range(4):
        u = (t * 0.8 + k / 4) % 1; x = 1050 + u * 1400 if u < 0.5 else 1050 + (1 - u) * 1400; p.text(x, 300 + k * 90, "HELLO?", 60 + 30 * (1 - u), (255, 255, 255), 5)
def s_terrify(p, t):   # terrifying: big face close-up
    bg(p, (160, 190, 215)); head(p, 960, 580, 360, "shock", (math.sin(t * 4) * 0.8, 0), False, "curly")
    for sg in (-1, 1): p.line([(960 + sg * 110 + 43 - 60, 440 - 30), (960 + sg * 110 + 43 + 60, 440 - 30 - sg * 20)], 9)
def s_amazing(p, t):   # then it gets kind of amazing: jump
    street(p, t, 700); you(p, 960, 1000, 0.95, t, "smile", "jump"); tag(p, "AMAZING", (255, 200, 60), 120)
def s_shop(p, t):   # take whatever you want
    bg(p, (235, 235, 240)); band(p, 880, H, (200, 200, 205)); rr = random.Random(5)
    for sy in (300, 560, 820):
        rect(p, 40, sy, 1880, sy + 22, (150, 150, 160), 5)
        for k in range(22): bx = 60 + k * 84; rect(p, bx, sy - rr.randint(90, 150), bx + 62, sy, rr.choice([(230, 80, 60), (60, 140, 220), (250, 200, 60), (90, 180, 90)]), 4)
    you(p, lerp(500, 900, ease(t / 2)), 1050, 0.9, t, "smile", "hold", look=(1, 0))
    for k in range(min(5, int(t * 3) + 1)): x0 = lerp(500, 900, ease(t / 2)); rect(p, x0 + 20 + (k % 2) * 30, 640 - k * 45, x0 + 120 + (k % 2) * 30, 685 - k * 45, [(230, 80, 60), (60, 140, 220), (250, 200, 60), (90, 180, 90), (200, 90, 200)][k], 5)
    tag(p, "FREE STUFF", RED)
def s_nostop(p, t):   # nobody stops you: empty checkout
    bg(p, (235, 235, 240)); band(p, 860, H, (200, 200, 205)); rect(p, 500, 560, 1100, 860, (120, 120, 130), 8); rect(p, 820, 420, 1000, 560, (40, 40, 45), 6); p.text(910, 490, "0.00", 50, (90, 220, 90))
    you(p, lerp(300, 1500, t / 2.5), 1040, 0.85, t, "smile", "walk", look=(1, 0))
    tag(p, "NOBODY STOPS YOU", INK)
def s_keys(p, t):   # grab the keys to the nicest car
    bg(p, (240, 225, 190)); band(p, 900, H, (200, 190, 170)); car(p, 1450, 860, 1.3, (220, 40, 40)); g = 1 + 0.1 * math.sin(t * 8)
    p.circle(900, 520, 110 * g, fill=(40, 40, 45), w=8); p.line([(990, 520), (1300, 520)], 22, (200, 200, 205)); p.line([(990, 520), (1300, 520)], 8)
    for k in range(3): rect(p, 1150 + k * 50, 520, 1175 + k * 50, 590, (200, 200, 205), 5)
    p.circle(500, 760, 120, fill=(255, 255, 255), w=8); p.line([(500, 880), (420, 1100)], 9)
def s_drive(p, t):   # drive as fast as it goes down an empty highway (RIGHT)
    bg(p, SKY); band(p, 620, 700, (100, 150, 90)); band(p, 700, H, ROAD)
    for k in range(5): xx = (k * 520 - t * 1800) % (W + 600) - 300; tree(p, xx, 640, 200, 0.6, (90, 150, 80))
    for k in range(10): xx = (k * 260 - t * 2600) % (W + 400) - 200; rect(p, xx, 880, xx + 140, 900, (255, 255, 255), 0)
    car(p, 900, 900, 1.25, (220, 40, 40), spin=t * 30); head(p, 880, 790, 55, "smile", (1, 0), False, "curly")
    for k in range(4): p.line([(560 - k * 60, 820 + k * 30), (300 - k * 60, 820 + k * 30)], 7)
    rect(p, 1450, 170, 1800, 330, (40, 40, 45), 8); p.text(1625, 250, f"{min(155, int(60 + t * 60))} MPH", 70, (255, 80, 60))
def s_icecream(p, t):   # ice cream for dinner from the supermarket freezer
    bg(p, (220, 235, 245)); rect(p, 200, 380, 1720, 900, (240, 248, 255), 9)
    for k in range(5): rect(p, 260 + k * 290, 440, 500 + k * 290, 860, (190, 225, 245), 6)
    you(p, 960, 1060, 0.95, t, "smile", "hold", look=(0.6, 0.2))
    cx, cy = 1010, 480; p.poly([(cx - 45, cy), (cx + 45, cy), (cx, cy + 130)], (220, 170, 100), 6)
    for k, c in enumerate(((250, 200, 210), (255, 245, 220), (150, 100, 70))): p.circle(cx - 10 + k * 10, cy - 30 - k * 50, 55, fill=c, w=6)
    tag(p, "DINNER", RED)
def s_mansion(p, t):   # sleep in the biggest mansion
    bg(p, (40, 50, 100)); stars(p, 80, 3, t, ymax=500); band(p, 860, H, (80, 120, 70))
    rect(p, 360, 320, 1560, 860, (240, 235, 220), 9)
    for k in range(6): rect(p, 420 + k * 190, 330, 450 + k * 190, 860, (225, 220, 205), 4)
    p.poly([(320, 330), (960, 120), (1600, 330)], (190, 120, 90), 9)
    for r_ in range(2):
        for k in range(5): rect(p, 470 + k * 210, 400 + r_ * 220, 560 + k * 210, 520 + r_ * 220, (255, 225, 120) if (r_ == 1 and k == 2) else (90, 100, 140), 5)
    p.text(1640, 250, "z", 90, (255, 255, 255)); p.text(1700, 180 - 20 * math.sin(t * 2), "z", 70, (255, 255, 255))
    tag(p, "WHY NOT?")
def s_runworld(p, t):   # the world was never running by itself (workers vanish from a control room)
    bg(p, (210, 215, 225)); band(p, 860, H, (150, 150, 160))
    rect(p, 200, 200, 1720, 600, (40, 50, 70), 9)
    for k in range(8): rect(p, 240 + k * 185, 240, 400 + k * 185, 360, (60, 200, 120) if (k + int(t * 3)) % 3 else (230, 80, 60), 5)
    for k, x in enumerate((500, 960, 1420)):
        a = max(0.0, 1 - max(0, t - 1.0 - k * 0.3) * 2)
        if a > 0.05: person(p, x, 1000, 0.75, t + k, "calm", "point", hair="short", shirt=(150, 160, 180))
        else: p.text(x, 760, "?", 90, (150, 150, 160))
    tag(p, "PEOPLE RAN IT", INK)
def plant(p, x, base, s, smoke=1.0, t=0):
    for cx in (-170, 170): p.poly([(x + cx * s - 120 * s, base), (x + cx * s - 80 * s, base - 500 * s), (x + cx * s + 80 * s, base - 500 * s), (x + cx * s + 120 * s, base)], (190, 190, 195), 8)
    rect(p, x + 330 * s, base - 300 * s, x + 600 * s, base, (160, 160, 170), 7); rect(p, x + 500 * s, base - 520 * s, x + 560 * s, base - 300 * s, (150, 150, 155), 6)
    for cx in (-170, 170):
        for k in range(4):
            if smoke > 0: yy = base - 520 * s - ((t * 80 + k * 70) % 280) * s; p.circle(x + cx * s + 20 * math.sin(t + k), yy, 55 * s * smoke, fill=(235, 235, 240), w=5)
def s_powerdown(p, t):   # power stations shut down: no fuel
    bg(p, (150, 170, 190)); band(p, 900, H, (180, 160, 120)); plant(p, 700, 900, 1.0, max(0, 1 - t / 2.5), t)
    rect(p, 1250, 640, 1500, 900, (40, 40, 45), 0); p.poly([(1250, 640), (1500, 640), (1500, 900), (1250, 900)], None, 7)
    rect(p, 1200, 220, 1760, 380, (40, 40, 45), 8); p.text(1480, 300, "FUEL: 0%", 80, (255, 80, 60))
def pylon(p, x, base, s, on=True, t=0, spark=False):
    for sg in (-1, 1): p.line([(x + sg * 90 * s, base), (x + sg * 20 * s, base - 520 * s)], 8)
    for k in range(4): yy = base - 120 * s - k * 100 * s; w_ = 70 - k * 13; p.line([(x - w_ * s, yy), (x + w_ * s, yy - 90 * s)], 5); p.line([(x + w_ * s, yy), (x - w_ * s, yy - 90 * s)], 5)
    p.line([(x - 150 * s, base - 460 * s), (x + 150 * s, base - 460 * s)], 8)
    if spark:
        for k in range(6): a = k * 1.05 + t * 9; p.line([(x + 150 * s, base - 460 * s), (x + 150 * s + math.cos(a) * 70, base - 460 * s + math.sin(a) * 70)], 6, YEL)
def s_grid(p, t):   # one fails, the next one trips (dominoes of pylons, left to right)
    bg(p, (60, 70, 110)); band(p, 900, H, (70, 90, 70))
    n = int(t * 2.2)
    for k in range(5):
        x = 200 + k * 380; pylon(p, x, 900, 1.0, k >= n, t, spark=(k == n))
        if k < 4: p.line([(x + 150, 440), (x + 230, 470), (x + 380 - 150, 440)], 4, YEL if k >= n else (60, 60, 70))
    tag(p, "THEN THE NEXT...", (255, 255, 255))
def s_blackout(p, t):   # watch from a rooftop as the city goes dark, block by block
    bg(p, NIGHT); stars(p, int(40 + 160 * min(1, t / 3)), 6, t, ymax=520)
    buildings(p, 900, lights=max(0, 1 - t / 3.0), night=True, seed=11)
    band(p, 900, H, (40, 40, 50)); you(p, 1650, 1060, 0.7, t, "sad", "stand", look=(-1, 0))
def s_stars(p, t):   # more stars than you've ever seen
    bg(p, (10, 12, 35)); stars(p, 500, 9, t)
    for k in range(40): x = 200 + k * 40; y = 300 + 160 * math.sin(k / 6); glow(p, x, y, 60, (180, 170, 255), 30)
    buildings(p, 1080, 0, 0, True, seed=12); you(p, 960, 1130, 0.7, t, "shock", "point", look=(0.6, -1))
    tag(p, "STARS", (255, 240, 150), 120)
def s_subway(p, t):   # underground: millions of gallons pumped out every day
    bg(p, (90, 80, 70)); rect(p, 150, 250, 1770, 900, (60, 60, 66), 9)
    for k in range(8): p.line([(150 + k * 230, 830), (220 + k * 230, 900)], 6)
    p.line([(150, 880), (1770, 880)], 10, (150, 150, 150)); rect(p, 300, 560, 1100, 860, (210, 210, 215), 8)
    for k in range(6): rect(p, 340 + k * 125, 620, 430 + k * 125, 720, (150, 200, 230), 5)
    rect(p, 1400, 650, 1600, 880, (200, 80, 60), 7); p.text(1500, 610, "PUMP", 50, (255, 255, 255), 5)
    for k in range(4): xx = (1600 + (t * 200 + k * 60) % 300); p.line([(xx, 700 + k * 10), (xx + 30, 720 + k * 10)], 7, (100, 160, 220))
    tag(p, "MILLIONS OF GALLONS A DAY", (255, 255, 255), 76)
def s_flood(p, t):   # pumps stop, tunnels flood
    bg(p, (90, 80, 70)); rect(p, 150, 250, 1770, 900, (60, 60, 66), 9); rect(p, 300, 560, 1100, 860, (210, 210, 215), 8)
    for k in range(6): rect(p, 340 + k * 125, 620, 430 + k * 125, 720, (150, 200, 230), 5)
    rect(p, 1400, 650, 1600, 880, (100, 90, 90), 7); p.text(1500, 610, "OFF", 60, RED, 5)
    lvl = 900 - 520 * ease(t / 3.0); rgba(p).rectangle([150 * SS, lvl * SS, 1770 * SS, 900 * SS], fill=(70, 130, 200, 190))
    for k in range(10): xx = (k * 170 + t * 120) % 1600 + 150; p.line([(xx, lvl + 10), (xx + 40, lvl + 2), (xx + 80, lvl + 10)], 5, (200, 230, 250))
    tag(p, "FLOODED IN ~36 HOURS", (150, 210, 255), 86)
def s_deadphone(p, t):
    bg(p, (40, 40, 60)); phone(p, 960, 560, 1.4, [], screen=(20, 20, 25))
    b = max(0, 1 - t / 1.2); rect(p, 830, 480, 1070, 600, (240, 240, 240), 8); rect(p, 1070, 515, 1095, 565, (240, 240, 240), 6)
    if b > 0: rect(p, 840, 490, 840 + 220 * b, 590, (230, 60, 50), 0)
    tag(p, "DEAD", RED, 120)
def s_internet(p, t):
    bg(p, (230, 230, 235))
    for k in range(3): p.d.arc([(960 - 100 - k * 110) * SS, (640 - 100 - k * 110) * SS, (960 + 100 + k * 110) * SS, (640 + 100 + k * 110) * SS], 225, 315, fill=(200, 200, 205) if k >= 0 else INK, width=26 * SS)
    p.circle(960, 640, 30, fill=(200, 200, 205), w=6); p.line([(700, 300), (1220, 820)], 16, RED)
    tag(p, "NO INTERNET", INK)
def s_fridge(p, t):   # fridges stop, food rots
    bg(p, (230, 225, 215)); rect(p, 700, 140, 1220, 980, (240, 245, 248), 9)
    for sy in (400, 640): rect(p, 720, sy, 1200, sy + 14, (200, 205, 210), 4)
    p.circle(860, 340, 45, fill=(120, 150, 80), w=5); p.circle(1050, 590, 40, fill=(130, 160, 70), w=5)
    for k in range(4): fx = 960 + 160 * math.sin(t * 3 + k * 2); fy = 500 + 120 * math.cos(t * 4 + k); p.d.ellipse([(fx - 9) * SS, (fy - 9) * SS, (fx + 9) * SS, (fy + 9) * SS], fill=INK)
    tag(p, "ROTTING", (90, 140, 50))
def s_smell(p, t):   # the whole city starts to smell
    street(p, t, 700, sky=(190, 200, 170)); you(p, 960, 1000, 0.95, t, "sad", "hands_head")
    for k in range(6):
        x0 = 150 + k * 330; ph = t * 2 + k
        p.line([(x0 + 30 * math.sin(ph + yy / 40), yy) for yy in range(780, 380, -40)], 7, (120, 170, 60))
    tag(p, "THE SMELL", (90, 140, 50))
def s_dogs(p, t):   # pet dogs roam in packs at night (they trot RIGHT)
    street(p, t, 700, night=True)
    for k in range(4): dog(p, ((k * 260 + t * 260) % (W + 600)) - 300, 960 + (k % 2) * 40, 1.0 + 0.1 * (k % 2), t + k, [(150, 110, 70), (90, 80, 70), (200, 180, 140), (60, 55, 55)][k])
    tag(p, "PACKS", (255, 255, 255))
def s_hide(p, t):   # you stop going out after dark: peek through curtains
    room(p, night=True); window(p, 560, 140, 1360, 760, lambda q: (band(q, 560, 760, (40, 40, 50), False), [dog(q, 700 + k * 260 + t * 60, 740, 0.6, t + k) for k in range(3)]))
    head(p, 960, 900, 220, "shock", (0, -0.6), False, "curly")
def s_radio(p, t):   # radio on, static on every channel
    room(p, night=True); rect(p, 500, 780, 1420, 880, BROWN, 7)
    rect(p, 620, 470, 1300, 780, (120, 70, 50), 8); p.circle(800, 625, 110, fill=(60, 50, 50), w=6); rect(p, 960, 540, 1240, 640, (230, 220, 170), 5)
    nx = 980 + (t * 300) % 240; p.line([(nx, 540), (nx, 640)], 5, RED)
    rr = random.Random(int(t * 15))
    for k in range(30): x, y = rr.uniform(500, 1420), rr.uniform(150, 440); p.line([(x, y), (x + rr.uniform(-20, 20), y + rr.uniform(-20, 20))], 4, (200, 200, 220))
    tag(p, "STATIC", (255, 255, 255))
def s_survival(p, t):   # not an adventure anymore. survival.
    bg(p, (60, 55, 50)); band(p, 860, H, (90, 75, 60)); you(p, 960, 1000, 0.95, t, "sad", "tired", look=(0, 0.5))
    tag(p, "SURVIVAL", RED, 130)
def s_cans(p, t):   # beans, soup, peaches
    bg(p, (240, 225, 190)); band(p, 820, H, BROWN)
    for k, (col, txt) in enumerate((((200, 80, 50), "BEANS"), ((230, 190, 60), "SOUP"), ((240, 150, 80), "PEACHES"))):
        if t > k * 0.4: g = min(1, (t - k * 0.4) * 4); can(p, 560 + k * 400, 820, 2.8 * g, col, txt)
def s_generator(p, t):   # drag a generator home (RIGHT)
    street(p, t, 700, drift=t * 100, sky=(170, 180, 190))
    x = 900; you(p, x, 1000, 0.9, t, "sad", "walk", look=(1, 0)); p.line([(x + 70, 760), (x - 250, 880)], 6)
    rect(p, x - 470, 790, x - 250, 980, (220, 80, 40), 7); p.circle(x - 420, 990, 30, fill=(50, 50, 55), w=5); p.circle(x - 300, 990, 30, fill=(50, 50, 55), w=5)
def s_siphon(p, t):   # siphon fuel from abandoned cars
    street(p, t, 700, sky=(170, 180, 190)); car(p, 700, 900, 1.2, (90, 120, 200))
    p.line([(820, 860), (980, 950), (1060, 1000)], 10, (140, 200, 120)); rect(p, 1030, 940, 1180, 1060, (200, 60, 50), 7)
    you(p, 1290, 1060, 0.85, t, "calm", "hold", look=(-1, 0.5), flip=-1)
    for k in range(4): u = (t * 1.5 + k / 4) % 1; p.circle(lerp(820, 1060, u), lerp(860, 1000, u), 8, fill=(250, 200, 60), w=0)
def s_onelight(p, t):   # one light on at night
    bg(p, NIGHT); buildings(p, 900, 0, 0, True, seed=13); band(p, 900, H, (40, 40, 50))
    glow(p, 1000, 640, 220 + 10 * math.sin(t * 7), (255, 220, 140), 160); rect(p, 970, 610, 1030, 670, (255, 230, 140), 4)
    tag(p, "ONE LIGHT", (255, 230, 140))
def s_seeds(p, t):   # plant vegetables from seed packets
    bg(p, SKY); band(p, 700, H, (140, 100, 70))
    for k in range(5): p.line([(150, 760 + k * 70), (1770, 760 + k * 70)], 5, (110, 80, 55))
    you(p, 760, 980, 0.9, t, "calm", "hold", look=(1, 0.8))
    for k in range(int(t * 4) % 6): p.circle(960 + k * 40, 760 + (t * 200 + k * 30) % 160, 8, fill=(240, 220, 150), w=3)
    rect(p, 880, 520, 980, 640, (240, 230, 180), 5); p.circle(930, 570, 25, fill=(220, 60, 50), w=3)
def s_dying(p, t):   # most die. a few don't.
    bg(p, SKY); band(p, 700, H, (140, 100, 70))
    for k in range(8):
        x = 220 + k * 210; alive = k == 5; h_ = 160 if alive else 120
        if alive:
            g = 1 + 0.15 * math.sin(t * 3); p.line([(x, 840), (x, 840 - h_ * g)], 8, (60, 140, 60)); leaf(p, x, 840 - h_ * 0.6 * g, 70, -0.6, (90, 180, 80), 4); leaf(p, x, 840 - h_ * 0.8 * g, 70, -2.5, (90, 180, 80), 4)
        else:
            p.line([(x, 840), (x + 20, 740), (x + 70, 720)], 7, (150, 120, 70)); leaf(p, x + 70, 720, 50, 1.0, (170, 140, 80), 4)
    glow(p, 1270, 720, 140, (255, 240, 150), 120)
    tag(p, "A FEW DON'T", (60, 140, 60))
def s_winter(p, t):   # winter comes, no heating
    street(p, t, 700, sky=(200, 210, 225)); rgba(p).rectangle([0, 700 * SS, W * SS, H * SS], fill=(250, 250, 255, 200))
    for k in range(80): x = (k * 97 + 20 * math.sin(t + k)) % W; y = (k * 211 + t * 160) % H; p.circle(x, y, 6, fill=(255, 255, 255), w=0)
    you(p, 960, 1000, 0.95, t, "sad", "hands_head", look=(0, 0.3))
    tag(p, "NO HEATING", (60, 110, 180))
def s_fireplace(p, t):   # burn the furniture to stay warm
    room(p, (120, 90, 70), (90, 60, 40), night=False); glow(p, 960, 720, 520, (255, 160, 70), 160)
    rect(p, 640, 420, 1280, 880, (150, 80, 60), 9); rect(p, 740, 560, 1180, 880, (40, 30, 30), 7)
    fire(p, 960, 860, t, 1.4); p.line([(860, 860), (930, 740), (980, 860)], 12, BROWN); p.line([(900, 790), (960, 790)], 10, BROWN)
    you(p, 360, 1000, 0.9, t, "calm", "hold", look=(1, 0))
    tag(p, "BURN THE CHAIRS", (255, 200, 120))
def s_tooth(p, t):   # toothache
    bg(p, (240, 225, 190)); head(p, 960, 560, 340, "sad", (0, 0.4), False, "curly")
    p.circle(1210, 700, 120 + 8 * math.sin(t * 6), fill=(250, 180, 170), w=7)
    for k in range(5): a = k * 1.25 + t; p.line([(1210 + math.cos(a) * 150, 700 + math.sin(a) * 150), (1210 + math.cos(a) * 200, 700 + math.sin(a) * 200)], 8, RED)
    tag(p, "TOOTHACHE", RED)
def s_nodoctors(p, t):   # no dentists, no doctors, no hospitals: empty hospital, closed
    bg(p, (190, 205, 220)); band(p, 860, H, (170, 170, 175)); rect(p, 360, 260, 1560, 860, (240, 240, 245), 9)
    rect(p, 860, 140, 1060, 340, (255, 255, 255), 7); rect(p, 935, 165, 985, 315, RED, 0); rect(p, 885, 215, 1035, 265, RED, 0)
    for r_ in range(3):
        for k in range(6): rect(p, 420 + k * 190, 400 + r_ * 140, 520 + k * 190, 480 + r_ * 140, (60, 70, 90), 5)
    rect(p, 860, 700, 1060, 860, (90, 100, 120), 6); p.text(960, 780, "CLOSED", 40, (255, 255, 255))
    tag(p, "NO DOCTORS", INK)
def s_tiny(p, t):   # something tiny could kill you now
    bg(p, (30, 30, 50)); g = 1 + 0.4 * ease(t / 1.5); head(p, 960, 560, 200 * g, "shock", (0, 0), False, "curly")
    tag(p, "DANGEROUS", RED)
def s_silence(p, t):   # the silence: empty street, tiny you
    street(p, t, 700, sky=(170, 185, 200)); you(p, 960, 960, 0.4, t, "sad", "stand")
    tag(p, "SILENCE", INK, 130)
def s_talk(p, t):   # talking out loud just to hear a voice
    room(p); you(p, 760, 1000, 0.95, t, "smile", "point", look=(1, 0))
    bubble(p, 1320, 360, 600, 200, "HI... ME.", 70, INK, -1)
def s_plates(p, t):   # two plates at the table
    room(p, (230, 215, 190)); rect(p, 300, 640, 1620, 700, BROWN, 8); rect(p, 380, 700, 420, 980, BROWN, 6); rect(p, 1500, 700, 1540, 980, BROWN, 6)
    for x in (700, 1220): p.d.ellipse([(x - 140) * SS, 600 * SS, (x + 140) * SS, 660 * SS], fill=(255, 255, 255), outline=INK, width=6 * SS)
    head(p, 700, 440, 110, "sad", (1, 0.3), False, "curly"); p.poly([(620, 560), (780, 560), (800, 640), (600, 640)], HOOD, 6)
    p.circle(1220, 440, 110, fill=None, w=4); p.text(1220, 440, "?", 100, (170, 170, 170))
def s_goodnight(p, t):   # say goodnight... to nobody
    bedroom(p, t, night=True); rect(p, 300, 760, 1300, 900, BROWN, 7); head(p, 500, 700, 95, "sad", (1, -0.2), (t % 2.5) < 0.15, "curly"); rect(p, 340, 740, 1280, 880, (90, 140, 200), 7)
    bubble(p, 900, 420, 520, 160, "Goodnight.", 70, INK, -1)
def s_stale(p, t):   # fuel gone stale; turn the key... nothing
    bg(p, (240, 225, 190)); rect(p, 600, 440, 1320, 760, (60, 60, 65), 8); p.circle(960, 600, 90, fill=(180, 180, 185), w=7)
    a = -0.6 + min(1, t * 2) * 1.2; p.line([(960, 600), (960 + math.cos(a) * 150, 600 + math.sin(a) * 150)], 20, (200, 200, 205))
    p.circle(500, 820, 110, w=8); p.line([(560, 800), (870, 640)], 10)
    if t > 0.7: p.text(W / 2, 200, "...NOTHING", 120, RED)
def s_bike(p, t):   # so you ride a bike (RIGHT)
    street(p, t, 700, drift=t * 300, cracks=True); x = 960; y = 1000; wr = 80
    for wx in (x - 140, x + 140): p.circle(wx, y - wr, wr, fill=None, w=8); a = t * 10; p.line([(wx - math.cos(a) * wr, y - wr - math.sin(a) * wr), (wx + math.cos(a) * wr, y - wr + math.sin(a) * wr)], 4)
    p.line([(x - 140, y - wr), (x - 20, y - 240), (x + 120, y - 240), (x + 140, y - wr), (x, y - wr), (x - 20, y - 240)], 8, (220, 60, 50))
    you(p, x - 20, y - 60, 0.62, t, "smile", "point", look=(1, 0))
    tag(p, "BIKE", (220, 60, 50))
def s_grass(p, t):   # grass pushing up through the cracks
    bg(p, ROAD); g = ease(t / 2.5)
    p.line([(200, 300), (560, 600), (450, 900), (800, 1100)], 10); p.line([(560, 600), (1100, 500), (1500, 800), (1900, 700)], 9)
    for gx, gy in ((560, 600), (450, 900), (1100, 500), (1500, 800), (300, 400)):
        for b in range(6): p.line([(gx + b * 14 - 40, gy), (gx + b * 14 - 50 + 12 * math.sin(t * 2 + b), gy - (60 + 30 * (b % 3)) * g)], 8, (80, 160, 60))
    tag(p, "NATURE MOVES IN", (80, 160, 60))
def s_ivy(p, t):   # ivy climbing the shop fronts
    street(p, t, 760, overgrow=min(1, 0.2 + t / 2.5), sky=(150, 205, 235))
    tag(p, "IVY", (60, 130, 50), 120)
def s_deer(p, t):   # a deer walks down main street (RIGHT), stops, stares
    street(p, t, 700, overgrow=0.6, cracks=True)
    x = lerp(200, 900, ease(t / 2.0)); deer(p, x, 1000, 1.0, t, walk=t < 2.0)
    you(p, 1600, 1010, 0.85, t, "shock", "stand", look=(-1, 0), flip=-1)
def s_stare(p, t):   # like you're the strange one: deer close-up
    bg(p, (150, 205, 235)); BR = (175, 112, 60)
    p.d.ellipse([(560) * SS, 260 * SS, (1360) * SS, 900 * SS], fill=BR, outline=INK, width=10 * SS)
    for ex in (800, 1120):
        p.circle(ex, 520, 70, fill=(255, 255, 255), w=8); p.d.ellipse([(ex - 30) * SS, (520 - 30) * SS, (ex + 30) * SS, (520 + 30) * SS], fill=INK)
    for sg in (-1, 1): p.poly([(960 + sg * 330, 330), (960 + sg * 520, 240), (960 + sg * 420, 400)], BR, 8)
    p.d.ellipse([890 * SS, 700 * SS, 1030 * SS, 790 * SS], fill=INK)
    for sg in (-1, 1): p.line([(960 + sg * 260, 300), (960 + sg * 360, 120), (960 + sg * 460, 60)], 14, (110, 70, 40))
    if t > 0.6: p.text(1600, 300, "?", 200, RED)
def s_air(p, t):   # air cleaner than in 200 years
    bg(p, (110, 190, 250)); street(p, t, 760, overgrow=0.6, sky=(110, 190, 250))
    for k in range(4): cloud(p, (k * 520 + t * 40) % (W + 400) - 200, 330 + (k % 2) * 80, 0.8)
    tag(p, "CLEANEST AIR IN 200 YEARS", INK, 80)
def s_clearsky(p, t):   # the night sky is so clear it almost hurts
    bg(p, (8, 10, 30)); stars(p, 700, 13, t)
    for k in range(60): x = k * 34; y = 380 + 140 * math.sin(k / 9); glow(p, x, y, 70, (170, 160, 255), 26)
    buildings(p, 1080, 0, 0.6, True, seed=14)
def s_roof(p, t):   # lying on a roof looking up
    bg(p, (8, 10, 30)); stars(p, 300, 15, t); rect(p, -20, 820, W + 20, H + 20, (70, 60, 60), 8)
    x, y = 700, 800; p.line([(x + 100, y), (x + 380, y)], 8); p.line([(x + 380, y), (x + 520, y - 70), (x + 640, y)], 8); p.line([(x + 120, y), (x + 260, y - 60), (x + 360, y)], 8)
    head(p, x, y - 30, 90, "calm", (0.5, -1), False, "curly")
def s_moving(p, t):   # one of the stars is moving
    bg(p, (8, 10, 30)); stars(p, 300, 15, t); x = lerp(300, 1600, t / 3.0)
    glow(p, x, 360, 60, (255, 255, 230), 200); p.circle(x, 360, 9, fill=(255, 255, 240), w=0)
    for k in range(8): p.circle(x - k * 30, 360, 3, fill=(200, 200, 200), w=0)
    p.text(W / 2, 800, "MOVING?", 120, (255, 230, 120), 8)
def s_bright(p, t):   # brighter than any plane, crosses the sky
    bg(p, (8, 10, 30)); stars(p, 300, 15, t); u_ = min(1, t / 3.5); x = lerp(100, 1800, u_); y = 600 - 300 * math.sin(lerp(0, math.pi, u_))
    glow(p, x, y, 120, (255, 255, 230), 240); p.circle(x, y, 14, fill=(255, 255, 240), w=0)
    p.text(450, 900, "BRIGHTER THAN ANY PLANE", 60, (255, 255, 255), 5)
def s_iss(p, t):   # the International Space Station
    bg(p, (6, 8, 25)); stars(p, 200, 16, t)
    p.circle(960, 1700, 900, fill=(60, 130, 210), w=10); p.circle(700, 1000, 160, fill=(110, 180, 90), w=6)
    iss(p, lerp(820, 1100, t / 4.0), 420, 0.9, t, 40)
    tag(p, "THE SPACE STATION", (255, 255, 255))
def s_onearth(p, t):   # whatever happened, happened on Earth
    bg(p, (6, 8, 25)); stars(p, 200, 16, t); p.circle(960, 620, 300, fill=(70, 140, 220), w=9)
    for bx, by, r in ((880, 520, 100), (1040, 680, 120)): p.circle(bx, by, r, fill=(110, 180, 90), w=6)
    p.d.ellipse([(960 - 520) * SS, (620 - 160) * SS, (960 + 520) * SS, (620 + 160) * SS], outline=(200, 200, 220), width=4 * SS)
    a = t * 0.8; ix, iy = 960 + math.cos(a) * 520, 620 + math.sin(a) * 160; iss(p, ix, iy, 0.12, t); glow(p, ix, iy, 60, (255, 240, 180), 120)
    tag(p, "ON EARTH...", INK if False else (255, 255, 255))
def s_astronauts(p, t):   # the astronauts (floating inside the station, waving)
    bg(p, (210, 215, 225)); rect(p, -20, 160, W + 20, 920, (235, 235, 240), 9)
    for k in range(8): rect(p, 60 + k * 240, 200, 200 + k * 240, 300, (200, 200, 210), 5)
    p.circle(1600, 560, 160, fill=(20, 30, 60), w=10); p.circle(1600, 640, 90, fill=(70, 140, 220), w=6)
    for k, x in enumerate((420, 760, 1100)):
        fy = 860 + 30 * math.sin(t * 1.5 + k); astro(p, x, fy, 0.75, t + k, "smile", "wave" if k == 1 else "stand", ph=k)
    tag(p, "THE ASTRONAUTS", INK)
def s_hamradio(p, t):   # astronauts really use amateur radio
    bg(p, (220, 215, 205)); rect(p, 520, 420, 1400, 780, (60, 60, 65), 9); rect(p, 600, 480, 1000, 600, (120, 200, 120), 5); p.text(800, 540, "145.800", 60, INK)
    for k in range(4): p.circle(1100 + k * 70, 540, 26, fill=(200, 200, 205), w=5)
    p.line([(1300, 420), (1350, 250)], 8); p.circle(1350, 240, 14, fill=RED, w=4)
    for k in range(3): u = (t + k / 3) % 1; p.d.arc([(1350 - 60 - 120 * u) * SS, (240 - 60 - 120 * u) * SS, (1350 + 60 + 120 * u) * SS, (240 + 60 + 120 * u) * SS], 200, 340, fill=INK, width=5 * SS)
    tag(p, "AMATEUR RADIO", INK)
def s_battery(p, t):   # hook it up to a car battery
    bg(p, (200, 190, 175)); band(p, 820, H, (150, 120, 90))
    rect(p, 280, 560, 700, 820, (40, 40, 45), 8); rect(p, 330, 520, 400, 560, RED, 5); rect(p, 580, 520, 650, 560, (60, 60, 65), 5); p.text(490, 690, "12V", 70, (255, 255, 255))
    rect(p, 1100, 520, 1640, 820, (60, 60, 65), 8); rect(p, 1150, 570, 1380, 660, (120, 200, 120) if t > 0.6 else (60, 80, 60), 5)
    p.line([(365, 520), (500, 400), (1100, 560)], 7, RED); p.line([(615, 520), (800, 440), (1100, 620)], 7)
    you(p, 900, 1040, 0.75, t, "calm", "hold", look=(-0.5, 0.5))
def s_call(p, t):   # every time the station flies over, you call
    bg(p, (8, 10, 30)); stars(p, 260, 17, t); band(p, 860, H, (50, 50, 60))
    x = lerp(200, 1700, t / 3.0); glow(p, x, 250, 50, (255, 255, 230), 180); p.circle(x, 250, 8, fill=(255, 255, 240), w=0)
    you(p, 760, 1000, 0.9, t, "calm", "hold", look=(1, -1)); rect(p, 860, 600, 1060, 700, (60, 60, 65), 6); p.line([(1000, 600), (1040, 450)], 6)
def s_hello1(p, t):   # "Hello? Is anyone up there?"
    bg(p, (8, 10, 30)); stars(p, 260, 17, t); band(p, 860, H, (50, 50, 60))
    you(p, 560, 1000, 0.9, t, "sad", "hold", look=(1, -0.6)); bubble(p, 1150, 360, 760, 200, "Is anyone up there?", 64, INK, -1)
def s_nothing(p, t):   # nothing, for weeks: calendar pages flying off (to the RIGHT)
    bg(p, (240, 225, 190)); rect(p, 760, 300, 1160, 760, (255, 255, 255), 8); rect(p, 760, 300, 1160, 400, RED, 8)
    n = int(t * 5); p.text(960, 580, str(1 + n * 3), 160, INK)
    for k in range(3): u = (t * 5 + k / 3) % 1; x = 960 + u * 900; y = 560 - u * 300 + 200 * u * u; p.poly([(x - 120, y - 140), (x + 120, y - 160), (x + 130, y + 140), (x - 110, y + 150)], (255, 255, 255), 5)
    tag(p, "NOTHING. FOR WEEKS.", INK)
def s_static(p, t):   # through the static...
    bg(p, (25, 25, 35)); rr = random.Random(int(t * 20))
    for k in range(400): x, y = rr.uniform(0, W), rr.uniform(0, H); c = rr.randint(60, 200); p.d.rectangle([x * SS, y * SS, (x + 8) * SS, (y + 8) * SS], fill=(c, c, c))
    rect(p, 520, 420, 1400, 780, (60, 60, 65), 9); rect(p, 600, 480, 1000, 600, (120, 200, 120), 5)
    for k in range(int(t * 3) % 4): p.circle(1100 + k * 70, 540, 26, fill=(250, 210, 60), w=5)
def s_hello2(p, t):   # "...Hello? Who is this?"
    bg(p, (25, 25, 35)); rect(p, 520, 520, 1400, 880, (60, 60, 65), 9); rect(p, 600, 580, 1000, 700, (120, 200, 120), 5)
    g = ease(t / 0.4); bubble(p, 960, 260, 900 * g + 1, 220 * g + 1, "Hello? Who is this?" if g > 0.9 else "", 76, RED, 1)
    for k in range(3): u = (t * 1.5 + k / 3) % 1; p.d.arc([(1300 - 60 - 160 * u) * SS, (520 - 60 - 160 * u) * SS, (1300 + 60 + 160 * u) * SS, (520 + 60 + 160 * u) * SS], 200, 340, fill=(250, 210, 60), width=7 * SS)
def s_cry(p, t):   # you start crying before you can answer
    bg(p, (160, 190, 215)); head(p, 960, 560, 360, "sad", (0, -0.2), False, "curly")
    for sg in (-1, 1):
        ex = 960 + sg * 108 + 43
        for k in range(2): u = (t * 1.2 + k / 2) % 1; p.circle(ex, 600 + u * 400, 22, fill=(120, 190, 240), w=4)
def s_watching(p, t):   # they watched the lights on Earth go out, city by city
    bg(p, (6, 8, 25)); stars(p, 150, 18, t)
    p.circle(960, 1500, 1000, fill=(25, 40, 80), w=10); rr = random.Random(21)
    for k in range(70):
        x = rr.uniform(200, 1720); y = 640 + rr.uniform(0, 400); on = rr.random() > t / 3.0
        if on and (x - 960) ** 2 + (y - 1500) ** 2 < 990 ** 2: glow(p, x, y, 26, (255, 200, 100), 160); p.circle(x, y, 5, fill=(255, 220, 120), w=0)
    for k, x in enumerate((640, 1280)): rect(p, x - 180, 120, x + 180, 420, (20, 20, 30), 9); head(p, x, 300, 80, "sad", (0, 1), False, "short")
def s_lastalive(p, t):   # they thought they were the last people alive. exactly like you.
    bg(p, (6, 8, 25)); stars(p, 150, 18, t)
    iss(p, 960, 330, 0.4, t, 40); p.circle(960, 1600, 820, fill=(60, 130, 210), w=10)
    you(p, 960, 900, 0.5, t, "sad", "stand", look=(0, -1))
    tag(p, "THEY THOUGHT THE SAME")
def s_problem(p, t):   # their food is running low
    bg(p, (235, 235, 240)); rect(p, 500, 260, 1420, 880, (210, 210, 220), 9); rect(p, 540, 300, 1380, 840, (240, 240, 245), 5)
    for k in range(3): rect(p, 600 + k * 260, 640, 800 + k * 260, 820, (250, 250, 250), 5)
    for k in range(4): x = 700 + k * 180 + 30 * math.sin(t + k); y = 500 + 40 * math.sin(t * 1.3 + k); p.poly([(x - 40, y - 30), (x + 40, y - 40), (x + 45, y + 30), (x - 35, y + 35)], (220, 220, 225), 5)
    tag(p, "FOOD: RUNNING LOW", RED)
def s_orbit(p, t):   # the station needs a push, or its orbit slowly sinks
    bg(p, (6, 8, 25)); stars(p, 150, 19, t); p.circle(960, 1500, 900, fill=(60, 130, 210), w=10)
    r = 1180 - 120 * ease(t / 3.0); a = -math.pi / 2 - 0.5 + t * 0.25
    pts = [(960 + math.cos(b) * (1180 - 120 * ease(t / 3.0) * (b - (-math.pi / 2 - 0.5)) / max(0.01, t * 0.25 + 1e-3)), 1500 + math.sin(b) * (1180 - 120 * ease(t / 3.0))) for b in [-math.pi / 2 - 0.5 + k * 0.02 for k in range(int(t * 12) + 2)]]
    p.d.arc([(960 - 1180) * SS, (1500 - 1180) * SS, (960 + 1180) * SS, (1500 + 1180) * SS], 230, 310, fill=(120, 120, 150), width=4 * SS)
    ix, iy = 960 + math.cos(a) * r, 1500 + math.sin(a) * r; iss(p, ix, iy, 0.18, t)
    p.line([(ix, iy + 50), (ix + 20, iy + 150)], 8, RED); p.poly([(ix - 5, iy + 140), (ix + 45, iy + 140), (ix + 20, iy + 190)], RED, 0)
    tag(p, "ITS ORBIT SINKS", (255, 255, 255))
def s_forever(p, t):   # it can't stay up there forever
    bg(p, (6, 8, 25)); stars(p, 150, 19, t); p.circle(960, 1700, 1000, fill=(60, 130, 210), w=10)
    iss(p, 960, 420 + t * 40, 0.6, t)
    tag(p, "NOT FOREVER", RED)
def s_home(p, t):   # they have to come home: capsule undocks and flies (RIGHT)
    bg(p, (6, 8, 25)); stars(p, 150, 20, t); p.circle(960, 1800, 1100, fill=(60, 130, 210), w=10)
    iss(p, 600 - t * 40, 300, 0.45, t); capsule(p, lerp(820, 1400, ease(t / 2.5)), 520, 0.6, t)
    tag(p, "COMING HOME", (255, 255, 255))
def s_reentry(p, t):   # capsule flies itself back (fire, RIGHT and down)
    bg(p, (40, 60, 120)); x = lerp(500, 1300, t / 3.0); y = lerp(250, 600, t / 3.0)
    for k in range(10): xx = (k * 260 - t * 700) % (W + 400) - 200; p.line([(xx, 100 + k * 90), (xx - 200, 100 + k * 90 - 60)], 5, (150, 170, 220))
    capsule(p, x, y, 0.8, t, fire=1.0)
def s_lands_ocean(p, t):   # but it lands in the ocean
    bg(p, SKY); ocean(p, 640, t)
    y = lerp(-100, 640, ease(t / 1.8)); parachutes(p, 960, y, 0.6, 4, 1.0, t); capsule(p, 960, y, 0.6, t)
    if t > 1.8:
        for k in range(8): a = k * 0.8; p.line([(960 + math.cos(a) * 120, 640), (960 + math.cos(a) * 200, 640 - 60 - 40 * math.sin(a))], 7, (220, 240, 255))
def s_ship(p, t):   # normally a whole ship full of people is waiting
    bg(p, SKY); ocean(p, 640, t)
    p.poly([(250, 580), (1600, 580), (1500, 760), (330, 760)], (60, 70, 90), 9); rect(p, 1100, 400, 1450, 580, (240, 240, 245), 8)
    for k in range(12): x = 380 + k * 90; head(p, x, 520, 34, "smile", (1, 0), False, "short"); p.line([(x, 554), (x, 590)], 6)
    capsule(p, 1750, 680, 0.4, t)
    tag(p, "NORMALLY...", INK)
def s_onlyyou(p, t):   # this time, there's only you
    bg(p, (150, 170, 190)); ocean(p, 640, t); rect(p, 600, 960, 1320, 1000, BROWN, 6)
    for px in (660, 960, 1260): rect(p, px - 14, 1000, px + 14, H + 20, BROWN, 5)
    you(p, 960, 965, 0.9, t, "shock", "hands_head")
    tag(p, "THIS TIME: ONLY YOU", RED)
def s_findboat(p, t):   # find a boat, teach yourself to drive it (RIGHT)
    bg(p, SKY); ocean(p, 620, t * 3); x = lerp(500, 1200, t / 3.0)
    boat(p, x, 720, 1.1, t); you(p, x + 10, 620, 0.45, t, "shock", "hold", look=(1, 0))
    for k in range(4): p.line([(x - 320 - k * 50, 700 + k * 20), (x - 480 - k * 60, 700 + k * 20)], 6, (230, 240, 255))
def s_coords(p, t):   # follow the coordinates they read out over the radio
    bg(p, (240, 225, 190)); rect(p, 300, 150, 1620, 930, (190, 220, 240), 9)
    p.poly([(300, 150), (700, 150), (600, 500), (300, 600)], (210, 190, 140), 6)
    path = [(620, 450 + 30 * math.sin(k / 3)) if False else (600 + k * 30, 470 + 140 * math.sin(k / 6)) for k in range(int(ease(t / 2.5) * 30) + 1)]
    for k in range(len(path) - 1): p.line([path[k], path[k + 1]], 6, RED)
    p.line([(1450, 500), (1530, 580)], 12, RED); p.line([(1530, 500), (1450, 580)], 12, RED)
    p.text(1490, 650, "34.2 N", 50, INK); tag(p, "THE COORDINATES", INK)
def s_wait(p, t):   # wait. alone. in the middle of the ocean.
    bg(p, (180, 200, 220)); ocean(p, 700, t); boat(p, 960, 760, 0.35, t); you(p, 960, 710, 0.15, t, "calm", "stand")
    tag(p, "ALONE", INK, 120)
def s_dot(p, t):   # a tiny dot in the sky
    bg(p, SKY); ocean(p, 720, t); y = lerp(150, 260, t / 2); p.circle(1200, y, 10, fill=INK, w=0)
    for k in range(3): u = (t + k / 3) % 1; p.circle(1200, y, 20 + 60 * u, fill=None, w=4)
    you(p, 520, 1000, 0.9, t, "shock", "point", look=(1, -1))
def s_chutes(p, t):   # four parachutes opening, one after another
    bg(p, SKY); y = 640 + t * 30
    for k in range(4):
        o = min(1, max(0, (t - k * 0.35) * 3))
        if o > 0:
            ox = (k - 1.5) * 300 * 0.8; r = 130 * o; cx, cy = 960 + ox, y - 420
            p.line([(960, y - 100), (cx - r, cy)], 3); p.line([(960, y - 100), (cx + r, cy)], 3)
            p.poly([(cx + math.cos(math.radians(a)) * r, cy + math.sin(math.radians(a)) * r * 0.7) for a in range(180, 361, 15)], (240, 240, 240) if k % 2 else (220, 70, 60), 5)
    capsule(p, 960, y, 0.55, t)
    p.text(1650, 900, f"{min(4, 1 + int(t / 0.35))}/4", 100, RED, 6)
def s_splash(p, t):   # a splash
    bg(p, SKY); ocean(p, 680, t); capsule(p, 960, 640 + 10 * math.sin(t * 2), 0.6, t)
    for k in range(12): a = math.pi * (k / 11); h_ = 260 * max(0, 1 - t / 1.2); p.line([(960 + math.cos(a) * 160, 690), (960 + math.cos(a) * (200 + h_ * 0.5), 690 - h_ * math.sin(a))], 8, (220, 240, 255))
    tag(p, "SPLASH", (60, 120, 180), 130)
def s_pullup(p, t):   # pull up next to the capsule (boat travels RIGHT)
    bg(p, SKY); ocean(p, 640, t); capsule(p, 1400, 620, 0.7, t)
    x = lerp(200, 900, ease(t / 2.2)); boat(p, x, 720, 0.9, t); you(p, x + 40, 640, 0.45, t, "smile", "stand", look=(1, 0))
def s_knock(p, t):   # knock on the side
    bg(p, SKY); ocean(p, 760, t); capsule(p, 1200, 560, 1.6, t)
    k_ = (t * 3) % 1 < 0.5; p.circle(780 + (20 if k_ else 0), 560, 80, w=8); p.line([(700, 600), (300, 900)], 10)
    if k_: p.text(900, 400, "KNOCK", 90, RED, 6)
def s_hatch(p, t):   # the hatch slowly opens... someone looks back at you
    bg(p, SKY); ocean(p, 860, t); o = ease(t / 2.0); capsule(p, 960, 580, 2.6, t, hatch=max(0.01, o))
    if o > 0.3:
        hx, hy = 960, 560; r = 120
        p.circle(hx, hy, r * 1.35, fill=SUIT, w=8); head(p, hx, hy, r, "smile", (0, 0), False, "short")
def s_notlast(p, t):   # you're not the last person on Earth anymore
    bg(p, (250, 200, 150)); ocean(p, 700, t); boat(p, 960, 790, 1.1, t)
    you(p, 760, 720, 0.45, t, "smile", "wave")
    for k, x in enumerate((940, 1060, 1180)): astro(p, x, 720, 0.45, t + k, "smile", "wave" if k == 1 else "stand", ph=k)
    tag(p, "NOT THE LAST ANYMORE", INK, 92)
def s_question(p, t):   # alone down here... or stuck up there?
    rect(p, 0, 0, W / 2, H, (130, 190, 120), 0); street(p, t, 700) if False else None
    bg(p, (6, 8, 25)); p.d.rectangle([0, 0, W / 2 * SS, H * SS], fill=(160, 200, 230)); band(p, 760, H, (110, 165, 85), False); stars(p, 80, 23, t)
    p.d.rectangle([0, 760 * SS, W / 2 * SS, H * SS], fill=(110, 165, 85)); p.d.rectangle([W / 2 * SS, 760 * SS, W * SS, H * SS], fill=(6, 8, 25))
    you(p, 480, 960, 0.8, t, "sad", "stand", look=(1, 0)); iss(p, 1440, 520, 0.45, t, 30)
    p.line([(W / 2, 0), (W / 2, H)], 10); p.text(480, 140, "ALONE DOWN HERE", 66, INK); p.text(1440, 140, "STUCK UP THERE", 66, (255, 255, 255))
    p.text(W / 2, 620, "?", 160 + 10 * math.sin(t * 4), RED, 8)
S = [("you're standing", s_hook, 1.0, 1.06, 0), ("no cars", s_nocars, 1.0, 1.05, 0), ("no voices", s_novoices, 1.05, 1.0, 0), ("no one every", s_noone, 1.0, 1.06, 0),
     ("single person on", s_globe, 1.0, 1.08, 0), ("except you", s_except, 1.0, 1.15, 0), ("and in about", s_boatflash, 1.0, 1.06, 0), ("because somebody up", s_someone, 1.0, 1.05, 0),
     ("but let's start", s_beginning, 1.0, 1.06, 0), ("you wake up", s_wake, 1.0, 1.06, 0), ("your alarm didn't", s_alarm, 1.06, 1.0, 0), ("there's no traffic", s_window, 1.0, 1.06, 0),
     ("you call your", s_callmom, 1.0, 1.06, 0), ("it rings and", s_rings, 1.0, 1.04, 0), ("you walk outside", s_outside, 1.0, 1.04, 0), ("a coffee is", s_coffee, 1.0, 1.08, 0),
     ("phones are buzzing", s_phones, 1.06, 1.0, 0), ("you shout", s_shout, 1.0, 1.05, 0), ("at first it's", s_terrify, 1.0, 1.1, 4), ("then it gets", s_amazing, 1.0, 1.05, 0),
     ("you walk into", s_shop, 1.0, 1.05, 0), ("nobody stops you", s_nostop, 1.0, 1.04, 0), ("you grab the", s_keys, 1.0, 1.1, 0), ("and drive it", s_drive, 1.0, 1.04, 3),
     ("you eat ice", s_icecream, 1.0, 1.06, 0), ("and you sleep", s_mansion, 1.0, 1.06, 0), ("but the world", s_runworld, 1.0, 1.05, 0), ("within hours power", s_powerdown, 1.0, 1.06, 0),
     ("one fails the", s_grid, 1.0, 1.04, 0), ("that night you", s_blackout, 1.0, 1.06, 0), ("more stars than", s_stars, 1.0, 1.08, 0), ("underground something else", s_subway, 1.0, 1.05, 0),
     ("now the pumps", s_flood, 1.0, 1.06, 0), ("by the end", s_deadphone, 1.0, 1.06, 0), ("it doesn't matter", s_internet, 1.0, 1.05, 0), ("every fridge in", s_fridge, 1.0, 1.06, 0),
     ("and the whole", s_smell, 1.0, 1.05, 0), ("at night you", s_dogs, 1.0, 1.04, 0), ("you stop going", s_hide, 1.0, 1.08, 0), ("you leave a", s_radio, 1.0, 1.06, 0),
     ("now it's not", s_survival, 1.0, 1.06, 0), ("fresh food is", s_cans, 1.0, 1.06, 0), ("you drag a", s_generator, 1.0, 1.04, 0), ("and siphon fuel", s_siphon, 1.0, 1.05, 0),
     ("just so you", s_onelight, 1.0, 1.08, 0), ("you plant vegetables", s_seeds, 1.0, 1.05, 0), ("most of them", s_dying, 1.0, 1.06, 0), ("then winter comes", s_winter, 1.0, 1.05, 0),
     ("you move into", s_fireplace, 1.0, 1.06, 0), ("one morning you", s_tooth, 1.0, 1.08, 0), ("there are no", s_nodoctors, 1.0, 1.05, 0), ("something tiny could", s_tiny, 1.0, 1.1, 0),
     ("but the worst", s_silence, 1.0, 1.06, 0), ("you start talking", s_talk, 1.0, 1.05, 0), ("you set two", s_plates, 1.0, 1.06, 0), ("you say goodnight", s_goodnight, 1.0, 1.06, 0),
     ("after about a", s_stale, 1.0, 1.06, 0), ("so you ride", s_bike, 1.0, 1.04, 0), ("and nature is", s_grass, 1.0, 1.06, 0), ("ivy is climbing", s_ivy, 1.0, 1.05, 0),
     ("one morning a", s_deer, 1.0, 1.04, 0), ("like you're the", s_stare, 1.0, 1.08, 0), ("the air is", s_air, 1.0, 1.05, 0), ("the night sky", s_clearsky, 1.0, 1.06, 0),
     ("then one night", s_roof, 1.0, 1.05, 0), ("and one of", s_moving, 1.0, 1.04, 0), ("it's bright", s_bright, 1.0, 1.04, 0), ("you know what", s_iss, 1.0, 1.08, 0),
     ("and you realise", s_onearth, 1.0, 1.05, 0), ("the astronauts astronauts", s_astronauts, 1.0, 1.05, 0), ("on the station", s_hamradio, 1.0, 1.06, 0), ("so you find one", s_battery, 1.0, 1.05, 0),
     ("and every time", s_call, 1.0, 1.04, 0), ("hello is anyone", s_hello1, 1.0, 1.06, 0), ("nothing for weeks", s_nothing, 1.0, 1.05, 0), ("then one night through", s_static, 1.0, 1.06, 2),
     ("hello who is", s_hello2, 1.0, 1.08, 0), ("you start crying", s_cry, 1.0, 1.08, 0), ("they've been up", s_watching, 1.0, 1.05, 0), ("they thought they", s_lastalive, 1.0, 1.06, 0),
     ("but they have", s_problem, 1.0, 1.05, 0), ("and the station", s_orbit, 1.0, 1.05, 0), ("without anyone on", s_forever, 1.0, 1.06, 0), ("they have to", s_home, 1.0, 1.04, 0),
     ("their capsule can", s_reentry, 1.0, 1.05, 3), ("but it lands", s_lands_ocean, 1.0, 1.05, 0), ("and normally a", s_ship, 1.0, 1.05, 0), ("this time there's", s_onlyyou, 1.0, 1.08, 0),
     ("so you find a boat", s_findboat, 1.0, 1.04, 0), ("you follow the", s_coords, 1.0, 1.05, 0), ("and you wait", s_wait, 1.0, 1.06, 0), ("then you see", s_dot, 1.0, 1.06, 0),
     ("four parachutes opening", s_chutes, 1.0, 1.04, 0), ("a splash", s_splash, 1.0, 1.06, 6), ("you pull up", s_pullup, 1.0, 1.04, 0), ("you knock on", s_knock, 1.0, 1.05, 0),
     ("the hatch slowly", s_hatch, 1.0, 1.08, 0), ("you're not the", s_notlast, 1.0, 1.06, 0), ("so would you", s_question, 1.0, 1.06, 0)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
assert all(SHOTS[i][0] < SHOTS[i + 1][0] for i in range(len(SHOTS) - 1)), [(S[i][0], SHOTS[i][0]) for i in range(len(SHOTS) - 1) if SHOTS[i][0] >= SHOTS[i + 1][0]]
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 6 or x[0][-1:] in '.,?!":': GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 52)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T)
    ImageDraw.Draw(o).text((W / 2, 1020), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i)
    st[1](p, t)
    z = lerp(st[2], st[3], ease(u)); shk = st[4] * math.exp(-t * 2.0)
    if shk > 0.5: z = max(z, 1.03)
    cx, cy = W * SS / 2 + shk * math.sin(T * 63) * SS, H * SS / 2 + shk * math.cos(T * 47) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    o = im.resize((W, H), Image.LANCZOS, box=(cx - hw, cy - hh, cx + hw, cy + hh))
    if t < 0.1 and i > 0: o = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), o, 0.6 + t / 0.1 * 0.4)
    subtitle(o, T)
    return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        a_, b_ = int(sys.argv[2]), int(sys.argv[3]); tiles = []
        for i in range(a_, min(b_, len(SHOTS))):
            s = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END; T = s[0] + (nxt - s[0]) * 0.7
            tl = frame(T).resize((384, 216)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        cols = 5; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (384 * cols, 216 * rows)); [sh.paste(tl, (384 * (k % cols), 216 * (k // cols))) for k, tl in enumerate(tiles)]; sh.save(f"{JOB}/review_{a_}.png"); print(len(SHOTS), END)
    elif sys.argv[1] == "one":
        frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            T = fr / FPS; o = frame(T)
            if T > END - 0.6: o = Image.blend(Image.new("RGB", (W, H)), o, max(0, (END - T) / 0.6))
            pr.stdin.write(o.tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
