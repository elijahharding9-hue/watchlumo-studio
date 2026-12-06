"""What if you were the last person on Earth? Stick-figure style (marker outlines, white heads, flat colours, line boil)."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFont
from stick_demo import Pen, head, sky_ground, sun, INK, MARK, W, H, FPS, SS
WORDS = json.load(open("/home/claude/lp/words.json"))
WS = [x[0].lower().strip('.,?!"') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.1
END = WORDS[-1][2] + 1.3
SKY, GROUND, ROAD = (130, 205, 240), (222, 176, 104), (120, 120, 128)
def lerp(a, b, u): return a + (b - a) * u
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
# ---------------------------------------------------------------- the stick man with lots of poses (elbows always bend down)
def man(p, x, fy, s, t, face="calm", pose="stand", look=(0, 0), ph=0, flip=1):
    blink = ((t + ph) % 3.1) < 0.12 and face not in ("shock",)
    bob = 0; L = []
    W8 = 8 * max(0.6, s) ** 0.3
    if pose == "jump": bob = -abs(math.sin(t * 6)) * 120 * s
    if pose == "walk": bob = -abs(math.sin(t * 7)) * 10 * s
    fy2 = fy + bob; hip = (x, fy2 - 260 * s); neck = (x, fy2 - 520 * s); sw = math.sin(t * 2 + ph) * 6 * s
    A = lambda ex, ey, hx, hy: ((x + ex * s * flip, fy2 - ey * s), (x + hx * s * flip, fy2 - hy * s))
    arms = {"stand": [A(-60, 400 - sw, -70, 280), A(60, 400 + sw, 70, 280)],
            "walk": [A(-40 + 40 * math.sin(t * 7), 400, -30 + 90 * math.sin(t * 7), 290), A(40 - 40 * math.sin(t * 7), 400, 30 - 90 * math.sin(t * 7), 290)],
            "jump": [A(-150, 520, -200, 700), A(150, 520, 200, 700)],
            "shrug": [A(-150, 400, -170, 520), A(150, 400, 170, 520)],
            "point_up": [A(-60, 400, -70, 280), A(150, 470, 270, 620 + sw)],
            "hands_head": [A(-110, 470, -70, 640), A(110, 470, 70, 640)],
            "hold": [A(-90, 420, 40, 470), A(90, 420, 120, 470)],
            "arms_full": [A(-100, 420, 0, 430), A(100, 420, 60, 430)],
            "sad": [A(-50, 380, -55, 260), A(50, 380, 55, 260)],
            "sit": [A(-80, 400, -40, 300), A(80, 400, 60, 300)]}[pose]
    for el, ha in arms: p.line([neck, el, ha], W8)
    p.line([neck, hip], W8)
    if pose == "sit":
        for sg in (-1, 1): p.line([hip, (x + (90 + sg * 15) * s * flip, fy2 - 280 * s), (x + (100 + sg * 15) * s * flip, fy2 - 120 * s)], W8)
    elif pose == "walk":
        for sg in (-1, 1): k = math.sin(t * 7 + (0 if sg > 0 else math.pi)); p.line([hip, (x + 30 * k * s, fy2 - 130 * s), (x + 75 * k * s, fy2)], W8)
    else:
        for sg in (-1, 1): p.line([hip, (x + sg * 55 * s, fy2 - 120 * s), (x + sg * 75 * s, fy2)], W8); p.line([(x + sg * 75 * s, fy2), (x + sg * 75 * s + sg * 30 * s, fy2)], W8)
    head(p, x, fy2 - 640 * s, 120 * s, face if not blink else face, look, blink)
    if face == "sad" and not blink:
        hx, hy, r = x, fy2 - 640 * s, 120 * s
        for sg in (-1, 1): p.line([(hx + sg * r * 0.3 + r * 0.12 - r * 0.16, hy - r * 0.42 + sg * r * 0.08), (hx + sg * r * 0.3 + r * 0.12 + r * 0.16, hy - r * 0.38 - sg * r * 0.08)], 5)
# ---------------------------------------------------------------- props
def rect(p, x0, y0, x1, y1, fill, w=6): p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, w)
def buildings(p, base, lights=1.0, t=0, overgrow=0.0, night=False):
    rr = random.Random(3); x = -20
    while x < W:
        bw = rr.randint(150, 230); bh = rr.randint(450, 900); col = rr.choice([(170, 160, 175), (190, 150, 130), (150, 160, 180), (200, 190, 170)])
        if night: col = tuple(int(c * 0.45) for c in col)
        rect(p, x, base - bh, x + bw, base, col)
        for wy in range(base - bh + 50, base - 60, 90):
            for wx in range(x + 25, x + bw - 40, 60):
                on = rr.random() < lights
                rect(p, wx, wy, wx + 34, wy + 50, (255, 225, 120) if on else ((60, 70, 95) if night else (150, 200, 230)), 4)
        if overgrow > 0:   # vines climbing the walls
            for k in range(3):
                vx = x + 20 + k * bw / 3; top = base - bh * overgrow * rr.uniform(0.5, 1)
                pts = [(vx + 18 * math.sin(yy / 40 + k), yy) for yy in range(int(base), int(top), -30)]
                if len(pts) > 1: p.line(pts, 7, (70, 140, 60))
                for (lx, ly) in pts[::2]: p.circle(lx + 12, ly, 12, fill=(100, 170, 80), w=3)
        x += bw + rr.randint(10, 40)
def phone(p, x, y, sc, t, lines, buzz=0.0):
    jx = math.sin(t * 60) * 8 * buzz
    x += jx
    p.poly([(x - 230 * sc, y - 430 * sc), (x + 230 * sc, y - 430 * sc), (x + 230 * sc, y + 430 * sc), (x - 230 * sc, y + 430 * sc)], (40, 40, 45), 9)
    p.poly([(x - 200 * sc, y - 380 * sc), (x + 200 * sc, y - 380 * sc), (x + 200 * sc, y + 380 * sc), (x - 200 * sc, y + 380 * sc)], (250, 250, 250), 5)
    for k, (txt, sz, col) in enumerate(lines): p.text(x, y - 200 * sc + k * 120 * sc, txt, sz * sc, col)
    for sg in (-1, 1): p.circle(x + sg * 230 * sc, y + 300 * sc, 75 * sc, fill=(255, 255, 255), w=7); p.line([(x + sg * 230 * sc, y + 370 * sc), (x + sg * 300 * sc, 1960)], 9)
    if buzz > 0:
        for sg in (-1, 1):
            for k in range(2): p.line([(x + sg * (260 + k * 40) * sc, y - 120 * sc), (x + sg * (280 + k * 40) * sc, y - 40 * sc)], 6)
def car(p, x, y, s, col=(220, 40, 40)):
    p.poly([(x - 230 * s, y - 40 * s), (x - 150 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 230 * s, y - 50 * s), (x + 230 * s, y + 20 * s), (x - 230 * s, y + 20 * s)], col, 7)
    p.poly([(x - 120 * s, y - 108 * s), (x + 40 * s, y - 108 * s), (x + 120 * s, y - 55 * s), (x - 150 * s, y - 55 * s)], (170, 220, 245), 5)
    for wx in (-140, 140): p.circle(x + wx * s, y + 25 * s, 48 * s, fill=(50, 50, 55), w=6)
def bird(p, x, y, s, t):
    f = 25 * math.sin(t * 10) * s; p.line([(x - 40 * s, y - f), (x, y), (x + 40 * s, y - f)], 6)
def deer(p, x, y, s, t):
    BR = (175, 112, 60)
    for lx, ph in ((-95, 0), (-55, math.pi), (60, 0.5), (100, math.pi + 0.5)):
        fx = x + (lx + 22 * math.sin(t * 6 + ph)) * s; p.line([(x + lx * s, y - 170 * s), (fx, y)], 14 * s, INK); p.line([(x + lx * s, y - 170 * s), (fx, y - 4)], 7 * s, BR)
    p.d.ellipse([(x - 140 * s) * SS, (y - 290 * s) * SS, (x + 140 * s) * SS, (y - 150 * s) * SS], fill=BR, outline=INK, width=int(7 * SS))
    p.d.ellipse([(x - 150 * s) * SS, (y - 260 * s) * SS, (x - 115 * s) * SS, (y - 225 * s) * SS], fill=(255, 255, 255), outline=INK, width=int(4 * SS))
    p.poly([(x + 90 * s, y - 270 * s), (x + 135 * s, y - 400 * s), (x + 185 * s, y - 390 * s), (x + 140 * s, y - 230 * s)], BR, 6)
    p.d.ellipse([(x + 120 * s) * SS, (y - 450 * s) * SS, (x + 250 * s) * SS, (y - 370 * s) * SS], fill=BR, outline=INK, width=int(6 * SS))
    p.d.ellipse([(x + 238 * s - 9) * SS, (y - 418 * s - 9) * SS, (x + 238 * s + 9) * SS, (y - 418 * s + 9) * SS], fill=INK)
    p.d.ellipse([(x + 185 * s - 8) * SS, (y - 425 * s - 8) * SS, (x + 185 * s + 8) * SS, (y - 425 * s + 8) * SS], fill=INK)
    p.poly([(x + 140 * s, y - 440 * s), (x + 115 * s, y - 490 * s), (x + 160 * s, y - 455 * s)], BR, 5)
    for sg in (-1, 1): p.line([(x + 165 * s, y - 448 * s), (x + (165 + sg * 35) * s, y - 540 * s), (x + (165 + sg * 75) * s, y - 575 * s)], 7, (110, 70, 40)); p.line([(x + (165 + sg * 30) * s, y - 525 * s), (x + (165 + sg * 5) * s, y - 580 * s)], 6, (110, 70, 40))
def fire(p, x, y, t, s=1.0):
    for k in range(3): p.line([(x - 80 * s + k * 20 * s, y + 10), (x + 80 * s - k * 20 * s, y - 20 + k * 15)], 12, (110, 70, 40))
    h = 150 + 25 * math.sin(t * 9); p.poly([(x - 70 * s, y), (x - 30 * s, y - h * 0.6 * s), (x, y - h * s), (x + 35 * s, y - h * 0.65 * s), (x + 70 * s, y)], (250, 140, 40), 6)
    p.poly([(x - 30 * s, y), (x, y - h * 0.55 * s), (x + 30 * s, y)], (255, 220, 90), 4)
def glow(im, x, y, r, col, a):
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(6): rr = r * (1 - k / 7); d.ellipse([(x - rr) * SS, (y - rr) * SS, (x + rr) * SS, (y + rr) * SS], fill=col + (int(a / 6),))
def label(p, txt, y=260, col=INK, sz=88):
    p.text(540, y, txt, sz, col)
# ---------------------------------------------------------------- shots: (phrase, fn(p, t), zoom from, zoom to)
def s_wake(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(240, 222, 190)); rect(p, -20, 1450, W + 20, H + 20, (170, 120, 80))
    rect(p, 600, 300, 1000, 900, (150, 215, 245), 8); p.line([(800, 300), (800, 900)], 7); p.line([(600, 600), (1000, 600)], 7)
    up = ease((t - 0.5) / 0.4)
    if up < 1: head(p, 300, 1190 - 100 * up, 115, "calm", blink=True)
    else: man(p, 330, 1440, 1.0, t, "calm", "stand", look=(1, 0))
    rect(p, 80, 1210, 760, 1470, (90, 140, 200), 7); rect(p, 60, 1150, 120, 1470, (150, 100, 65), 6)
    label(p, "WHAT IF YOU WERE...", 230, sz=70)
def s_earth(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(15, 20, 45)); rr = random.Random(1)
    for k in range(80): x, y = rr.uniform(0, W), rr.uniform(0, H); p.d.ellipse([(x - 3) * SS, (y - 3) * SS, (x + 3) * SS, (y + 3) * SS], fill=(255, 255, 255))
    p.circle(540, 1350, 520, fill=(70, 140, 220), w=9)
    for bx, by, r in ((380, 1150, 140), (650, 1300, 180), (480, 1500, 110)): p.circle(bx, by, r, fill=(110, 180, 90), w=6)
    man(p, 540, 840, 0.75, t, "shock", "stand", look=(0, -0.5))
    label(p, "THE LAST PERSON", 170, (255, 255, 255), 96); label(p, "ON EARTH", 280, (240, 70, 60), 120)
def s_clock(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(240, 222, 190)); rect(p, 200, 1200, 880, 1500, (150, 100, 65), 7)
    p.circle(540, 900, 300, fill=(255, 255, 255), w=10)
    for k in range(12): a = k / 12 * 2 * math.pi; p.line([(540 + math.sin(a) * 250, 900 - math.cos(a) * 250), (540 + math.sin(a) * 280, 900 - math.cos(a) * 280)], 7)
    p.line([(540, 900), (540, 720)], 10); p.line([(540, 900), (660, 900)], 12)
    for sg in (-1, 1): p.circle(540 + sg * 200, 620, 70, fill=(230, 60, 50), w=8)
    label(p, "NO ALARM", 330, (200, 40, 30), 110)
def s_window(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(240, 222, 190)); rect(p, 120, 300, 960, 1300, SKY, 10)
    rect(p, 130, 900, 950, 1290, ROAD, 0); buildings(p, 900)
    for k in range(5): rect(p, 160 + k * 170, 1080, 240 + k * 170, 1100, (255, 255, 255), 0)
    for r in ((-20, -20, W + 20, 300), (-20, -20, 120, H), (960, -20, W + 20, H)): p.d.rectangle([max(0, r[0]) * SS, max(0, r[1]) * SS, min(W, r[2]) * SS, min(H, r[3]) * SS], fill=(240, 222, 190))
    rect(p, 120, 300, 960, 1300, None, 10) if False else p.line([(120, 300), (960, 300), (960, 1300), (120, 1300), (120, 300)], 10)
    p.line([(540, 300), (540, 1300)], 9); man(p, 540, 1900, 1.1, t, "calm", "stand", look=(0, -0.6))
    label(p, "NO TRAFFIC", 200, (200, 40, 30), 110)
def s_phone1(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(240, 222, 190)); phone(p, 540, 960, 1.15, t, [("MESSAGES", 52, INK), ("", 40, INK), ("No new", 80, (150, 150, 150)), ("messages", 80, (150, 150, 150))])
def s_outside(p, t):
    sky_ground(p, 1150, SKY, ROAD); buildings(p, 1150)
    for k in range(6): rect(p, 80 + k * 180, 1500, 160 + k * 180, 1520, (255, 255, 255), 0)
    x = lerp(250, 620, ease(t / 2.5)); look = (math.sin(t * 2.5), 0)
    man(p, x, 1700, 1.1, t, "calm" if t < 1.2 else "shock", "walk" if t < 2.0 else "stand", look=look)
    label(p, "EMPTY.", 260, (200, 40, 30), 120)
def s_jump(p, t):
    sky_ground(p, 1150, SKY, ROAD); buildings(p, 1150); man(p, 540, 1700, 1.25, t, "smile", "jump")
    label(p, "AMAZING!", 260, (230, 150, 20), 120)
def s_shop(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(235, 235, 240)); rect(p, -20, 1550, W + 20, H + 20, (200, 200, 205))
    rr = random.Random(5)
    for sy in (500, 800, 1100, 1400):
        rect(p, 40, sy, 1040, sy + 24, (150, 150, 160), 5)
        for k in range(12): bx = 60 + k * 82; rect(p, bx, sy - rr.randint(90, 150), bx + 62, sy, rr.choice([(230, 80, 60), (60, 140, 220), (250, 200, 60), (90, 180, 90)]), 4)
    man(p, 420, 1800, 1.15, t, "smile", "arms_full", look=(1, 0))
    for k in range(min(5, int(t * 3) + 1)): rect(p, 400 + (k % 2) * 40, 1295 - k * 55, 520 + (k % 2) * 40, 1345 - k * 55, [(230, 80, 60), (60, 140, 220), (250, 200, 60), (90, 180, 90), (200, 90, 200)][k], 5)
    label(p, "FREE STUFF", 230, (200, 40, 30), 110)
def s_car(p, t):
    sky_ground(p, 1000, SKY, GROUND); rect(p, -20, 1150, W + 20, 1700, ROAD, 7)
    for k in range(6): xx = (k * 260 - t * 900) % 1400 - 160; rect(p, xx, 1410, xx + 120, 1435, (255, 255, 255), 0)
    x = lerp(-250, 1350, t / 2.6); car(p, x, 1430, 1.3)
    head(p, x - 30, 1330, 60, "smile", (1, 0))
    for k in range(3): p.line([(x - 330 - k * 60, 1360 + k * 30), (x - 450 - k * 60, 1360 + k * 30)], 6)
def s_shrug(p, t):
    sky_ground(p, 1150, SKY, ROAD); buildings(p, 1150); man(p, 540, 2300, 2.2, t, "smile", "shrug")
    label(p, "NO RULES", 230, (200, 40, 30), 110)
def s_lights(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(25, 30, 60)); lv = max(0, 1 - t / 3.0); buildings(p, 1500, lights=lv, night=True); rect(p, -20, 1500, W + 20, H + 20, (40, 40, 50), 0)
    label(p, "THE LIGHTS GO OUT", 260, (255, 255, 255), 84)
def s_power(p, t):
    sky_ground(p, 1300, (150, 170, 190), GROUND)
    for cx in (300, 700): p.poly([(cx - 130, 1300), (cx - 90, 700), (cx + 90, 700), (cx + 130, 1300)], (190, 190, 195), 8)
    rect(p, 820, 1000, 1060, 1300, (160, 160, 170), 7)
    pw = max(0, 1 - t / 2.0)
    for cx in (300, 700):
        for k in range(4):
            if pw > 0: yy = 680 - ((t * 80 + k * 70) % 280); p.circle(cx + 20 * math.sin(t + k), yy, 50 * pw, fill=(235, 235, 240), w=5)
    rect(p, 250, 1450, 830, 1620, (40, 40, 45), 8); p.text(540, 1535, "GRID: OFFLINE" if t > 1.0 else "GRID: ON", 72, (255, 80, 60) if t > 1.0 else (90, 220, 90))
def s_bench(p, t):
    sky_ground(p, 1200, (160, 190, 210), ROAD); buildings(p, 1200)
    rect(p, 300, 1500, 800, 1540, (150, 100, 65), 6); rect(p, 330, 1540, 360, 1680, (150, 100, 65), 5); rect(p, 740, 1540, 770, 1680, (150, 100, 65), 5)
    man(p, 470, 1680, 1.0, t, "sad", "sit")
    for k in range(4): xx = (k * 300 + t * 250) % 1300 - 100; p.line([(xx, 700 + k * 120), (xx + 160, 700 + k * 120 + 10 * math.sin(t * 3 + k))], 5, (255, 255, 255))
    label(p, "SILENCE", 260, INK, 120)
def s_sadface(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(160, 190, 210)); head(p, 540, 1080, 450, "calm", (-0.3, 0.3), ((t % 2.6) < 0.15))
    for sg in (-1, 1): p.line([(540 + sg * 135 + 54 - 70, 840 + sg * 20), (540 + sg * 135 + 54 + 70, 820 - sg * 20)], 9)
    label(p, "NO VOICES", 330, INK, 110)
def s_birds(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=SKY)
    for k in range(7): bird(p, (k * 170 + t * 160) % 1300 - 100, 500 + (k % 3) * 160 + 20 * math.sin(t + k), 1.6, t + k)
    buildings(p, 1920)
    for k in range(7): bird(p, (k * 170 + t * 160) % 1300 - 100, 400 + (k % 3) * 140 + 20 * math.sin(t + k), 1.6, t + k)
def s_fridge(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(230, 225, 215)); rect(p, 240, 300, 840, 1650, (240, 245, 248), 9)
    for sy in (650, 1000, 1350): rect(p, 260, sy, 820, sy + 16, (200, 205, 210), 4)
    p.circle(400, 600, 50, fill=(130, 170, 90), w=5); p.circle(640, 950, 40, fill=(130, 170, 90), w=5)
    for k in range(3): fx = 540 + 120 * math.sin(t * 3 + k * 2); fy = 900 + 90 * math.cos(t * 4 + k); p.d.ellipse([(fx - 8) * SS, (fy - 8) * SS, (fx + 8) * SS, (fy + 8) * SS], fill=INK)
    label(p, "FOOD'S GONE", 200, (200, 40, 30), 100)
def s_tins(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(50, 45, 70)); glow(p.im, 700, 1200, 400, (255, 200, 120), 120)
    rect(p, 680, 1250, 720, 1400, (250, 245, 230), 5); p.poly([(690, 1250), (700, 1200 + 6 * math.sin(t * 9)), (710, 1250)], (255, 190, 60), 3)
    man(p, 400, 1700, 1.15, t, "sad", "hold")
    rect(p, 420, 1150 - 10 * abs(math.sin(t * 3)), 520, 1260 - 10 * abs(math.sin(t * 3)), (190, 190, 200), 6)
    for k in range(5): rect(p, 760 + k * 50, 1600 - (k % 2) * 60, 800 + k * 50, 1660 - (k % 2) * 60, (190, 190, 200), 5)
    label(p, "TINS & SNACKS", 260, (255, 255, 255), 96)
def s_petrol(p, t):
    sky_ground(p, 1200, (190, 200, 200), GROUND); rect(p, 120, 800, 380, 1500, (220, 60, 50), 8); rect(p, 160, 880, 340, 1050, (255, 255, 255), 5)
    p.text(250, 965, "FUEL", 54, INK); car(p, 720, 1600, 1.2, (90, 120, 200))
    man(p, 470, 1750, 1.0, t, "shock" if t > 1.0 else "calm", "hands_head" if t > 1.0 else "stand", look=(1, 0))
    if t > 0.6:
        for k in range(3): yy = 1430 - ((t * 60 + k * 50) % 150); p.circle(980 + k * 20, yy, 22, fill=(150, 150, 150), w=4)
    label(p, "PETROL GOES BAD", 250, (200, 40, 30), 86)
def s_nature(p, t):
    sky_ground(p, 1350, SKY, (110, 160, 80)); buildings(p, 1350, lights=0, overgrow=min(1, 0.2 + t / 3))
    label(p, "NATURE TAKES OVER", 230, (40, 110, 40), 84)
def s_cracks(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=ROAD); g = ease(t / 2.5)
    p.line([(100, 600), (380, 900), (300, 1200), (600, 1500), (560, 1900)], 10); p.line([(380, 900), (750, 1000), (900, 1300)], 8)
    for k, (gx, gy) in enumerate(((380, 900), (300, 1200), (600, 1500), (750, 1000), (900, 1300))):
        for b in range(4): p.line([(gx + b * 14 - 20, gy), (gx + b * 14 - 30 + 10 * math.sin(t * 2 + b), gy - (60 + 30 * b % 50) * g)], 7, (80, 160, 60))
def s_deer(p, t):
    sky_ground(p, 1150, SKY, ROAD); buildings(p, 1150, lights=0, overgrow=0.7)
    for k in range(5): rect(p, 80 + k * 180, 1600, 160 + k * 180, 1620, (255, 255, 255), 0)
    deer(p, lerp(-200, 700, t / 3.0), 1750, 1.3, t); deer(p, lerp(-500, 400, t / 3.0), 1600, 0.9, t + 1)
def s_fire(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(55, 60, 115)); rr = random.Random(2)
    for k in range(70): x, y = rr.uniform(0, W), rr.uniform(0, 1100); a = 0.5 + 0.5 * math.sin(t * 3 + k); p.d.ellipse([(x - 3) * SS, (y - 3) * SS, (x + 3) * SS, (y + 3) * SS], fill=(int(255 * a), int(255 * a), int(255 * a)))
    rect(p, -20, 1300, W + 20, H + 20, (130, 100, 80), 0); glow(p.im, 700, 1500, 450, (255, 170, 80), 180)
    man(p, 360, 1720, 1.1, t, "sad", "sit", look=(1, 0.3)); fire(p, 720, 1680, t, 1.8)
def s_lonely(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(30, 30, 60)); glow(p.im, 900, 1300, 500, (255, 160, 70), 140)
    head(p, 500, 1050, 430, "calm", (0.5, 0.2), (t % 3) < 0.15)
    for sg in (-1, 1): p.line([(500 + sg * 129 + 52 - 70, 810 + sg * 20), (500 + sg * 129 + 52 + 70, 790 - sg * 20)], 9)
    if t > 1.0: label(p, "ONE PERSON", 330, (255, 255, 255), 110); label(p, "TO TALK TO", 450, (255, 200, 80), 110)
def s_morning(p, t):
    sky_ground(p, 1300, (250, 200, 150), (200, 160, 100)); sun(p, 800, 900, 110, t)
    for k in range(3): p.line([(560 + k * 30, 1640), (700 + k * 20, 1600)], 12, (60, 50, 50))
    rect(p, 380, 1500, 760, 1600, (90, 140, 200), 7); head(p, 330, 1550, 110, "calm", blink=True)
    p.text(450, 1380, "z", 60); p.text(500, 1310, "z", 46)
    bz = 1 if t > 1.2 else 0; rect(p, 760 + math.sin(t * 60) * 8 * bz, 1600, 860 + math.sin(t * 60) * 8 * bz, 1650, (40, 40, 45), 6)
    if bz:
        for k in range(2): p.line([(740 - k * 30, 1580), (720 - k * 30, 1560)], 6); p.line([(880 + k * 30, 1580), (900 + k * 30, 1560)], 6)
        label(p, "BZZZ", 1180, (200, 40, 30), 110)
def s_phone2(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(250, 220, 170)); phone(p, 540, 960, 1.15, t, [("1 NEW", 96, (200, 40, 30)), ("MESSAGE", 96, (200, 40, 30))], buzz=1 if t < 1.0 else 0)
def s_hello(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(250, 220, 170)); phone(p, 540, 1050, 1.15, t, [])
    b = ease(t / 0.4); p.poly([(240, 820), (240 + 600 * b, 820), (240 + 600 * b, 1050), (300, 1050), (250, 1110), (260, 1050), (240, 1050)], (230, 232, 238), 6)
    if b >= 1: p.text(540, 935, '"Hello?"', 110, INK)
    if t > 0.8: head(p, 880, 520, 200, "shock", (-0.6, 0.6))
S = [("what if you woke", s_wake, 1.0, 1.08), ("and you were", s_earth, 1.0, 1.1), ("no alarm", s_clock, 1.1, 1.2), ("no traffic", s_window, 1.0, 1.08),
     ("your phone has", s_phone1, 1.12, 1.0), ("you step outside", s_outside, 1.0, 1.06), ("at first", s_jump, 1.05, 1.12), ("you walk into", s_shop, 1.0, 1.08),
     ("you drive a", s_car, 1.0, 1.0), ("nobody ever", s_shrug, 1.0, 1.08), ("but within a day", s_lights, 1.0, 1.1), ("power stations", s_power, 1.0, 1.08),
     ("then the silence", s_bench, 1.08, 1.0), ("no voices", s_sadface, 1.0, 1.1), ("just birds", s_birds, 1.0, 1.06), ("after a few weeks", s_fridge, 1.0, 1.1),
     ("you live on", s_tins, 1.0, 1.08), ("and within about", s_petrol, 1.08, 1.0), ("slowly nature", s_nature, 1.0, 1.08), ("grass cracks", s_cracks, 1.15, 1.0),
     ("deer walk", s_deer, 1.0, 1.05), ("and one night", s_fire, 1.0, 1.1), ("you realise", s_lonely, 1.0, 1.1), ("then the next", s_morning, 1.0, 1.08),
     ("one new message", s_phone2, 1.0, 1.15), ("hello", s_hello, 1.0, 1.08)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 4 or x[0][-1:] in '.,?!"' or x[0].endswith("..."): GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 58)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T).replace("...", "…")
    d = ImageDraw.Draw(o); d.text((W / 2, 1640), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i); p.im = im
    st[1](p, t)
    z = lerp(st[2], st[3], ease(u)); o = im.resize((W, H), Image.LANCZOS, box=(W * SS * (1 - 1 / z) / 2, H * SS * (1 - 1 / z) / 2, W * SS * (1 + 1 / z) / 2, H * SS * (1 + 1 / z) / 2))
    subtitle(o, T)
    return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END; T = s[0] + (nxt - s[0]) * 0.7
            tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        sh = Image.new("RGB", (180 * 9, 320 * 3)); [sh.paste(tl, (180 * (k % 9), 320 * (k // 9))) for k, tl in enumerate(tiles)]; sh.save("/home/claude/lp/review.png"); print(len(SHOTS), END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            T = fr / FPS; o = frame(T)
            if T > END - 0.4: o = Image.blend(Image.new("RGB", (W, H)), o, max(0, (END - T) / 0.4))
            pr.stdin.write(o.tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
