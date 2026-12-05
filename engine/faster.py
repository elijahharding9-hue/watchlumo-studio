"""What if you were a million times faster? Stickadox look (sx.py). Job 2026-12-05-2140. Copy of strong.py's structure."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import *
JOB = os.environ.get("SXJOB", "/home/claude/2026-12-05-2140")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(phrase, n=0): return at(phrase, n) + 0.08
END = WORDS[-1][2] + 2.0
BGC = {}
def bg(key, fn):
    if key not in BGC: BGC[key] = fn()
    return BGC[key].copy()
ORANGE = (255, 140, 70)
# ================================================================== sets
NIGHT = ((10, 14, 42), (58, 40, 92))
def city_night(seed=2, ground=1500, moonxy=(830, 260)):
    def b():
        im = grad(*NIGHT); d = D(im); stars(d, 90, seed, 0)
        if moonxy: moon(im, *moonxy); d = D(im)
        skyline(d, ground - 40, seed + 3, (34, 36, 80), (255, 200, 120), 300, 700, 0.25); skyline(d, ground, seed + 7, (20, 22, 52), (255, 215, 130), 200, 520, 0.35)
        rect(d, 0, ground, W, H, (22, 22, 40)); rect(d, 0, ground + 90, W, ground + 100, (60, 60, 90))
        return im
    return bg(("city", seed, ground, moonxy), b)
def bedroom():
    def b():
        im = grad((52, 44, 92), (36, 30, 66)); d = D(im)
        rect(d, 560, 300, 980, 860, (30, 26, 60), 16); im2 = grad((120, 150, 210), (70, 80, 150)).crop((P(560), P(300), P(980), P(860)))
        im.alpha_composite(im2.resize((P(390), P(530))), (P(575), P(315)))
        d = D(im); line(d, [(770, 315), (770, 845)], (30, 26, 60), 12); line(d, [(575, 580), (965, 580)], (30, 26, 60), 12)
        rr = random.Random(3)
        for k in range(40): x, y = rr.uniform(585, 960), rr.uniform(325, 835); line(d, [(x, y), (x - 3, y + 16)], (200, 220, 255), 4)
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
def classroom():
    def b():
        im = grad((70, 80, 120), (50, 56, 96)); d = D(im)
        rect(d, 110, 330, 970, 820, (90, 60, 40), 14); rect(d, 130, 350, 950, 800, (40, 80, 66), 8)
        for k, (x, y, w) in enumerate(((190, 430, 300), (190, 500, 420), (190, 570, 250), (560, 430, 300))): line(d, [(x, y), (x + w, y)], (220, 235, 225, 200), 8)
        d.text((P(700), P(640)), "2+2=4", font=font(70), fill=(230, 240, 230))
        circ(d, 900, 230, 60, (240, 240, 250)); circ(d, 900, 230, 50, (255, 255, 255)); line(d, [(900, 230), (900, 195)], HEAD, 6); line(d, [(900, 230), (925, 240)], HEAD, 6)
        rect(d, 0, 1300, W, H, (90, 70, 66)); soft_light(im, 540, 500, 500, (255, 230, 180), 60)
        return im
    return bg("class", b)
def lab():
    def b():
        im = grad((16, 28, 52), (24, 46, 70)); d = D(im)
        for k in range(3): rect(d, 80 + k * 320, 260, 340 + k * 320, 520, (12, 22, 40), 12, (80, 200, 255), 4)
        for k in range(3):
            for j in range(5): rect(d, 110 + k * 320, 300 + j * 40, 110 + k * 320 + 60 + (j * 37 + k * 50) % 150, 318 + j * 40, (80, 200, 255, 160), 4)
        rect(d, 0, 1350, W, H, (14, 22, 40)); rect(d, 0, 1350, W, 1365, (60, 160, 220))
        return im
    return bg("lab", b)
def space(seed=4):
    def b():
        im = grad((4, 6, 20), (18, 14, 50)); d = D(im); stars(d, 220, seed, 0, 1.0)
        for k in range(3): soft_light(im, [200, 850, 500][k], [400, 1200, 800][k], 420, [(120, 60, 180), (40, 90, 180), (160, 60, 120)][k], 60)
        return im
    return bg(("space", seed), b)
def earth_ball(im, x, y, r, rot=0.0):
    soft_light(im, x, y, r * 1.3, (90, 170, 255), 150); d = D(im); circ(d, x, y, r, (30, 80, 170)); rr = random.Random(5)
    for k in range(10):
        a0, rad = rr.uniform(0, 6.28), rr.uniform(0.1, 0.75); cx, cy = x + math.cos(a0 + rot) * rad * r, y + math.sin(a0 * 1.3) * rad * r * 0.8
        if (cx - x) ** 2 + (cy - y) ** 2 < (r * 0.8) ** 2: circ(d, cx, cy, r * rr.uniform(0.1, 0.22), (60, 140, 90))
    d.chord([P(x - r), P(y - r), P(x + r), P(y + r)], 300, 120, fill=(0, 0, 20, 55))
def home_hall():
    def b():
        im = grad((70, 52, 80), (40, 30, 56)); d = D(im)
        for k in range(3): rect(d, 140 + k * 300, 380, 300 + k * 300, 600, (110, 80, 100), 8, (190, 150, 120), 6)
        soft_light(im, 540, 260, 420, (255, 200, 140), 120); d = D(im); circ(d, 540, 250, 40, (255, 230, 170))
        rect(d, 0, 1480, W, H, (90, 62, 64)); rect(d, 0, 1480, W, 1500, (120, 84, 80))
        return im
    return bg("hall", b)
def icy_street():
    def b():
        im = city_night(8, 1350); d = D(im)
        rect(d, 0, 1350, W, H, (40, 44, 70)); rect(d, 0, 1350, W, 1420, (110, 110, 140))
        for x in range(0, W, 200): rect(d, x, 1640, x + 100, 1656, (230, 220, 150))
        for k in range(6): d.ellipse([P(80 + k * 170), P(1500 + (k % 2) * 160), P(220 + k * 170), P(1530 + (k % 2) * 160)], fill=(170, 210, 255, 90))
        return im
    return bg("icy", b)
def ocean():
    def b():
        im = grad((40, 40, 100), (255, 140, 110), (160, 80, 130)); d = D(im); stars(d, 30, 19, 0, 0.3)
        soft_light(im, 540, 1150, 600, (255, 180, 120), 140); d = D(im); circ(d, 540, 1150, 90, (255, 215, 170))
        rect(d, 0, 1150, W, H, (40, 70, 130))
        for k in range(9): line(d, [(-20, 1190 + k * 70), (W + 20, 1180 + k * 70)], (70, 110, 170), 8)
        return im
    return bg("ocean", b)
def beach():
    def b():
        im = ocean(); d = D(im); poly(d, [(0, 1500), (W, 1420), (W, H), (0, H)], (230, 200, 150)); line(d, [(0, 1500), (W, 1420)], (250, 245, 230), 14)
        return im
    return bg("beach", b)
# ================================================================== props
def pov_arm(d, sx, sy, hx, hy, w=150, fist=95, col=HOOD):
    L = math.hypot(hx - sx, hy - sy); ux, uy = (hx - sx) / L, (hy - sy) / L; nx, ny = -uy, ux
    cx, cy = hx - ux * fist * 1.1, hy - uy * fist * 1.1
    line(d, [(sx, sy), (cx, cy)], col, w); line(d, [(cx - ux * w * 0.35, cy - uy * w * 0.35), (cx, cy)], tuple(max(0, c - 45) for c in col), w * 1.05)
    d.ellipse([P(hx - fist * 0.95), P(hy - fist * 0.95), P(hx + fist * 0.95), P(hy + fist * 0.95)], fill=HEAD)
    for k in range(4):
        o = (k - 1.5) * fist * 0.42; bx, by = hx + nx * o + ux * fist * 0.5, hy + ny * o + uy * fist * 0.5
        line(d, [(bx, by), (bx + ux * fist * 0.75, by + uy * fist * 0.75)], HEAD, fist * 0.36)
    tx, ty = hx + nx * fist * 0.95, hy + ny * fist * 0.95; line(d, [(hx + nx * fist * 0.5, hy + ny * fist * 0.5), (tx + ux * fist * 0.3, ty + uy * fist * 0.3)], HEAD, fist * 0.38)
def toaster(d, x, y, s=1.0, up=0.0):
    for k in (-1, 1):
        ty = y - 150 * s - up * 260 * s; rect(d, x + k * 70 * s - 50 * s, ty, x + k * 70 * s + 50 * s, ty + 140 * s, (215, 160, 90), 26 * s); rect(d, x + k * 70 * s - 40 * s, ty + 10 * s, x + k * 70 * s + 40 * s, ty + 130 * s, (240, 200, 130), 20 * s)
    rect(d, x - 170 * s, y - 170 * s, x + 170 * s, y + 60 * s, (200, 205, 220), 40 * s); rect(d, x - 170 * s, y - 40 * s, x + 170 * s, y + 60 * s, (170, 175, 195), 30 * s)
    for k in (-1, 1): rect(d, x + k * 70 * s - 55 * s, y - 182 * s, x + k * 70 * s + 55 * s, y - 160 * s, (40, 40, 50), 8 * s)
    rect(d, x + 170 * s, y - 120 * s, x + 200 * s, y - 60 * s, (60, 60, 70), 8 * s)
def car(d, x, y, s=1.0, col=(220, 60, 60), face=1):
    poly(d, [(x - 260 * s, y - 60 * s), (x + 260 * s, y - 60 * s), (x + 280 * s, y - 150 * s), (x + 150 * s * face, y - 165 * s), (x + 80 * s * face, y - 260 * s), (x - 150 * s * face, y - 260 * s), (x - 230 * s * face, y - 165 * s), (x - 280 * s, y - 150 * s)], col)
    poly(d, [(x + 60 * s * face, y - 245 * s), (x + 130 * s * face, y - 170 * s), (x - 10 * s * face, y - 170 * s), (x - 10 * s * face, y - 245 * s)], (160, 210, 250))
    poly(d, [(x - 30 * s * face, y - 245 * s), (x - 30 * s * face, y - 170 * s), (x - 200 * s * face, y - 170 * s), (x - 140 * s * face, y - 245 * s)], (160, 210, 250))
    for wx in (-160, 160): circ(d, x + wx * s, y - 50 * s, 58 * s, (30, 30, 36)); circ(d, x + wx * s, y - 50 * s, 24 * s, (150, 150, 160))
    circ(d, x + 265 * s * face, y - 120 * s, 18 * s, (255, 240, 170))
def plane(d, x, y, s=1.0, a=0.0, burn=0.0):
    def R(px, py): return (x + px * s * math.cos(a) - py * s * math.sin(a), y + px * s * math.sin(a) + py * s * math.cos(a))
    poly(d, [R(-60, 20), R(60, 20), R(-140, 260), R(-220, 260)], (200, 205, 220)); poly(d, [R(-320, -20), R(-260, -20), R(-330, -140), R(-370, -140)], (190, 195, 215))
    d.ellipse([P(x - 400 * s), P(y - 55 * s), P(x + 400 * s), P(y + 55 * s)], fill=(235, 238, 248)) if abs(a) < 0.01 else poly(d, [R(-400, -50), R(360, -50), R(400, 0), R(360, 50), R(-400, 50)], (235, 238, 248))
    for k in range(9): wx, wy = R(-280 + k * 70, -12); circ(d, wx, wy, 11 * s, (120, 170, 220))
    poly(d, [R(-60, -20), R(60, -20), R(-140, -230), R(-220, -230)], (215, 220, 235))
    ex, ey = R(-110, 140); circ(d, ex, ey, 40 * s, (90, 90, 110))
    return (ex, ey)
def calendar(d, x, y, n, s=1.0):
    rect(d, x - 200 * s, y - 220 * s, x + 200 * s, y + 220 * s, (245, 245, 250), 26 * s); rect(d, x - 200 * s, y - 220 * s, x + 200 * s, y - 110 * s, (220, 70, 60), 26 * s)
    d.text((P(x), P(y + 50 * s)), str(n), font=font(190 * s), fill=HEAD, anchor="mm")
# ================================================================== shots
def s_hook(im, t, u):   # frame 1: you sprint around a tiny Earth, glowing trail all the way round
    im.paste(space(4)); r = 330; ex, ey = 540, 1470; earth_ball(im, ex, ey, r, t * 0.3)
    d = D(im); a = -math.pi / 2 + t * 2.4
    for k in range(40):
        aa = a - k * 0.14; glow(im, lambda dd, aa=aa, k=k: dd.ellipse([P(ex + math.cos(aa) * (r + 40) - (26 - k * 0.5)), P(ey + math.sin(aa) * (r + 40) - (26 - k * 0.5)), P(ex + math.cos(aa) * (r + 40) + (26 - k * 0.5)), P(ey + math.sin(aa) * (r + 40) + (26 - k * 0.5))], fill=(255, 150, 80, max(0, 230 - k * 5))), 6, 1) if k % 3 == 0 else None
    speedlines(im, t, 22, (255, 200, 140), 2, ex, ey, 70, 520)
    character(im, ex, ey - r + 90, 0.64, t, "determined", (1, 0), ORANGE, pose="run", legs="run", lean=40)
    d = D(im); rect(d, 130, 200, 950, 600, (14, 20, 56, 225), 40, ORANGE, 5)
    title(im, [("WHAT IF YOU WERE", 60, CREAM), ("1,000,000x", 130, (255, 80, 60)), ("FASTER?", 110, GOLD)], 1.0, 275)
def s_toast(im, t, u):  # POV close: the toast pops, you're already back
    im.paste(kitchen()); d = D(im); table(d, 1380, 40, 1040)
    hit = wt("popped") - at("before your toast"); up = ease((t - hit) / 0.2) if t > hit else 0
    toaster(d, 540, 1360, 1.5, up); hlines(im, t, 10, ORANGE, 7, -1, 110, 400, 1300)
    if t > hit: burst(im, 540, 900, t - hit, 360, (255, 220, 150))
    pov_arm(D(im), 1100, 2100, 860, 1250, 170, 95)
    pill(im, 540, 360, "BEFORE THE TOAST POPS", 50, t - 0.2)
def s_wake(im, t, u):
    im.paste(bedroom()); d = D(im)
    rect(d, 120, 1250, 760, 1480, (90, 100, 170), 30); rect(d, 120, 1180, 300, 1290, (230, 230, 245), 30)
    character(im, 330, 1480, 0.75, t, "shock" if t > 0.5 else "calm", (1, -0.3), (90, 220, 255), pose="shrug", legs="sit")
    rect(D(im), 120, 1330, 760, 1480, (80, 90, 160), 30)
    pill(im, 540, 360, "THIS MORNING", 56, t - 0.1)
def s_million(im, t, u):
    im.paste(grad((60, 20, 30), (20, 10, 40))); speedlines(im, t, 40, (255, 190, 120), 5, 540, 960, 120, 300)
    burst(im, 540, 960, t, 600, (255, 190, 100)); ring_wave(im, 540, 960, t, 700, (255, 220, 160), 14, 0.8, 1.0)
    n = int(lerp(1, 1000000, ease(min(1, t / 0.6)))); title(im, [(f"{n:,}x", 190, GOLD), ("FASTER", 110, CREAM)], 0.5, 560)
    character(im, 540, 1650, 0.55, t, "determined", (0, -0.8), ORANGE, pose="run", legs="run", lean=30)
    hlines(im, t, 12, (255, 220, 180), 9, -1, 120, 1300, 1650)
def s_rain(im, t, u):   # POV: hands on the window sill, rain frozen in mid-air
    im.paste(grad((40, 50, 100), (90, 100, 160))); d = D(im); rr = random.Random(7)
    for k in range(70):
        x, y = rr.uniform(30, 1050), rr.uniform(150, 1350); s_ = rr.uniform(0.7, 1.4)
        poly(d, [(x, y - 26 * s_), (x + 13 * s_, y + 4 * s_), (x, y + 16 * s_), (x - 13 * s_, y + 4 * s_)], (200, 225, 255, 230)); circ(d, x - 4 * s_, y, 4 * s_, (255, 255, 255))
    skyline(d, 1350, 31, (30, 30, 70), (255, 210, 130), 120, 300, 0.3)
    rect(d, -20, 0, 60, H, (36, 30, 66)); rect(d, W - 60, 0, W + 20, H, (36, 30, 66)); rect(d, -20, 1350, W + 20, H, (60, 50, 90)); rect(d, -20, 1350, W + 20, 1400, (90, 76, 120))
    fx = lerp(820, 640, ease(t / 0.8)); pov_arm(d, 1150, 2100, fx, 1120, 130, 62)
    if t > 0.8: ring_wave(im, 640, 1060, (t - 0.8) % 1.0, 120, (220, 240, 255), 5, 0.6, 1.0); sparkles(im, t, 640, 1060, 6, 90, (220, 240, 255))
    title(im, [("FROZEN", 130, (200, 225, 255))], t - 0.2, 400)
def s_cereal(im, t, u):
    im.paste(kitchen()); d = D(im); table(d, 1420, 80, 1000)
    ch = character(im, 700, 1660, 0.82, t, "calm", (-0.6, 0.4), hood=BLUEH, hair="bun", pose="cup", blinkoff=9)
    hx, hy = ch["hands"][1]; rect(D(im), hx - 60, hy - 170, hx + 60, hy, (240, 200, 80), 10)
    d = D(im); circ(d, 430, 1395, 90, (230, 230, 245)); d.chord([P(340), P(1305), P(520), P(1485)], 0, 180, fill=(210, 210, 230)); rr = random.Random(4)
    for k in range(22): x, y = lerp(hx - 40, 430, k / 22) + rr.uniform(-60, 60), lerp(hy - 60, 1150, k / 22) + rr.uniform(-60, 60); rect(d, x - 14, y - 9, x + 14, y + 9, (235, 175, 70), 6)
    character(im, 250, 1700, 0.58, t, "shock", (1, -0.4), (90, 220, 255), pose="palms")
    pill(im, 540, 360, "FLOATING", 60, t - 0.3)
def s_day3(im, t, u):
    im.paste(classroom()); d = D(im)
    for k in range(3): rect(d, 90 + k * 330, 1450, 330 + k * 330, 1490, (150, 110, 80), 8)
    for k in range(3): character(im, 210 + k * 330, 1700, 0.45, t, "calm", (0, -0.6), hood=[BLUEH, PURPH, ORANGE][k], pose="sit", legs="sit", ph=k, hair="pigtails" if k == 0 else None, blinkoff=k * 0.6)
    title(im, [("DAY 3", 150, CREAM)], t - 0.05, 900)
def s_teacher(im, t, u):
    im.paste(classroom()); d = D(im)
    character(im, 330, 1680, 0.9, t, "smile", (1, -0.2), hood=GREYH, pose="palms", hair="bun")
    txt = "OPEN YOUR BOOKS" if t < wt("before she") - at("your teacher says") else "OPEN YOUR B..."
    bubble(im, 650, 960, txt, 58, min(1, t / 0.15), (480, 1080), speech=True)
def s_homework(im, t, u):   # you're a blur at the desk, a year of homework flies into a stack
    im.paste(classroom()); shade(im, (30, 10, 40), 60); d = D(im); rect(d, 160, 1420, 920, 1470, (150, 110, 80), 10)
    n = int(lerp(0, 40, ease(u * 1.3)))
    for k in range(n): rect(d, 680 - k % 2 * 6, 1410 - k * 12, 880 - k % 2 * 6, 1422 - k * 12, (250, 250, 245), 3, (200, 200, 210), 2)
    debris(im, t % 0.8, 400, 1300, 12, 4, (250, 250, 245), 600, 700, 2000, (18, 34))
    for g in range(3): character(im, 400 + g * 18, 1700, 0.8, t + g * 0.05, "determined", (0.5, 0.6), ORANGE, pose="hold", legs="sit") if g == 2 else None
    hlines(im, t, 16, (255, 220, 180), 12, 1, 140, 900, 1500)
    title(im, [("1 YEAR OF", 80, CREAM), ("HOMEWORK", 130, GOLD)], t - 0.2, 330)
def s_day7(im, t, u):
    im.paste(icy_street()); d = D(im); rain(im, t, 50, 7, (230, 240, 255), 110, 0.1, 500)
    character(im, lerp(250, 520, ease(u)), 1700, 0.75, t, "smile", (1, 0), ORANGE, pose="walk", legs="walk")
    title(im, [("DAY 7", 150, CREAM)], t - 0.05, 370)
def s_car(im, t, u):
    im.paste(icy_street()); d = D(im); x = lerp(-150, 330, ease(u)); a = math.sin(t * 6) * 0.0
    car(d, x, 1560, 0.9, face=1); dust(im, t % 0.6, x - 260, 1540, 8, 3, (200, 230, 255), 50, 220)
    for k in range(6): line(d, [(x - 260 - k * 40, 1530 + k % 2 * 20), (x - 360 - k * 50, 1530 + k % 2 * 20)], (200, 230, 255, 180), 6)
    character(im, 800, 1600, 0.5, t, "shock", (-1, 0), hood=PURPH, hair="pigtails", pose="palms", legs="stand")
    pill(im, 540, 360, "SKIDDING ON ICE", 54, t - 0.2, (90, 16, 20), WHITE, (255, 120, 100))
def s_shout(im, t, u):
    im.paste(grad((120, 30, 40), (30, 10, 30))); speedlines(im, t, 34, (255, 200, 170), 7, 540, 1050, 110, 420)
    big_head(im, 540 + 6 * math.sin(t * 50) * (t < 0.6), 1080, 330, t, "shout", (0, 0), ring=(255, 90, 60))
    bubble(im, 540, 470, "I'VE GOT YOU!", 76, min(1, t / 0.15) if t > 0 else 0, (540, 680), (110, 20, 30), (255, 150, 130), WHITE, True)
def s_scoop(im, t, u):
    im.paste(icy_street()); d = D(im); hlines(im, t, 20, (255, 220, 200), 3, -1, 150, 1000, 1700)
    x = lerp(200, 760, ease(u)); ch = character(im, x, 1680, 0.85, t, "determined", (1, 0), ORANGE, pose="hug", legs="run", lean=50)
    character(im, x + 230, 1600, 0.4, t, "shock", (-1, -0.5), hood=PURPH, hair="pigtails", pose="hug", legs="float", bob=False)
    dust(im, t % 0.4, x - 120, 1680, 6, 9, (200, 230, 255), 50, 260); speedlines(im, t, 18, (255, 220, 180), 13, x, 1300, 90, 380); debris(im, t % 0.6, x - 150, 1680, 10, 3, (200, 230, 255), 300, 400, 2400, (8, 18))
def s_curb(im, t, u):
    im.paste(icy_street()); d = D(im); k = max(0, t - 0.3)
    car(d, lerp(560, 820, ease(u)), 1600, 0.85); rect(d, 0, 1350, W, 1420, (130, 130, 160))
    character(im, 200, 1400, 0.45, t, "calm", (1, 0.2), hood=PURPH, hair="pigtails", pose="stand")
    character(im, 430, 1420, 0.6, t, "smile", (-1, 0.3), ORANGE, pose="reach", legs="crouch"); dust(im, t, 330, 1400, 8, 2, (200, 230, 255), 50, 200)
    for j in range(4): line(d, [(330 + j * 30, 1100 + j * 50), (600 + j * 30, 1100 + j * 50)], (255, 200, 150, 150), 6)
    pill(im, 540, 360, "SAFE", 70, t - 0.2, (14, 60, 40), WHITE, (120, 255, 170))
def s_girl(im, t, u):  # close-up: she has no idea
    im.paste(icy_street()); shade(im, (10, 10, 30), 80); big_head(im, 540, 1000, 320, t, "shock", (-0.6 + 1.2 * ((t * 0.8) % 1 > 0.5), -0.2), hood=PURPH, hair="pigtails")
    title(im, [("?", 260, CREAM)], t - 0.4, 420)
def s_day30(im, t, u):
    im.paste(ocean()); d = D(im); x = lerp(330, 750, ease(u)); plane(d, x, 700, 0.6)
    title(im, [("DAY 30", 150, CREAM)], t - 0.05, 370)
def s_plane(im, t, u):
    im.paste(ocean()); shade(im, (60, 0, 0), 40); d = D(im); hit = wt("explodes") - at("a plane explodes")
    a = 0.08 * ease((t - hit) / 1.2) if t > hit else 0; ex, ey = plane(d, 560, 760, 1.1, a)
    if t > hit:
        k = t - hit; burst(im, ex, ey, k, 360, (255, 190, 90)); ring_wave(im, ex, ey, k, 500, (255, 220, 160), 12, 0.7, 1.0)
        debris(im, k, ex, ey, 22, 5, (60, 60, 70), 600, 500, 1600, (12, 30)); dust(im, k, ex, ey, 10, 4, (90, 80, 90), 120, 400)
        glow(im, lambda dd: dd.ellipse([P(ex - 70), P(ey - 60), P(ex + 70), P(ey + 80)], fill=(255, 150, 60)), 20, 2)
    pill(im, 540, 360, "300 PEOPLE", 64, t - 0.3, (90, 16, 20), WHITE, (255, 120, 100))
def s_onesec(im, t, u):
    im.paste(grad((10, 30, 60), (20, 14, 50))); d = D(im); cx, cy = 540, 1080
    circ(d, cx, cy, 260, (230, 235, 245)); circ(d, cx, cy, 235, (250, 250, 255))
    for k in range(12): aa = k / 12 * 2 * math.pi; line(d, [(cx + math.cos(aa) * 200, cy + math.sin(aa) * 200), (cx + math.cos(aa) * 225, cy + math.sin(aa) * 225)], HEAD, 10)
    aa = -math.pi / 2 + min(1, u) * 2 * math.pi / 60; line(d, [(cx, cy), (cx + math.cos(aa) * 210, cy + math.sin(aa) * 210)], (230, 60, 50), 8); circ(d, cx, cy, 14, HEAD)
    title(im, [("THEM:", 80, CREAM), ("1 SECOND", 140, CYAN)], t - 0.1, 380)
def s_days(im, t, u):
    im.paste(grad((40, 20, 30), (20, 10, 40))); speedlines(im, t, 30, (255, 200, 120), 11, 540, 1100, 100, 300)
    calendar(D(im), 540, 1150, int(lerp(1, 11, ease(min(1, t / 1.0)))), 1.2)
    title(im, [("YOU:", 80, CREAM), ("11 DAYS", 150, GOLD)], t - 0.1, 380)
def s_carry(im, t, u):
    im.paste(beach()); d = D(im); n = int(lerp(3, 26, ease(u)))
    for k in range(n): character(im, 1010 - (k % 13) * 70, 1560 + (k // 13) * 90, 0.26, t, "smile", (0, -0.5), hood=[BLUEH, PURPH, GREYH][k % 3], pose="cheer", ph=k)
    x = lerp(100, 420, (t * 1.5) % 1.0); ch = character(im, x, 1420, 0.62, t, "determined", (1, 0), ORANGE, pose="hug", legs="run", lean=50)
    hx, hy = ch["hands"][0]; character(im, hx + 30, hy + 90, 0.26, t, "shock", (1, 0), hood=BLUEH, pose="hug", legs="float", bob=False)
    hlines(im, t, 12, (255, 255, 255), 15, -1, 120, 1150, 1450)
    title(im, [(f"{int(lerp(1, 300, ease(u))):,} SAVED", 110, GOLD)], 0.6, 380)
def s_hurt(im, t, u):
    im.paste(home_hall()); shade(im, (20, 10, 40), 100); big_head(im, 540, 980, 330, t, "sad", (-0.5, 0.4))
def s_statues(im, t, u):   # everyone frozen mid-move, grey; you walk between them
    im.paste(bg("park2", lambda: city_night(21, 1500, None))); d = D(im)
    for k, (x, pose, legs) in enumerate(((180, "cheer", "jump"), (420, "wave", "stand"), (860, "point", "walk"))):
        character(im, x, 1620 - (60 if legs == "jump" else 0), 0.55, 0.3, "smile", (0, 0), hood=[BLUEH, PURPH, GREYH][k], pose=pose, legs=legs, bob=False, blinkoff=99, ph=k)
    g = im.convert("L").convert("RGBA"); im.paste(Image.blend(g, im, 0.2))
    character(im, lerp(560, 680, u), 1700, 0.7, t, "sad", (-1, 0), ORANGE, pose="walk", legs="walk")
    title(im, [("STATUES", 140, (210, 210, 220))], t - 0.2, 380)
def s_brother(im, t, u):
    im.paste(home_hall()); d = D(im)
    character(im, 330, 1660, 0.5, 0.2, "smile", (1, -0.3), hood=BLUEH, pose="hug", bob=False, blinkoff=99)
    bubble(im, 330, 860, "I lo...", 64, 1.0, (330, 1050), speech=True)
    character(im, 780, 1700, 0.78, t, "sad", (-1, 0.2), ORANGE, pose="sit", legs="sit")
def s_month(im, t, u):
    im.paste(home_hall()); shade(im, (10, 10, 30), 90); d = D(im); n = int(lerp(1, 30, ease(min(1, t / 1.0))))
    calendar(d, 540, 1100, n, 1.3)
    for k in range(3): rect(d, 740 + k * 30, 900 - k * 40, 860 + k * 30, 960 - k * 40, (245, 245, 250, 180), 6)
    title(im, [("1 MONTH", 130, CREAM), ("FOR ONE SENTENCE", 70, (255, 170, 150))], t - 0.2, 360)
def s_year(im, t, u):
    im.paste(grad((30, 8, 20), (8, 6, 24))); speedlines(im, t, 30, (255, 120, 90), 9, 540, 960, 90, 350)
    title(im, [("1 YEAR", 130, CREAM)], t, 520); title(im, [("=", 120, (255, 120, 100))], t - 0.4, 760)
    title(im, [("1,000,000 YEARS", 104, GOLD)], t - 0.7, 980)
    character(im, 540, 1820, 0.62, t, "sad", (0, -0.5), ORANGE, pose="shrug")
def s_lab(im, t, u):
    im.paste(lab()); d = D(im)
    ch = character(im, 300, 1650, 0.72, t, "calm", (1, -0.2), coat=True, pose="point", ph=1)
    character(im, 860, 1650, 0.66, t, "worried", (-1, 0), coat=True, pose="hold", ph=2, hair="bun")
    hx, hy = ch["hands"][1]
    glow(im, lambda dd: dd.rounded_rectangle([P(hx - 10), P(hy - 50), P(hx + 110), P(hy - 6)], radius=P(22), fill=CYAN), 18, 2)
    character(im, 600, 1720, 0.5, t, "worried", (-1, -0.3), ORANGE, pose="palms")
    pill(im, 540, 380, "THE CURE", 60, t - 0.2, (14, 40, 70), WHITE, CYAN)
def s_pill(im, t, u):   # POV: one glowing pill in your palm
    im.paste(grad((10, 20, 40), (4, 10, 24))); soft_light(im, 540, 1150, 500, (90, 220, 255), 120); d = D(im)
    rect(d, 400, 1350, 680, H + 40, HOOD, 40); rect(d, 390, 1330, 690, 1400, (186, 72, 40), 30)
    d.ellipse([P(330), P(1000), P(750), P(1380)], fill=HEAD)
    for k in range(4): rect(d, 345 + k * 100, 800 + abs(k - 1.5) * 40, 425 + k * 100, 1100, HEAD, 40)
    line(d, [(720, 1250), (860, 1080)], HEAD, 90)
    glow(im, lambda dd: dd.rounded_rectangle([P(470), P(1130), P(610), P(1190)], radius=P(30), fill=CYAN), 22, 2)
    d = D(im); d.rounded_rectangle([P(540), P(1130), P(610), P(1190)], radius=P(30), fill=(240, 250, 255))
    if t > wt("normal forever") - at("one pill"): title(im, [("NORMAL", 110, CREAM), ("FOREVER", 130, CYAN)], t - (wt("normal forever") - at("one pill")), 380)
    else: title(im, [("ONE PILL", 120, CYAN)], t - 0.1, 380)
def s_count(im, t, u):
    T = SHOTS[[s[1] for s in SHOTS].index(s_count)][0] + t; cur = "10"
    for num, w in (("10", "ten"), ("9", "nine"), ("8", "eight"), ("3", "three#-1"), ("2", "two")):
        ww, n = (w.split("#")[0], int(w.split("#")[1])) if "#" in w else (w, 0)
        if wt(ww, n) - 0.1 <= T: cur = num
    im.paste(grad((40, 8, 16), (8, 4, 16))); beat = T % 0.5; big_head(im, 540, 1130, 210, t, "worried", (0.6, -0.6))
    title(im, [(cur, 340, (255, 90, 70))], 0.3 + beat, 560)
def s_choice(im, t, u):
    im.paste(grad((14, 16, 46), (40, 26, 72))); d = D(im)
    rect(d, 40, 520, 525, 1330, (14, 50, 80), 30, CYAN, 6); rect(d, 555, 520, 1040, 1330, (90, 34, 20), 30, (255, 150, 90), 6)
    glow(im, lambda dd: dd.rounded_rectangle([P(210), P(900), P(350), P(960)], radius=P(30), fill=CYAN), 18, 2)
    d = D(im); d.text((P(282), P(640)), "TAKE THE", font=font(60), fill=CREAM, anchor="mm"); d.text((P(282), P(1200)), "CURE", font=font(110), fill=CYAN, anchor="mm")
    character(im, 797, 1120, 0.42, t, "determined", (0, -0.4), ORANGE, pose="run", legs="run", lean=30); hlines(im, t, 8, (255, 220, 180), 5, -1, 80, 900, 1120)
    d = D(im); d.text((P(797), P(640)), "KEEP THE", font=font(60), fill=CREAM, anchor="mm"); d.text((P(797), P(1200)), "SPEED", font=font(110), fill=GOLD, anchor="mm")
    title(im, [("WHAT WOULD", 100, CREAM), ("YOU DO?", 120, GOLD)], t - 0.3, 300)
    pill(im, 540, 1640, "COMMENT BELOW", 58, t - 1.0, (20, 28, 64), WHITE)
# ================================================================== shot list: (phrase, fn, move, amt, point, extra)
S = [
    ("you just ran", s_hook, "pull", 0.1, (540, 1000), {"shake": 3}),
    ("before your toast", s_toast, "push", 0.1, (540, 1100), {"hit": "popped", "shake": 8}),
    ("because this morning", s_wake, "pan_r", 0.06, (540, 1200), {}),
    ("a million times", s_million, "crash", 0.14, (540, 960), {"shake": 10}),
    ("the rain outside", s_rain, "push", 0.08, (640, 1060), {"zi": True}),
    ("your mum's cornflakes", s_cereal, "pan_l", 0.06, (540, 1250), {"zo": (420, 1380)}),
    ("day three", s_day3, "pull", 0.08, (540, 1200), {"zi": True}),
    ("your teacher says", s_teacher, "push", 0.08, (500, 1100), {}),
    ("and before she", s_homework, "crash", 0.1, (540, 1200), {"shake": 6}),
    ("day seven", s_day7, "pan_r", 0.06, (540, 1300), {}),
    ("a car skids", s_car, "tilt_down", 0.06, (540, 1450), {"shake": 4, "dutch": 4}),
    ("i've got you", s_shout, "push", 0.08, (540, 1000), {"shake": 6}),
    ("you scoop her", s_scoop, "pan_r", 0.08, (540, 1400), {}),
    ("set her down", s_curb, "pull", 0.06, (400, 1400), {}),
    ("she has no", s_girl, "push", 0.06, (540, 1000), {}),
    ("day thirty", s_day30, "pan_l", 0.06, (540, 900), {}),
    ("a plane explodes", s_plane, "crash", 0.08, (560, 800), {"hit": "explodes", "shake": 14}),
    ("for them one", s_onesec, "push", 0.08, (540, 1080), {}),
    ("for you eleven", s_days, "pull", 0.08, (540, 1100), {"shake": 3}),
    ("you carry all", s_carry, "pan_r", 0.06, (540, 1450), {}),
    ("but then it", s_hurt, "push", 0.08, (540, 980), {}),
    ("your friends are", s_statues, "pan_l", 0.06, (540, 1450), {}),
    ("your little brother", s_brother, "tilt_down", 0.06, (540, 1300), {}),
    ("and it takes", s_month, "push", 0.1, (540, 1100), {}),
    ("one year for", s_year, "crash", 0.08, (540, 900), {"shake": 4}),
    ("the scientists hand", s_lab, "pull", 0.06, (540, 1200), {"zo": (540, 1150)}),
    ("one pill", s_pill, "push", 0.08, (540, 1100), {"zi": True}),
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
    vignette(im, 130)
    o = camera(im, u, st[2], st[3], st[4], shake, T, ex.get("dutch", 0))
    if "zo" in ex and dur - t < 0.22: o = zoom_through(o, 1 - (dur - t) / 0.22, ex["zo"], True)
    if ex.get("zi") and t < 0.2: o = zoom_through(o, t / 0.2, (540, 960), False)
    if subs: subtitle(o, T, WORDS, GROUPS, cut=st[0])
    return o.convert("RGB")
def cuts():
    hits = [wt(s[5]["hit"]) for s in SHOTS if "hit" in s[5]]
    return [s[0] for s in SHOTS[1:]], hits
if __name__ == "__main__":
    if sys.argv[1] == "stills":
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
