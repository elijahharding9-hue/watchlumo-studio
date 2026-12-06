"""What if you were a million times stronger? Stickadox look (sx.py), Stickadox formula. Job 2026-12-02-2339."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import *
JOB = os.environ.get("SXJOB", "/home/claude/strong")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…') for x in WORDS]
def at(phrase, n=0):
    if "#" in phrase: phrase, n = phrase.split("#"); n = int(n)
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.0
BGC = {}
def bg(key, fn):
    if key not in BGC: BGC[key] = fn()
    return BGC[key].copy()
# ================================================================== sets
NIGHT = ((10, 14, 42), (58, 40, 92))
def city_night(seed=2, top=NIGHT[0], bot=NIGHT[1], ground=1500, moonxy=(830, 260)):
    def b():
        im = grad(top, bot); d = D(im); stars(d, 90, seed, 0)
        if moonxy: moon(im, *moonxy); d = D(im)
        skyline(d, ground - 40, seed + 3, (34, 36, 80), (255, 200, 120), 300, 700, 0.25); skyline(d, ground, seed + 7, (20, 22, 52), (255, 215, 130), 200, 520, 0.35)
        rect(d, 0, ground, W, H, (22, 22, 40)); rect(d, 0, ground + 90, W, ground + 100, (60, 60, 90))
        return im
    return bg(("city", seed, ground, moonxy), b)
def bedroom():
    def b():
        im = grad((52, 44, 92), (36, 30, 66)); d = D(im)
        rect(d, 560, 300, 980, 860, (30, 26, 60), 16); im2 = grad((255, 160, 120), (120, 90, 170)).crop((P(560), P(300), P(980), P(860)))
        im.alpha_composite(im2.resize((P(390), P(530))), (P(575), P(315)))
        d = D(im); line(d, [(770, 315), (770, 845)], (30, 26, 60), 12); line(d, [(575, 580), (965, 580)], (30, 26, 60), 12)
        circ(d, 690, 470, 50, (255, 230, 170)); soft_light(im, 770, 580, 520, (255, 170, 120), 90); d = D(im)
        rect(d, 120, 380, 360, 700, (226, 92, 52), 8); d.text((P(240), P(540)), "1M", font=font(90), fill=(255, 230, 200), anchor="mm")
        rect(d, 0, 1480, W, H, (40, 32, 62))
        return im
    return bg("bedroom", b)
def kitchen():
    def b():
        im = grad((60, 50, 96), (44, 36, 76)); d = D(im)
        for k in range(4): rect(d, 60 + k * 250, 260, 290 + k * 250, 560, (80, 70, 130), 10); circ(d, 260 + k * 250, 410, 9, (200, 190, 230))
        rect(d, 380, 640, 700, 960, (30, 26, 60), 12); im.alpha_composite(grad((255, 180, 120), (150, 100, 170)).crop((0, 0, P(290), P(290))), (P(395), P(655)))
        soft_light(im, 540, 800, 500, (255, 190, 130), 80); d = D(im)
        rect(d, 0, 1100, W, 1160, (70, 62, 110)); rect(d, 0, 1160, W, H, (38, 32, 62))
        return im
    return bg("kitchen", b)
def table(d, y=1380, x0=150, x1=930): rect(d, x0, y, x1, y + 40, (150, 96, 70), 10); rect(d, x0 + 40, y + 40, x0 + 70, y + 330, (110, 70, 52)); rect(d, x1 - 70, y + 40, x1 - 40, y + 330, (110, 70, 52))
def park():
    def b():
        im = grad((255, 160, 120), (110, 120, 200), (200, 130, 170)); d = D(im); soft_light(im, 300, 900, 600, (255, 220, 160), 130); d = D(im)
        circ(d, 300, 900, 90, (255, 235, 190)); clouds(d, 500, 3, (255, 210, 210, 160), 5)
        for k, (x, s) in enumerate(((120, 1.0), (930, 1.2), (700, 0.7))):
            rect(d, x - 18 * s, 1150 - 260 * s, x + 18 * s, 1260, (70, 50, 70)); circ(d, x, 1150 - 300 * s, 150 * s, (40, 70, 90)); circ(d, x - 90 * s, 1150 - 230 * s, 110 * s, (46, 80, 100)); circ(d, x + 90 * s, 1150 - 240 * s, 110 * s, (36, 66, 86))
        rect(d, 0, 1200, W, H, (52, 96, 92)); poly(d, [(420, H), (660, H), (580, 1200), (500, 1200)], (190, 160, 150))
        return im
    return bg("park", b)
def dusk_bridge():
    def b():
        im = grad((40, 40, 100), (240, 120, 100), (150, 70, 130)); d = D(im); stars(d, 40, 9, 0, 0.3)
        soft_light(im, 540, 1150, 500, (255, 170, 110), 140); d = D(im); circ(d, 540, 1150, 80, (255, 210, 160))
        skyline(d, 1180, 21, (60, 40, 90), (255, 200, 140), 120, 300, 0.2)
        poly(d, [(0, 1180), (W, 1180), (W, H), (0, H)], (26, 22, 52))
        poly(d, [(0, 1250), (330, 1250), (380, H), (0, H)], (44, 34, 70)); poly(d, [(W, 1250), (750, 1250), (700, H), (W, H)], (44, 34, 70))
        return im
    return bg("duskbridge", b)
def lab():
    def b():
        im = grad((16, 28, 52), (24, 46, 70)); d = D(im)
        for k in range(3): rect(d, 80 + k * 320, 260, 340 + k * 320, 520, (12, 22, 40), 12, (80, 200, 255), 4)
        for k in range(3):
            for j in range(5): rect(d, 110 + k * 320, 300 + j * 40, 110 + k * 320 + 60 + (j * 37 + k * 50) % 150, 318 + j * 40, (80, 200, 255, 160), 4)
        rect(d, 0, 1350, W, H, (14, 22, 40)); rect(d, 0, 1350, W, 1365, (60, 160, 220))
        return im
    return bg("lab", b)
def space(seed=4, earth=None):
    def b():
        im = grad((4, 6, 20), (18, 14, 50)); d = D(im); stars(d, 220, seed, 0, 1.0)
        for k in range(3): soft_light(im, [200, 850, 500][k], [400, 1200, 800][k], 420, [(120, 60, 180), (40, 90, 180), (160, 60, 120)][k], 60)
        if earth: earth_ball(im, *earth)
        return im
    return bg(("space", seed, earth), b)
def earth_ball(im, x, y, r):
    soft_light(im, x, y, r * 1.3, (90, 170, 255), 150); d = D(im); circ(d, x, y, r, (30, 80, 170)); rr = random.Random(5)
    for k in range(9):
        cx, cy = x + rr.uniform(-0.7, 0.7) * r, y + rr.uniform(-0.7, 0.7) * r
        if (cx - x) ** 2 + (cy - y) ** 2 < (r * 0.8) ** 2: circ(d, cx, cy, r * rr.uniform(0.1, 0.25), (60, 140, 90))
    for k in range(6):
        cx, cy = x + rr.uniform(-0.8, 0.8) * r, y + rr.uniform(-0.8, 0.8) * r
        if (cx - x) ** 2 + (cy - y) ** 2 < (r * 0.85) ** 2: circ(d, cx, cy, r * rr.uniform(0.06, 0.14), (235, 240, 255, 200))
    d.chord([P(x - r), P(y - r), P(x + r), P(y + r)], 300, 120, fill=(0, 0, 20, 110))
def home_hall():
    def b():
        im = grad((70, 52, 80), (40, 30, 56)); d = D(im)
        for k in range(3): rect(d, 140 + k * 300, 380, 300 + k * 300, 600, (110, 80, 100), 8, (190, 150, 120), 6)
        soft_light(im, 540, 260, 420, (255, 200, 140), 120); d = D(im); circ(d, 540, 250, 40, (255, 230, 170))
        rect(d, 0, 1480, W, H, (90, 62, 64)); rect(d, 0, 1480, W, 1500, (120, 84, 80))
        return im
    return bg("hall", b)
# ================================================================== props
def bus(d, x, y, s, tilt=0, kids=True, t=0):
    """School bus, side view, centre bottom at (x, y). tilt in degrees (front down = +)."""
    L, Hh = 760 * s, 300 * s; a = math.radians(tilt)
    def R(px, py): return (x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a))
    def box(x0, y0, x1, y1, col): poly(d, [R(x0, y0), R(x1, y0), R(x1, y1), R(x0, y1)], col)
    box(-L / 2, -Hh, L / 2, -20 * s, (245, 186, 40)); box(L / 2 - 10 * s, -Hh + 60 * s, L / 2 + 70 * s, -20 * s, (245, 186, 40))
    box(-L / 2, -Hh * 0.42, L / 2 + 70 * s, -Hh * 0.36, (30, 30, 40)); box(-L / 2, -Hh, L / 2, -Hh + 22 * s, (220, 160, 30))
    for k in range(6):
        wx = -L / 2 + 40 * s + k * 112 * s; box(wx, -Hh + 45 * s, wx + 86 * s, -Hh + 140 * s, (150, 200, 240))
        if kids:
            hx, hy = R(wx + 43 * s, -Hh + 110 * s); circ(d, hx, hy, 26 * s, HEAD)
            for sg in (-1, 1): circ(d, hx + sg * 9 * s, hy - 2 * s, 7 * s, WHITE)
    box(L / 2 + 5 * s, -Hh + 70 * s, L / 2 + 60 * s, -Hh * 0.5, (150, 200, 240))
    for wx in (-L / 2 + 140 * s, L / 2 - 60 * s):
        cx, cy = R(wx, -10 * s); circ(d, cx, cy, 52 * s, (30, 30, 36)); circ(d, cx, cy, 22 * s, (140, 140, 150))
    box(-L / 2 - 14 * s, -60 * s, -L / 2 + 4 * s, -20 * s, (80, 80, 90))
    return R(-L / 2 - 6 * s, -45 * s)
def egg(d, x, y, s=1.0, cracked=False, col=(250, 244, 230)):
    if cracked:
        circ(d, x, y + 8 * s, 34 * s, (255, 255, 255, 220)); circ(d, x, y + 6 * s, 15 * s, (255, 190, 40))
        poly(d, [(x - 30 * s, y - 6 * s), (x - 10 * s, y - 30 * s), (x - 2 * s, y - 8 * s)], col); return
    d.ellipse([P(x - 30 * s), P(y - 40 * s), P(x + 30 * s), P(y + 36 * s)], fill=col)
def pov_arm(d, sx, sy, hx, hy, w=150, fist=95, col=HOOD):
    """First-person arm: hoodie sleeve with a cuff, black hand with four fingers and a thumb."""
    L = math.hypot(hx - sx, hy - sy); ux, uy = (hx - sx) / L, (hy - sy) / L; nx, ny = -uy, ux
    cx, cy = hx - ux * fist * 1.1, hy - uy * fist * 1.1
    line(d, [(sx, sy), (cx, cy)], col, w)
    line(d, [(cx - ux * w * 0.35, cy - uy * w * 0.35), (cx, cy)], tuple(max(0, c - 45) for c in col), w * 1.05)
    d.ellipse([P(hx - fist * 0.95), P(hy - fist * 0.95), P(hx + fist * 0.95), P(hy + fist * 0.95)], fill=HEAD)
    for k in range(4):
        o = (k - 1.5) * fist * 0.42; bx, by = hx + nx * o + ux * fist * 0.5, hy + ny * o + uy * fist * 0.5
        line(d, [(bx, by), (bx + ux * fist * 0.75, by + uy * fist * 0.75)], HEAD, fist * 0.36)
        line(d, [(bx + ux * fist * 0.1, by + uy * fist * 0.1), (bx + ux * fist * 0.12, by + uy * fist * 0.12)], (60, 60, 70), fist * 0.36)
    tx, ty = hx + nx * fist * 0.95, hy + ny * fist * 0.95; line(d, [(hx + nx * fist * 0.5, hy + ny * fist * 0.5), (tx + ux * fist * 0.3, ty + uy * fist * 0.3)], HEAD, fist * 0.38)
def tv(d, x, y, w, h, t, mood="smile"):
    rect(d, x - w / 2 - 14, y - h / 2 - 14, x + w / 2 + 14, y + h / 2 + 14, (20, 20, 30), 14)
    rect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, (40, 60, 120), 6)
    r = h * 0.28; circ(d, x, y + h * 0.5 - r * 0.2, r * 1.3, HOOD); circ(d, x, y - h * 0.05, r, HEAD); face(d, x, y - h * 0.05, r, (0, 0), mood)
    rect(d, x - w / 2, y + h / 2 - h * 0.2, x + w / 2, y + h / 2, (200, 40, 40)); d.text((P(x), P(y + h / 2 - h * 0.1)), "BREAKING", font=font(h * 0.11), fill=WHITE, anchor="mm")
def number_card(im, txt, t, y=900, sz=260, col=GOLD):
    title(im, [(txt, sz, col)], t, y)
def bar(d, x0, y0, x1, y1, u, col): rect(d, x0, y0, x1, y1, (20, 24, 40), (y1 - y0) / 2); rect(d, x0, y0, x0 + (x1 - x0) * max(0.02, u), y1, col, (y1 - y0) / 2)
# ================================================================== shots (im, t, u) -> draws on the 2x canvas
def s_hook(im, t, u):   # frame 1: the hero holds a whole bus over his head in a night city
    im.paste(city_night(2)); d = D(im); speedlines(im, t, 22, (255, 200, 140), 2, 540, 1100, 70, 420)
    ring_wave(im, 540, 1560, (t % 1.2), 520, (255, 160, 90), 9, 1.0); cracks(im, 540, 1560, 1, 9, 520, 4, (8, 8, 14), 8)
    # bus is drawn first so the head sits in front of it; hands grip its underside
    s = 1.0; top = 1640 - 460 * s; hy = top + 40 * s - 203 * s
    bus(d, 540 + 4 * math.sin(t * 5), hy + 16, 1.05, 1.5 * math.sin(t * 2), kids=True)
    debris(im, t % 1.4, 540, hy - 150, 14, 3, (60, 50, 80), 420, 300, 1800) if False else None
    character(im, 540, 1640, s, t, "determined", (0, -0.6), (255, 140, 70), pose="lift", legs="crouch", bob=False)
    for sx_ in (230, 850): debris(im, (t + 0.3 + sx_ / 900) % 1.1, sx_, hy + 20, 9, 7 + sx_, (50, 50, 60), 90, 50, 2400, (16, 34))
    rect(D(im), 130, 200, 950, 600, (14, 20, 56, 225), 40, (255, 140, 70), 5)
    title(im, [("WHAT IF YOU WERE", 60, CREAM), ("1,000,000x", 130, (255, 80, 60)), ("STRONGER?", 96, GOLD)], 1.0, 275)
def s_not2(im, t, u):
    im.paste(grad((24, 22, 60), (60, 40, 92))); d = D(im); soft_light(im, 540, 1000, 600, (120, 90, 200), 80)
    character(im, 540, 1650, 0.95, t, "calm", (0, -0.4), pose="flex"); title(im, [("NOT 2x", 190, CREAM)], t, 420)
def s_not100(im, t, u):
    im.paste(grad((40, 22, 60), (90, 40, 70))); d = D(im); soft_light(im, 540, 1000, 600, (230, 110, 80), 90)
    ch = character(im, 540, 1650, 0.95, t, "proud", (0, -0.6), pose="lift", legs="stand")
    hx = (ch["hands"][0][0] + ch["hands"][1][0]) / 2; hy = ch["hands"][0][1]
    rect(d, ch["hands"][0][0] - 20, hy - 22, ch["hands"][1][0] + 20, hy + 2, (60, 60, 70), 8)
    for sg in (-1, 1): rect(d, (ch["hands"][0][0] - 40 if sg < 0 else ch["hands"][1][0] - 20), hy - 120, (ch["hands"][0][0] + 20 if sg < 0 else ch["hands"][1][0] + 40), hy + 100, (40, 40, 50), 16)
    title(im, [("NOT 100x", 170, CREAM)], t, 380)
def s_million(im, t, u):
    im.paste(grad((60, 20, 30), (20, 10, 40))); d = D(im); speedlines(im, t, 40, (255, 190, 120), 5, 540, 960, 120, 300)
    burst(im, 540, 960, t, 600, (255, 190, 100)); ring_wave(im, 540, 960, t, 700, (255, 220, 160), 14, 0.8, 1.0)
    n = int(lerp(1, 1000000, ease(min(1, t / 0.6)))); title(im, [(f"{n:,}x", 200, GOLD)], 0.5, 600)
    character(im, 540, 1350, 0.6, t, "determined", (0, -0.8), (255, 140, 70), pose="flex")
def s_day1(im, t, u):
    im.paste(bedroom()); d = D(im)
    rect(d, 120, 1250, 760, 1480, (90, 100, 170), 30); rect(d, 120, 1180, 300, 1290, (230, 230, 245), 30)
    rect(d, 800, 1260, 1000, 1480, (120, 80, 60), 10); circ(d, 900, 1215, 46, (230, 60, 50)); circ(d, 900, 1215, 34, (250, 245, 235))
    sit = min(1, t / 0.8); character(im, 300, 1480, 0.75, t, "calm" if t < 0.7 else "smile", (0.6, -0.2), pose="stand" if t < 0.6 else "shrug", legs="sit")
    rect(d, 120, 1330, 760, 1480, (80, 90, 160), 30)
    title(im, [("DAY 1", 150, CREAM)], t - 0.05, 370)
def s_alarm(im, t, u):  # POV: alarm ringing on the bedside table
    im.paste(bedroom()); shade(im, (20, 10, 40), 90); d = D(im)
    rect(d, -20, 1250, W + 20, H, (120, 80, 60)); rect(d, -20, 1250, W + 20, 1290, (150, 100, 76))
    jx = 10 * math.sin(t * 60); cx, cy = 540 + jx, 1000
    for sg in (-1, 1): circ(d, cx + sg * 150, cy - 230, 70, (240, 70, 60)); line(d, [(cx + sg * 110, cy + 210), (cx + sg * 170, cy + 280)], (40, 40, 50), 26)
    circ(d, cx, cy, 260, (230, 60, 50)); circ(d, cx, cy, 215, (250, 245, 235))
    for k in range(12): a = k / 12 * 2 * math.pi; line(d, [(cx + math.cos(a) * 180, cy + math.sin(a) * 180), (cx + math.cos(a) * 200, cy + math.sin(a) * 200)], HEAD, 10)
    line(d, [(cx, cy), (cx, cy - 150)], HEAD, 14); line(d, [(cx, cy), (cx + 100, cy + 30)], HEAD, 14); circ(d, cx, cy, 16, HEAD)
    for k in range(3):
        for sg in (-1, 1): d.arc([P(cx + sg * 300 - 60 - k * 40), P(cy - 360 - k * 40), P(cx + sg * 300 + 60 + k * 40), P(cy - 240 + k * 40)], 200 if sg < 0 else -60, 260 if sg < 0 else 0, fill=(255, 230, 120, 200), width=P(8))
    pill(im, 540, 380, "7:00 AM", 54, t)
def s_tap(im, t, u):    # POV: your hand comes down... straight through the table
    im.paste(bedroom()); shade(im, (20, 10, 40), 90); d = D(im)
    hit = wt("and your hand") - at("you tap it") + 0.1; smashed = t > hit
    if not smashed:
        rect(d, -20, 1250, W + 20, H, (120, 80, 60)); rect(d, -20, 1250, W + 20, 1290, (150, 100, 76))
        circ(d, 540, 1040, 200, (230, 60, 50)); circ(d, 540, 1040, 165, (250, 245, 235))
        hy = lerp(380, 860, ease(t / hit)); pov_arm(d, 760, -150, 540, hy, 190, 120)
    else:
        k = t - hit; rect(d, -20, 1250, 300, H, (120, 80, 60)); rect(d, 780, 1250, W + 20, H, (120, 80, 60)); rect(d, -20, 1250, 300, 1290, (150, 100, 76)); rect(d, 780, 1250, W + 20, 1290, (150, 100, 76))
        rect(d, 300, 1250, 780, H, (70, 52, 66)); cracks(im, 300, 1270, 1, 4, 260, 3, (60, 40, 30), 6); cracks(im, 780, 1270, 1, 4, 260, 7, (60, 40, 30), 6)
        debris(im, k, 540, 1260, 26, 4, (170, 120, 86), 700, 900, 2600, (14, 34))
        cx2, cy2 = 540 + 300 * k, 1040 - 600 * k + 1600 * k * k; circ(d, cx2, cy2, 160, (230, 60, 50)); circ(d, cx2, cy2, 130, (250, 245, 235))
        pov_arm(d, 760, -150, 540, 1380, 190, 120); burst(im, 540, 1300, k, 420, (255, 230, 170))
def s_door(im, t, u):
    im.paste(home_hall()); d = D(im); off = t > wt("the whole door") - at("you grab the door")
    rect(d, 380, 520, 760, 1490, (60, 40, 50) if off else (130, 86, 70), 8)
    if not off:
        rect(d, 400, 540, 740, 1480, (176, 116, 86), 8); circ(d, 700, 1030, 18, (230, 200, 120))
        character(im, 280, 1640, 0.85, t, "calm", (1, 0), pose="point")
    else:
        k = t - (wt("the whole door") - at("you grab the door")); soft_light(im, 570, 1000, 300, (255, 230, 170), 120); d = D(im)
        ch = character(im, 560, 1660, 0.85, t, "shock", (0, -0.5), pose="lift", legs="stand", ring=(255, 140, 70))
        hy = ch["hands"][0][1]; poly(d, [(330, hy - 520), (790, hy - 560), (800, hy - 10), (340, hy + 20)], (176, 116, 86)); circ(d, 750, hy - 240, 18, (230, 200, 120))
        for hx, hhy in ch["hands"]: circ(d, hx, hhy - 10, 21 * 0.85, HEAD)
        debris(im, k, 560, 1000, 12, 6, (140, 90, 70), 500, 500); burst(im, 560, 900, k, 380)
def s_kitchen(im, t, u):
    im.paste(kitchen()); d = D(im)
    character(im, 830, 1500, 0.72, t, "calm", (-1, 0), hood=BLUEH, hair="bun", pose="cup", blinkoff=1.2)
    character(im, 360, 1640, 0.8, t, "worried", (0.3, 0.6), pose="hold", legs="sit"); table(d, 1420, 120, 760)
    circ(d, 420, 1405, 60, (230, 230, 245)); d.chord([P(360), P(1345), P(480), P(1465)], 0, 180, fill=(210, 210, 230))
    pill(im, 540, 360, "BREAKFAST", 56, t - 0.2)
def s_spoon(im, t, u):  # POV close: the spoon folds like paper
    im.paste(kitchen()); shade(im, (10, 6, 30), 110); d = D(im); rect(d, -20, 1300, W + 20, H, (150, 96, 70))
    b = ease((t - 0.25) / 0.6)
    a = math.radians(-35 + 150 * b); hx, hy = 560, 1080
    line(d, [(hx - 60, hy + 200), (hx, hy)], (200, 205, 220), 34)
    line(d, [(hx, hy), (hx + math.cos(a) * 260, hy + math.sin(a) * 260)], (210, 215, 230), 34)
    ex, ey = hx + math.cos(a) * 300, hy + math.sin(a) * 300; d.ellipse([P(ex - 70), P(ey - 46), P(ex + 70), P(ey + 46)], fill=(220, 225, 240))
    pov_arm(d, 1000, 2100, hx - 40, hy + 160, 180, 120)
    if t > 0.5: sparkles(im, t, hx, hy, 6, 160, (255, 255, 255))
def s_bowl(im, t, u):
    im.paste(kitchen()); d = D(im); table(d, 1380, 60, 1020); k = t - 0.15
    if k < 0: circ(d, 540, 1330, 150, (230, 230, 245)); d.chord([P(390), P(1180), P(690), P(1480)], 0, 180, fill=(80, 140, 220))
    else:
        rr = random.Random(3)
        for j in range(40):
            vx, vy = rr.uniform(-900, 900), -rr.uniform(500, 1400); px, py = 540 + vx * k, 1300 + vy * k + 1300 * k * k
            if j % 3: circ(d, px, py, rr.uniform(10, 26), (250, 250, 255, 230))
            else: rect(d, px - 14, py - 9, px + 14, py + 9, (230, 170, 70), 6)
        debris(im, k, 540, 1330, 12, 8, (80, 140, 220), 800, 1000, 2400, (20, 40)); burst(im, 540, 1300, k, 500, (255, 255, 255))
        ring_wave(im, 540, 1360, k, 600, (255, 255, 255), 10, 0.6)
    title(im, [("BOOM", 160, (255, 255, 255))], k - 0.05, 520) if k > 0 else None
def s_mum(im, t, u):    # close-up: mum just stares
    im.paste(kitchen()); d = D(im)
    big_head(im, 540, 960, 330, t, "shock", (0.2, 0.1), hood=BLUEH)
    circ(d, 540, 960 - 330 * 1.0, 330 * 0.36, HEAD) if False else None
    d = D(im); circ(d, 540, 960 - 380, 120, HEAD)   # bun
    rr = random.Random(2)
    for j in range(6): circ(d, 330 + rr.uniform(0, 420), 760 + rr.uniform(0, 300), rr.uniform(10, 18), (250, 250, 255, 220))
def s_practise(im, t, u):
    im.paste(kitchen()); d = D(im); table(d, 1420, 80, 1000)
    for k in range(6): egg(d, 640 + (k % 3) * 70, 1380 - (k // 3) * 10, 0.8)
    rect(d, 600, 1385, 830, 1420, (200, 170, 120), 6)
    ch = character(im, 360, 1660, 0.82, t, "determined", (0.7, 0.2), pose="hold", legs="sit", ring=(90, 220, 255))
    egg(d, ch["hands"][1][0] + 10, ch["hands"][1][1] - 40, 0.85)
    title(im, [("PRACTICE", 110, CREAM)], t - 0.3, 360)
def s_crack(im, t, u):  # 41 cracked eggs pile up with a counter
    im.paste(grad((40, 30, 70), (24, 20, 46))); d = D(im); rect(d, 0, 1350, W, H, (150, 96, 70)); n = int(lerp(1, 41, ease(min(1, t / 1.0))))
    rr = random.Random(6)
    for k in range(n): egg(d, rr.uniform(120, 960), rr.uniform(1100, 1560), rr.uniform(0.8, 1.3), cracked=True)
    title(im, [(f"{n}", 300, (255, 220, 90)), ("CRACKED", 90, CREAM)], 0.4, 520)
def s_egg42(im, t, u):  # POV: the 42nd egg stays whole
    im.paste(kitchen()); shade(im, (10, 6, 30), 120); d = D(im)
    soft_light(im, 540, 1000, 420, (255, 230, 160), 150); d = D(im)
    d.ellipse([P(440), P(860), P(640), P(1110)], fill=(252, 246, 232)); d.ellipse([P(480), P(900), P(540), P(960)], fill=(255, 255, 255))
    for sg in (-1, 1): pov_arm(d, 540 + sg * 520, 2100, 540 + sg * 110, 1110, 170, 70)
    if t > 0.5: sparkles(im, t, 540, 980, 8, 260)
    title(im, [("#42", 140, GOLD)], t - 0.4, 420)
def s_proud(im, t, u):
    im.paste(kitchen()); d = D(im); soft_light(im, 540, 900, 500, (255, 200, 120), 110)
    ch = character(im, 540, 1700, 0.95, t, "proud", (0, -0.7), pose="wave", ring=(255, 200, 90))
    hx, hy = ch["hands"][1]; egg(D(im), hx, hy - 60, 1.0); sparkles(im, t, hx, hy - 60, 8, 150)
def s_day3(im, t, u):
    im.paste(park()); d = D(im); x = lerp(200, 520, ease(u))
    character(im, x, 1640, 0.62, t, "smile", (1, -0.2), pose="walk", legs="walk")
    title(im, [("DAY 3", 150, CREAM)], t - 0.05, 370)
def s_crouch(im, t, u):  # low angle: bend your knees... and jump
    im.paste(park()); d = D(im); j = wt("jump") - at("bend your knees")
    if t < j: character(im, 540, 1700, 1.0, t, "determined", (0, -1), pose="pull", legs="crouch", ring=(255, 140, 70))
    else:
        k = t - j; y = 1700 - 3200 * k; ring_wave(im, 540, 1700, k, 700, (255, 230, 180), 14, 0.6); dust(im, k, 540, 1700, 14, 3, (230, 200, 190), 90, 500)
        cracks(im, 540, 1705, 1, 8, 500, 5, (30, 30, 30), 9)
        if y > -400: character(im, 540, y, 1.0, t, "determined", (0, -1), pose="lift", legs="jump"); speedlines(im, t, 18, (255, 255, 255), 8, 540, 900, 90, 380)
def s_ground(im, t, u):  # low close: trainers land, the ground cracks
    im.paste(park()); shade(im, (20, 10, 40), 60); d = D(im); rect(d, 0, 1250, W, H, (52, 96, 92))
    for sg in (-1, 1):
        x = 540 + sg * 210; line(d, [(x - sg * 20, -40), (x, 1120)], HEAD, 70)
        d.rounded_rectangle([P(x - 190), P(1100), P(x + 170), P(1260)], radius=P(70), fill=(245, 245, 245)); rect(d, x - 190, 1225, x + 170, 1265, (205, 205, 215), 20)
        line(d, [(x - 120, 1170), (x + 60, 1150)], HOOD, 16)
    cracks(im, 540, 1290, t * 1.4, 9, 1000, 11, (16, 30, 30), 12)
    ring_wave(im, 540, 1290, t, 700, (255, 255, 255), 10, 0.6)
    debris(im, t, 540, 1290, 18, 12, (40, 70, 66), 800, 1100, 2600, (14, 30))
def s_town(im, t, u):   # POV looking straight down: the town is a tiny map
    def b():
        im = grad((52, 96, 92), (40, 80, 80)); d = D(im); rr = random.Random(12)
        for x in range(-40, W + 100, 150):
            for y in range(-40, H + 100, 170):
                for k in range(4):
                    bx, by = x + 22 + (k % 2) * 52, y + 22 + (k // 2) * 62; rect(d, bx, by, bx + 44, by + 52, rr.choice([(200, 90, 70), (230, 220, 200), (120, 110, 150), (60, 70, 120), (40, 110, 70)]), 4)
        for x in range(-40, W + 100, 150): rect(d, x - 8, -50, x + 8, H + 50, (200, 190, 170))
        for y in range(-40, H + 100, 170): rect(d, -50, y - 8, W + 50, y + 8, (200, 190, 170))
        return im
    base = bg("town", b); z = 1 + 0.25 * (1 - eout(u)); cw, ch = W * K / z, H * K / z
    im.paste(base.crop((int((W * K - cw) / 2), int((H * K - ch) / 2), int((W * K + cw) / 2), int((H * K + ch) / 2))).resize((W * K, H * K), Image.BILINEAR))
    d = D(im); clouds(d, 400, 6, (255, 255, 255, 120), 4, 1.4, t, 120)
    for sg in (-1, 1): line(d, [(540 + sg * 160, -60), (540 + sg * (170 + 20 * math.sin(t * 3 + sg)), 520)], HEAD, 70); d.ellipse([P(540 + sg * 170 - 80), P(470), P(540 + sg * 170 + 80), P(590)], fill=(245, 245, 245))
    hlines(im, t, 10, (255, 255, 255), 5, -1, 90)
    pill(im, 540, 1180, "YOUR TOWN", 50, t - 0.5)
def above_clouds(sun_y=1250):
    def b():
        im = grad((30, 30, 90), (255, 150, 110), (130, 70, 150)); d = D(im); stars(d, 60, 13, 0, 0.35)
        soft_light(im, 540, sun_y, 640, (255, 190, 120), 170); d = D(im)
        d.ellipse([P(-900), P(1380), P(W + 900), P(4400)], fill=(40, 70, 140)); d.arc([P(-900), P(1380), P(W + 900), P(4400)], 200, 340, fill=(150, 210, 255), width=P(10))
        clouds(d, 1480, 14, (255, 220, 220, 220), 9, 1.2); clouds(d, 1650, 15, (240, 190, 210, 240), 9, 1.5)
        return im
    return bg(("above", sun_y), b)
def s_curve(im, t, u):
    im.paste(above_clouds()); d = D(im); hlines(im, t, 8, (255, 255, 255), 6, 1, 60, 300, 1400)
    character(im, 540, 1180 + 20 * math.sin(t * 1.5), 0.8, t, "smile", (0, 0.3), pose="float", legs="float", bob=False)
def s_wind(im, t, u):   # close-up, calm, wind
    im.paste(above_clouds()); big_head(im, 540, 980, 320, t, "smile", (0.3, 0.4), ring=(255, 210, 160)); hlines(im, t, 14, (255, 255, 255), 9, 1, 140, 300, 1700)
def s_earth_curve(im, t, u):
    def b():
        im = space(7); d = D(im); d.ellipse([P(-1400), P(1100), P(W + 1400), P(4600)], fill=(30, 80, 170)); soft_light(im, 540, 1150, 900, (255, 170, 110), 120); d = D(im)
        d.arc([P(-1400), P(1100), P(W + 1400), P(4600)], 220, 320, fill=(140, 210, 255), width=P(14)); clouds(d, 1350, 22, (235, 240, 255, 170), 8, 1.0)
        return im
    im.paste(bg("curve", b)); character(im, 540, 980, 0.32, t, "smile", (0, 0.5), pose="float", legs="float")
def s_day7(im, t, u):
    im.paste(dusk_bridge()); d = D(im); rect(d, 0, 1240, W, 1300, (90, 80, 110)); rect(d, 0, 1300, W, 1330, (60, 50, 80))
    for k in range(8): line(d, [(k * 150, 1270), (k * 150 + 70, 1270)], (240, 220, 160), 6)
    for x in (300, 780): rect(d, x - 20, 1300, x + 20, H, (70, 60, 90))
    bus(d, lerp(-200, 520, ease(u)), 1245, 0.5); title(im, [("DAY 7", 150, CREAM)], t - 0.05, 370)
def bridge_broken(d, t, gap=1.0):
    rect(d, 0, 1240, 430, 1300, (90, 80, 110)); rect(d, 0, 1300, 430, 1330, (60, 50, 80)); rect(d, 300 - 20, 1300, 300 + 20, H, (70, 60, 90))
    rect(d, 650 + 0, 1240, W, 1300, (90, 80, 110)); rect(d, 650, 1300, W, 1330, (60, 50, 80))
def s_collapse(im, t, u):
    im.paste(dusk_bridge()); d = D(im); k = max(0, t - 0.3)
    rect(d, 0, 1240, 430, 1330, (90, 80, 110)); rect(d, 650, 1240, W, 1330, (90, 80, 110)); rect(d, 280, 1300, 320, H, (70, 60, 90))
    a = math.radians(min(55, k * 90)); cx, cy = 430, 1240 + 500 * k * k
    poly(d, [(cx, cy), (cx + 225 * math.cos(a), cy + 225 * math.sin(a)), (cx + 225 * math.cos(a) - 90 * math.sin(a), cy + 225 * math.sin(a) + 90 * math.cos(a)), (cx - 90 * math.sin(a), cy + 90 * math.cos(a))], (150, 130, 170))
    for j in range(4): line(d, [(cx + 40 + j * 50 * math.cos(a), cy + j * 50 * math.sin(a) - 10), (cx + 40 + j * 50 * math.cos(a), cy + j * 50 * math.sin(a) - 80)], (220, 220, 230), 6)
    debris(im, k, 540, 1280, 26, 14, (110, 100, 130), 400, 300, 2200, (14, 40)); dust(im, k, 540, 1300, 12, 6, (180, 160, 190), 90, 400)
    cracks(im, 430, 1250, 1, 5, 200, 4, (20, 16, 30), 6); cracks(im, 650, 1250, 1, 5, 200, 9, (20, 16, 30), 6)
    pill(im, 540, 420, "BRIDGE COLLAPSE", 54, t - 0.3, (90, 16, 20), WHITE, (255, 120, 100))
def s_busslide(im, t, u):
    im.paste(dusk_bridge()); d = D(im); rect(d, 0, 1240, 640, 1330, (90, 80, 110)); rect(d, 380, 1300, 420, H, (70, 60, 90))
    slide = ease(u); bus(d, lerp(260, 470, slide), 1245, 0.8, lerp(0, 12, slide))
    debris(im, t % 1.0, 640, 1300, 10, 15, (110, 100, 130), 150, 50, 2200)
def s_wheels(im, t, u):  # low angle: front wheels hanging over the drop
    im.paste(grad((150, 70, 120), (26, 22, 52))); d = D(im); soft_light(im, 700, 400, 500, (255, 170, 110), 120); d = D(im)
    poly(d, [(-50, 1000), (600, 1000), (600, 1150), (-50, 1150)], (90, 80, 110)); cracks(im, 600, 1020, 1, 5, 300, 3, (20, 16, 30), 7)
    wob = 6 * math.sin(t * 9); bus(d, 230, 1000 + wob, 1.5, 12 + 1.5 * math.sin(t * 7))
    debris(im, t % 0.9, 640, 1150, 12, 16, (110, 100, 130), 150, 60, 2600, (10, 26))
    poly(d, [(0, H), (W, H), (W, 1650), (0, 1750)], (14, 12, 30))
def s_sprint(im, t, u):
    im.paste(dusk_bridge()); shade(im, (30, 10, 30), 60); d = D(im); rect(d, 0, 1240, W, 1330, (90, 80, 110))
    hlines(im, t, 18, (255, 220, 200), 3, -1, 140, 600, 1500)
    character(im, 540 + 40 * math.sin(t * 2), 1300, 0.95, t, "determined", (1, 0), (255, 140, 70), pose="run", legs="run", lean=60)
    dust(im, t % 0.5, 400, 1300, 6, 9, (180, 160, 190), 50, 260)
def s_shout(im, t, u):  # close-up: EVERYBODY HOLD ON!
    im.paste(grad((120, 30, 40), (30, 10, 30))); speedlines(im, t, 34, (255, 200, 170), 7, 540, 1050, 110, 420)
    big_head(im, 540 + 6 * math.sin(t * 50) * (t < 0.6), 1080, 330, t, "shout", (0, 0), ring=(255, 90, 60))
    bubble(im, 540, 470, "EVERYBODY HOLD ON!", 64, min(1, t / 0.15) if t > 0 else 0, (540, 680), (110, 20, 30), (255, 150, 130), WHITE, True)
def s_grab(im, t, u):
    im.paste(grad((150, 70, 120), (26, 22, 52))); d = D(im); poly(d, [(-50, 1350), (W + 50, 1350), (W + 50, H), (-50, H)], (90, 80, 110))
    pull = ease((t - 0.6) / 0.6)
    bp = bus(d, 820 - 40 * pull, 1300, 0.9, 6 - 4 * pull)
    ch = character(im, bp[0] - 250, 1700, 0.95, t, "strain", (1, 0), (255, 140, 70), arms=((-75, -95), (80, 95)), legs="stand", lean=-40 * pull)
    if t > 0.6: speedlines(im, t, 14, (255, 220, 180), 21, bp[0], bp[1], 90, 200); dust(im, t - 0.6, ch["hip"][0], 1700, 8, 22, (180, 160, 190), 70, 300)
def s_rollback(im, t, u):
    im.paste(dusk_bridge()); d = D(im); rect(d, 0, 1240, 700, 1330, (90, 80, 110)); rect(d, 380, 1300, 420, H, (70, 60, 90))
    k = eout(u * 1.4); bp = bus(d, lerp(760, 590, k), 1245, 0.7, lerp(12, 0, k))
    character(im, bp[0] - 120, 1250, 0.36, t, "strain", (1, 0), arms=((-75, -95), (80, 95)), lean=-30)
    hlines(im, t, 8, (255, 230, 200), 30, 1, 80, 1050, 1250)
    title(im, [("30 TONNES", 130, GOLD)], t - 0.6, 420)
def s_kids(im, t, u):
    im.paste(dusk_bridge()); d = D(im); rect(d, 0, 1240, W, 1330, (90, 80, 110)); soft_light(im, 540, 1100, 600, (255, 190, 120), 90)
    for k in range(6):
        x = 80 + k * 185; jump = abs(math.sin(t * 5 + k)) * 60 if k != 2 else 0
        if k == 2: continue
        character(im, x, 1620 - jump, 0.42, t, "smile", (0, -0.5), hood=[BLUEH, PURPH, (60, 130, 110), (200, 80, 120), (90, 110, 170)][k % 5], pose="cheer", legs="jump" if jump > 20 else "stand", ph=k, hair="pigtails" if k % 2 else None)
    character(im, 540, 1700, 0.72, t, "proud", (0, 0), pose="hands_hips")
    sparkles(im, t, 540, 900, 10, 420)
def s_day30(im, t, u):
    im.paste(city_night(5, moonxy=None)); d = D(im)
    for k, (x, y) in enumerate(((270, 820), (810, 820), (540, 1180))): tv(d, x, y, 400, 260, t, ["smile", "proud", "smile"][k])
    title(im, [("DAY 30", 150, CREAM)], t - 0.05, 370)
def s_world(im, t, u):
    im.paste(city_night(5, moonxy=None)); d = D(im); soft_light(im, 540, 800, 500, (255, 220, 160), 120)
    character(im, 540, 1300, 0.6, t, "smile", (0, 0), pose="wave", ring=(255, 200, 90))
    rr = random.Random(4)
    for k in range(14):
        x = 40 + k * 78; y = 1720 + (k % 3) * 40; character(im, x, y + 200, 0.42, t, "smile", (0, -0.6), hood=rr.choice([BLUEH, PURPH, GREYH]), pose="phone" if k % 2 else "cheer", ph=k, bob=True)
        if (int(t * 8) + k) % 5 == 0: burst(im, x + 40, y - 120, 0.1, 60, (255, 255, 255), 8, k)
    pill(im, 540, 360, "WORLD FAMOUS", 58, t - 0.2)
def s_ship(im, t, u):
    im.paste(grad((20, 24, 40), (40, 50, 70))); d = D(im); clouds(d, 250, 3, (50, 56, 80, 255), 7, 1.6, t, 30)
    if (t % 1.7) < 0.12: shade(im, (230, 230, 255), 110); d = D(im); line(d, [(780, 0), (720, 200), (800, 330), (740, 520)], (240, 240, 255), 8)
    for k in range(5): line(d, [(-50, 1350 + k * 90 + 20 * math.sin(t * 3 + k)), (W + 50, 1330 + k * 90 + 20 * math.cos(t * 3 + k))], (60, 90, 140), 50)
    rect(d, -50, 1400, W + 50, H, (30, 50, 90))
    lift = 300 * ease(u); fy = 1500 - lift * 0.3; sc = 0.75; hy = fy - 560 * sc + 40 * sc - 203 * sc + 12
    poly(d, [(120, hy - 200), (960, hy - 200), (880, hy), (200, hy)], (180, 40, 40)); poly(d, [(120, hy - 200), (960, hy - 200), (950, hy - 160), (130, hy - 160)], (30, 30, 40))
    rect(d, 560, hy - 420, 820, hy - 200, (235, 235, 245), 6); rect(d, 600, hy - 500, 680, hy - 420, (60, 60, 70))
    for k in range(4): rect(d, 580 + k * 60, hy - 380, 620 + k * 60, hy - 340, (120, 180, 230))
    character(im, 540, fy, sc, t, "strain", (0, -1), (255, 140, 70), pose="lift", legs="float", bob=False)
    d = D(im)
    rain(im, t, 90, 3, (180, 200, 255), 110, 0.3)
    for j in range(8): circ(d, 200 + j * 90, hy + 30 + ((t * 600 + j * 77) % 300), 10, (150, 190, 255, 200))
def s_dam(im, t, u):
    im.paste(grad((30, 40, 80), (20, 24, 50))); d = D(im); stars(d, 40, 30, t, 0.25)
    poly(d, [(60, 300), (1020, 300), (1080, 1500), (0, 1500)], (130, 130, 150)); rect(d, 0, 260, W, 300, (90, 140, 200))
    for k in range(5): line(d, [(80 + k * 230, 320), (60 + k * 250, 1490)], (110, 110, 130), 6)
    cracks(im, 540, 900, 1, 9, 900, 17, (40, 40, 50), 9)
    rr = random.Random(5)
    for k in range(6):
        sx, sy = rr.uniform(200, 880), rr.uniform(600, 1200)
        for j in range(5): circ(d, sx + (j * 30 + t * 300) % 150 * (1 if k % 2 else -1), sy + ((j * 30 + t * 300) % 150) ** 1.2 * 0.5, 14, (150, 200, 255, 200))
    ch = character(im, 540, 1780, 0.9, t, "strain", (0, -0.4), (255, 140, 70), arms=((120, 160), (120, 160)), legs="stand")
    rect(d, 0, 1500, W, H, (40, 50, 80))
def s_costume(im, t, u):
    im.paste(city_night(11)); d = D(im); soft_light(im, 540, 1300, 600, (255, 170, 90), 90)
    for k in range(5):
        x = 120 + k * 210; character(im, x, 1700 - (k % 2) * 30, 0.5, t, "proud", (0, -0.3), pose="flex", ph=k, hair="pigtails" if k in (1, 3) else None, blinkoff=k * 0.7)
    for k in range(3): circ(d, 200 + k * 340, 1760, 40, (240, 130, 40)); circ(d, 200 + k * 340, 1720, 8, (60, 120, 60))
    pill(im, 540, 380, "EVERYONE WANTS TO BE YOU", 50, t - 0.2)
def s_lab(im, t, u):
    im.paste(lab()); d = D(im)
    character(im, 280, 1650, 0.72, t, "worried", (1, -0.2), coat=True, pose="hold", ph=1)
    character(im, 800, 1650, 0.72, t, "worried", (-1, 0), coat=True, arms=((14, 6), (-70, -95)), ph=2, hair="bun")
    rect(d, 470, 1150, 610, 1180, (200, 220, 240), 6)
    for k in range(3): rect(d, 488 + k * 40, 1040, 512 + k * 40, 1160, (230, 235, 245), 10); rect(d, 488 + k * 40, 1100, 512 + k * 40, 1160, (200, 30, 40), 10)
    pill(im, 540, 380, "BLOOD TEST", 54, t - 0.2, (14, 40, 70), WHITE, CYAN)
def s_graph(im, t, u):  # monitor: strength line
    im.paste(lab()); shade(im, (0, 0, 0), 80); d = D(im); rect(d, 90, 400, 990, 1300, (10, 20, 36), 20, CYAN, 6)
    for k in range(6): line(d, [(140, 500 + k * 140), (940, 500 + k * 140)], (40, 80, 110), 3)
    n = int(40 * min(1, u * 1.2)); pts = [(140 + i * 20, 1150 - i * 4 - 10 * math.sin(i)) for i in range(n + 1)]
    if len(pts) > 1: glow(im, lambda dd: dd.line([(P(x), P(y)) for x, y in pts], fill=CYAN, width=P(10)), 8)
    d = D(im); d.text((P(170), P(450)), "STRENGTH", font=font(48), fill=CYAN, anchor="lm")
def s_growing(im, t, u):
    im.paste(lab()); shade(im, (60, 0, 0), 100 if int(t * 4) % 2 else 40); d = D(im); rect(d, 90, 400, 990, 1300, (30, 10, 16), 20, RED, 6)
    pts = [(140 + i * 20, 1150 - i * 4) for i in range(31)]; k = min(1, t / 0.6)
    for i in range(1, 9): pts.append((740 + i * 25 * k, 1030 - (i ** 2.2) * 12 * k))
    glow(im, lambda dd: dd.line([(P(x), P(max(420, y))) for x, y in pts], fill=RED, width=P(12)), 10)
def s_x10(im, t, u):
    im.paste(grad((50, 10, 20), (14, 6, 30))); speedlines(im, t, 30, (255, 120, 90), 9, 540, 960, 90, 350)
    vals = ["1,000,000x", "10,000,000x", "100,000,000x", "1,000,000,000x"]; i = min(3, int(t / 0.55))
    title(im, [(vals[i], [150, 130, 112, 98][i], GOLD)], (t % 0.55) + 0.2, 760); title(im, [("x10 EVERY DAY", 100, (255, 120, 100))], t - 0.6, 1100)
    pill(im, 540, 1260, f"DAY {31 + i}", 50, 1)
def s_today(im, t, u):
    im.paste(kitchen()); d = D(im); table(d, 1420, 120, 960)
    ch = character(im, 540, 1640, 0.85, t, "worried", (0.2, 0.6), pose="cup", legs="sit")
    hx, hy = ch["hands"][1]; rect(d, hx - 40, hy - 100, hx + 40, hy - 10, (230, 230, 245), 12); line(d, [(hx + 40, hy - 80), (hx + 70, hy - 60), (hx + 40, hy - 30)], (230, 230, 245), 10)
    pill(im, 540, 380, "TODAY: CAREFUL", 56, t - 0.1, (14, 40, 70), WHITE, CYAN)
def s_handshake(im, t, u):
    im.paste(grad((40, 36, 80), (20, 18, 44))); d = D(im); k = t - 0.7
    for sg, col in ((-1, BLUEH), (1, HOOD)): line(d, [(540 + sg * 700, 1250), (540 + sg * 170, 1010)], col, 200); line(d, [(540 + sg * 230, 1035), (540 + sg * 175, 1012)], tuple(c - 40 for c in col), 210)
    d.rounded_rectangle([P(330), P(930), P(560), P(1080)], radius=P(60), fill=(40, 40, 52))
    d.rounded_rectangle([P(520), P(910), P(750), P(1060)], radius=P(60), fill=HEAD)
    for k in range(4): line(d, [(420 + k * 30, 905), (420 + k * 30, 945)], HEAD, 26); rect(d, 590 + k * 34, 1040, 614 + k * 34, 1100, HEAD, 12)
    line(d, [(690, 920), (760, 870)], HEAD, 34)
    if k > 0: burst(im, 540, 960, k, 380, (255, 120, 100)); ring_wave(im, 540, 990, k, 420, (255, 120, 100), 10, 0.6, 1.0)
    pill(im, 540, 380, "TOMORROW", 64, t - 0.1, (90, 16, 20), WHITE, (255, 120, 100))
def s_footstep(im, t, u):
    im.paste(city_night(8)); d = D(im); k = t - 0.5
    rect(d, 0, 1500, W, H, (40, 40, 60)); [rect(d, x, 1680, x + 90, 1700, (230, 220, 150)) for x in range(0, W, 180)]
    if k > 0:
        poly(d, [(560, 1500), (600, 1500), (540 + 60 * eout(k * 2), H), (480 - 60 * eout(k * 2), H)], (6, 6, 12)); cracks(im, 560, 1520, 1, 8, 600, 3, (6, 6, 12), 10)
        debris(im, k, 560, 1500, 20, 5, (60, 60, 80), 700, 900)
    ch = character(im, 560, 1500, 0.8, t, "worried", (0, 1), pose="palms", legs="walk" if k < 0 else "stand", ph=0)
    pill(im, 540, 380, "NEXT WEEK", 64, t - 0.1, (90, 16, 20), WHITE, (255, 120, 100))
def s_heartbeat(im, t, u):
    im.paste(city_night(14)); d = D(im); beat = (t % 0.8); sh = 14 * max(0, 1 - beat * 4)
    heart = [(540, 1080), (430, 960), (430, 880), (480, 830), (540, 870), (600, 830), (650, 880), (650, 960)]
    sc = 1 + 0.25 * max(0, 1 - beat * 5); glow(im, lambda dd: dd.polygon([(P(540 + (x - 540) * sc), P(950 + (y - 950) * sc)) for x, y in heart], fill=(255, 70, 70)), 16, 2)
    ring_wave(im, 540, 950, beat, 900, (255, 90, 80), 12, 0.7, 1.0)
    pill(im, 540, 380, "NEXT MONTH", 64, t - 0.1, (90, 16, 20), WHITE, (255, 120, 100))
    return sh
def s_home(im, t, u):
    im.paste(city_night(17, ground=1550)); d = D(im)
    poly(d, [(250, 900), (540, 640), (830, 900)], (60, 40, 60)); rect(d, 290, 900, 790, 1550, (100, 70, 80))
    for x in (350, 610): rect(d, x, 980, x + 120, 1100, (255, 210, 130), 6)
    rect(d, 490, 1250, 590, 1550, (60, 40, 40), 6); soft_light(im, 540, 1100, 400, (255, 200, 120), 90)
    character(im, lerp(900, 680, ease(u)), 1700, 0.5, t, "sad", (-1, 0), pose="walk", legs="walk")
def s_sister(im, t, u):
    im.paste(home_hall()); d = D(im); x = lerp(150, 520, ease(u))
    character(im, x, 1640, 0.62, t, "smile", (1, 0), hood=PURPH, hair="pigtails", pose="hug", legs="run", lean=20)
    title(im, [("HUG!", 120, (255, 180, 220))], t - 0.6, 380)
def s_stepback(im, t, u):
    im.paste(home_hall()); d = D(im); b = ease((t - 0.8) / 0.5)
    character(im, 330, 1640, 0.55, t, "smile" if b < 0.5 else "sad", (1, 0), hood=PURPH, hair="pigtails", pose="hug" if b < 0.5 else "stand")
    character(im, 760 + 80 * b, 1660, 0.78, t, "worried", (-1, 0), pose="palms", legs="stepback" if b > 0 else "stand")
def s_sadclose(im, t, u):
    im.paste(home_hall()); shade(im, (20, 10, 40), 100); big_head(im, 540, 960, 330, t, "sad", (-0.5, 0.4))
def s_cure(im, t, u):
    im.paste(kitchen()); shade(im, (0, 0, 30), 130); d = D(im); table(d, 1420, 140, 940)
    rect(d, 400, 1340, 680, 1420, (40, 50, 70), 10); glow(im, lambda dd: dd.rounded_rectangle([P(470), P(1310), P(610), P(1350)], radius=P(14), fill=CYAN), 18, 2)
    character(im, 230, 1640, 0.7, t, "calm", (1, 0), coat=True, pose="point", ph=1)
    character(im, 860, 1640, 0.7, t, "calm", (-1, 0), coat=True, pose="hold", ph=2, hair="bun")
    title(im, [("THE CURE", 120, CYAN)], t - 0.15, 380)
def s_syringe(im, t, u):
    im.paste(grad((10, 20, 40), (4, 10, 24))); soft_light(im, 540, 960, 600, (90, 220, 255), 120); d = D(im)
    a = -0.5; cx, cy = 540, 960
    def R(x, y): return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))
    poly(d, [R(-380, -70), R(220, -70), R(220, 70), R(-380, 70)], (220, 235, 245, 200)); poly(d, [R(-300, -55), R(200, -55), R(200, 55), R(-300, 55)], (90, 220, 255, 220))
    poly(d, [R(-470, -20), R(-380, -20), R(-380, 20), R(-470, 20)], (200, 210, 220)); poly(d, [R(-500, -90), R(-470, -90), R(-470, 90), R(-500, 90)], (200, 210, 220))
    poly(d, [R(220, -8), R(520, -2), R(520, 2), R(220, 8)], (230, 230, 240))
    title(im, [("NORMAL", 110, CREAM), ("FOREVER", 130, CYAN)], t - 0.3, 330)
def grey_memory(im):
    g = im.convert("L").convert("RGBA"); im.paste(Image.blend(g, im, 0.25)); shade(im, (20, 20, 30), 90)
def s_noflying(im, t, u):
    im.paste(above_clouds()); character(im, 540, 1200, 0.7, t, "smile", (0, 0.3), pose="fly", legs="float"); grey_memory(im)
    title(im, [("NO MORE", 90, CREAM), ("FLYING", 140, (200, 200, 210))], 0.5, 420); line(D(im), [(250, 560), (830, 400)], (255, 80, 70), 18)
def s_nosaving(im, t, u):
    im.paste(dusk_bridge()); d = D(im); rect(d, 0, 1240, 640, 1330, (90, 80, 110)); bus(d, 300, 1245, 0.62, 10); grey_memory(im)
    title(im, [("NO MORE", 90, CREAM), ("SAVING", 140, (200, 200, 210))], 0.5, 420); line(D(im), [(160, 560), (920, 410)], (255, 80, 70), 18)
def s_hug(im, t, u):
    im.paste(home_hall()); soft_light(im, 540, 1100, 650, (255, 190, 130), 160); d = D(im)
    character(im, 610, 1660, 0.8, t, "smile", (-1, 0.2), pose="hug", blinkoff=0.5)
    character(im, 450, 1660, 0.56, t, "smile", (1, -0.4), hood=PURPH, hair="pigtails", pose="hug")
    sparkles(im, t, 540, 1050, 10, 380, (255, 210, 180))
def s_leave(im, t, u):
    im.paste(space(9, (540, 2300, 900))); y = lerp(1650, 1150, ease(u))
    character(im, 540, y, 0.7, t, "determined", (0, -1), None, pose="fly", legs="float", suit=True)
    glow(im, lambda dd: dd.polygon([(P(500), P(y + 20)), (P(580), P(y + 20)), (P(540), P(y + 420))], fill=(255, 190, 120, 170)), 24)
    title(im, [("LEAVE EARTH?", 110, CREAM)], t - 0.1, 380)
def s_space(im, t, u):
    im.paste(space(12)); character(im, 540 + 40 * math.sin(t * 0.8), 1250, 0.6, t, "calm", (0.4, 0.2), pose="float", legs="float", bob=False, suit=True)
    pill(im, 540, 380, "NOTHING TO BREAK", 56, t - 0.2)
def moon_set(im):
    im.paste(space(15, (760, 520, 260))); d = D(im); d.ellipse([P(-700), P(1350), P(W + 700), P(3800)], fill=(150, 150, 170))
    for x, y, r in ((200, 1500, 50), (800, 1600, 70), (520, 1800, 40)): d.ellipse([P(x - r), P(y - r * 0.4), P(x + r), P(y + r * 0.4)], fill=(120, 120, 140))
def s_watch(im, t, u):
    moon_set(im); character(im, 420, 1500, 0.62, t, "sad", (1, -0.8), pose="sit", legs="sit", suit=True)
def s_alone(im, t, u):
    def b():
        im = grad((4, 6, 20), (18, 14, 50)); moon_set(im); return im
    im.paste(bg("alone", b)); character(im, 540, 1450, 0.2, t, "sad", (1, -1), pose="sit", legs="sit", suit=True)
    title(im, [("ALONE.", 150, CREAM)], t - 0.15, 960)
def s_needle(im, t, u):
    im.paste(grad((10, 20, 40), (4, 10, 24))); d = D(im); soft_light(im, 540, 900, 300, (90, 220, 255), 120); d = D(im)
    poly(d, [(540 - 70, -50), (540 + 70, -50), (540 + 70, 700), (540 - 70, 700)], (220, 235, 245)); poly(d, [(540 - 55, 0), (540 + 55, 0), (540 + 55, 680), (540 - 55, 680)], (90, 220, 255))
    poly(d, [(533, 700), (547, 700), (541, 1080), (539, 1080)], (230, 230, 240))
    dy = 1110 + 40 * ease((t % 1.2) / 1.2); circ(d, 540, dy, 16, CYAN); glow(im, lambda dd: dd.ellipse([P(524), P(dy - 16), P(556), P(dy + 16)], fill=CYAN), 10)
def s_count(im, t, u):
    T = SHOTS[[s[1] for s in SHOTS].index(s_count)][0] + t; cur = "10"
    for num, w in (("10", "ten"), ("9", "nine"), ("8", "eight"), ("3", "three"), ("2", "two")):
        if wt(w, -1) - 0.1 <= T: cur = num
    im.paste(grad((40, 8, 16), (8, 4, 16))); beat = T % 0.5; big_head(im, 540, 1130, 210, t, "worried", (0.6, -0.6))
    title(im, [(cur, 340, (255, 90, 70))], 0.3 + beat, 560)
def s_choice(im, t, u):
    im.paste(grad((14, 16, 46), (40, 26, 72))); d = D(im)
    rect(d, 40, 520, 525, 1330, (14, 50, 80), 30, CYAN, 6); rect(d, 555, 520, 1040, 1330, (90, 34, 20), 30, (255, 150, 90), 6)
    poly(d, [(170, 980), (330, 820), (350, 840), (190, 1000)], (220, 235, 245)); poly(d, [(185, 975), (320, 840), (330, 850), (195, 985)], CYAN); line(d, [(340, 830), (400, 770)], (230, 230, 240), 6)
    d.text((P(282), P(640)), "TAKE THE", font=font(60), fill=CREAM, anchor="mm"); d.text((P(282), P(1200)), "CURE", font=font(110), fill=CYAN, anchor="mm")
    character(im, 797, 1120, 0.42, t, "proud", (0, -0.4), (255, 140, 70), pose="flex")
    d = D(im); d.text((P(797), P(640)), "KEEP THE", font=font(60), fill=CREAM, anchor="mm"); d.text((P(797), P(1200)), "POWER", font=font(100), fill=GOLD, anchor="mm")
    title(im, [("WHAT WOULD", 100, CREAM), ("YOU DO?", 120, GOLD)], t - 0.3, 300)
    pill(im, 540, 1640, "COMMENT BELOW", 58, t - 1.0, (20, 28, 64), WHITE)
# ================================================================== shot list: (phrase, fn, move, amt, point, extra)
S = [
    ("what if you woke", s_hook, "pull", 0.1, (540, 900), {"shake": 3}),
    ("not twice", s_not2, "push", 0.1, (540, 1000), {}),
    ("not a hundred", s_not100, "pull", 0.1, (540, 900), {}),
    ("a million#1", s_million, "crash", 0.14, (540, 960), {"shake": 10}),
    ("day one", s_day1, "pan_r", 0.06, (540, 1100), {}),
    ("your alarm", s_alarm, "push", 0.1, (540, 1000), {"shake": 4}),
    ("you tap it", s_tap, "tilt_down", 0.06, (540, 1100), {"hit": "and your hand", "shake": 14}),
    ("you grab the door", s_door, "pull", 0.08, (560, 1000), {"hit": "the whole door"}),
    ("breakfast is worse", s_kitchen, "pan_l", 0.06, (540, 1250), {}),
    ("the spoon folds", s_spoon, "push", 0.12, (560, 1050), {}),
    ("the bowl explodes", s_bowl, "crash", 0.1, (540, 1200), {"hit": "explodes", "shake": 14}),
    ("your mum just", s_mum, "push", 0.06, (540, 900), {}),
    ("so you practise", s_practise, "pan_r", 0.06, (540, 1250), {}),
    ("you crack forty", s_crack, "pull", 0.08, (540, 1100), {}),
    ("the forty-second", s_egg42, "push", 0.14, (540, 980), {}),
    ("you've never been", s_proud, "tilt_up", 0.06, (540, 1000), {"zo": (540, 1200)}),
    ("day three", s_day3, "pan_r", 0.06, (540, 1200), {"zi": True}),
    ("bend your knees", s_crouch, "tilt_up", 0.04, (540, 1300), {"hit": "jump", "shake": 10}),
    ("the ground cracks", s_ground, "crash", 0.1, (540, 1200), {"shake": 16}),
    ("two seconds later", s_town, "drift", 0.04, (540, 960), {}),
    ("for a moment", s_curve, "pull", 0.1, (540, 900), {}),
    ("the wind", s_wind, "push", 0.06, (540, 980), {}),
    ("and the curve", s_earth_curve, "pull", 0.14, (540, 1000), {}),
    ("day seven", s_day7, "pan_l", 0.06, (540, 1200), {}),
    ("a bridge gives", s_collapse, "push", 0.1, (540, 1250), {"shake": 12}),
    ("a school bus", s_busslide, "pan_r", 0.08, (500, 1200), {}),
    ("its front wheels", s_wheels, "tilt_down", 0.08, (540, 1100), {"shake": 3, "dutch": 4}),
    ("you sprint", s_sprint, "crash", 0.1, (540, 1050), {"shake": 6}),
    ("everybody hold on", s_shout, "push", 0.08, (540, 1000), {"shake": 6}),
    ("you grab the back", s_grab, "pull", 0.06, (500, 1200), {"shake": 5, "dutch": -3}),
    ("thirty tonnes", s_rollback, "pan_l", 0.08, (420, 1200), {}),
    ("forty kids", s_kids, "push", 0.06, (540, 1300), {"zo": (540, 1100)}),
    ("day thirty", s_day30, "pull", 0.08, (540, 900), {"zi": True}),
    ("the world knows", s_world, "pan_r", 0.06, (540, 1300), {}),
    ("you lift a sinking", s_ship, "tilt_up", 0.06, (540, 1000), {"shake": 6}),
    ("you hold a cracking", s_dam, "push", 0.08, (540, 1200), {"shake": 7}),
    ("kids dress up", s_costume, "pan_l", 0.06, (540, 1500), {"zo": (540, 1100)}),
    ("but then the scientists", s_lab, "push", 0.1, (540, 1200), {"zi": True}),
    ("your strength isn't", s_graph, "pan_r", 0.06, (540, 850), {}),
    ("it's growing", s_growing, "crash", 0.1, (700, 800), {"shake": 8}),
    ("ten times stronger", s_x10, "push", 0.1, (540, 900), {"shake": 6}),
    ("today you're careful", s_today, "pull", 0.08, (540, 1200), {}),
    ("tomorrow a handshake", s_handshake, "push", 0.12, (540, 990), {"shake": 6}),
    ("next week one", s_footstep, "tilt_down", 0.06, (540, 1300), {"shake": 10}),
    ("next month", s_heartbeat, "pull", 0.08, (540, 1000), {"beat": True}),
    ("you go home", s_home, "pan_l", 0.06, (540, 1200), {}),
    ("your little sister", s_sister, "pan_r", 0.06, (500, 1250), {}),
    ("and for the first", s_stepback, "pull", 0.06, (540, 1300), {}),
    ("you step back", s_sadclose, "push", 0.08, (540, 950), {}),
    ("that night the", s_cure, "tilt_down", 0.06, (540, 1300), {"zo": (540, 1330)}),
    ("one injection", s_syringe, "pan_r", 0.06, (540, 960), {"zi": True}),
    ("no more flying", s_noflying, "pull", 0.06, (540, 1000), {}),
    ("no more saving", s_nosaving, "pan_l", 0.06, (540, 1100), {}),
    ("but you could hug", s_hug, "push", 0.08, (540, 1250), {}),
    ("or you could leave", s_leave, "tilt_up", 0.06, (540, 1000), {}),
    ("live out in space", s_space, "drift", 0.06, (540, 1100), {}),
    ("and keep watching", s_watch, "pan_r", 0.06, (540, 1100), {}),
    ("alone", s_alone, "pull", 0.16, (540, 1300), {}),
    ("the needle is", s_needle, "push", 0.1, (540, 960), {}),
    ("ten nine", s_count, "crash", 0.08, (540, 960), {"shake": 3}),
    ("would you take", s_choice, "pull", 0.05, (540, 960), {}),
]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
GROUPS = make_groups(WORDS)
def frame(T, subs=True):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; dur = max(0.1, nxt - st[0]); u = t / dur; ex = st[5]
    im = Image.new("RGBA", (W * K, H * K)); r = st[1](im, t, u)
    shake = ex.get("shake", 0)
    if "hit" in ex:
        h = wt(ex["hit"]) - st[0]; shake = ex.get("shake", 6) * max(0, 1 - (t - h) / 0.5) if t >= h else 0
    elif shake: shake = shake * max(0.25, 1 - t / 0.6)
    if isinstance(r, (int, float)) and r: shake = r
    vignette(im, 130)
    o = camera(im, u, st[2], st[3], st[4], shake, T, ex.get("dutch", 0))
    if "zo" in ex and dur - t < 0.22: o = zoom_through(o, 1 - (dur - t) / 0.22, ex["zo"], True)
    if ex.get("zi") and t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    if subs: subtitle(o, T, WORDS, GROUPS, cut=st[0])
    if T < 0.12 and False: pass
    return o.convert("RGB")
def cuts():
    """For the sound mix: shot start times, plus impact times."""
    hits = [wt(s[5]["hit"]) for s in SHOTS if "hit" in s[5]]
    return [s[0] for s in SHOTS[1:]], hits
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        from PIL import ImageFont
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.8):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); dd = ImageDraw.Draw(tl)
                dd.rectangle([0, 0, 110, 22], fill=(0, 0, 0)); dd.text((4, 3), f"{i} {T:.1f}s", fill=(255, 255, 0)); tiles.append(tl)
        cols = 10; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]
        sh.save(f"{JOB}/review.png"); print(len(SHOTS), "shots", END)
    elif sys.argv[1] == "one":
        for T in sys.argv[2:]: frame(float(T)).save(f"{JOB}/f_{T}.png")
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
