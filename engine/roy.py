"""Roy Sullivan: struck by lightning 7 times. Stickman marker style (shared helpers from juliane.py).
Owner rule: everything that moves goes LEFT TO RIGHT (faces right, travels right, background scrolls left)."""
import math, subprocess, sys, json, random, os
os.environ.setdefault("JDIR", "/home/claude/jul")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import juliane as J
from juliane import Pen, rect, bg, label, rgba, glow, flash, head, person, cloud, bolt, leaf, tree, canopy, water, house, lerp, ease, INK, RED, W, H, FPS, SS, G1, G2, G3, G4, BROWN, MARK
JOB = os.environ.get("RDIR", "/home/claude/roy")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.1
END = WORDS[-1][2] + 1.4
KHAKI, YEL, SKY, STORM, NIGHT = (196, 172, 112), (255, 226, 70), (130, 205, 240), (70, 76, 112), (34, 38, 70)
def roy(p, x, fy, s, t, face="calm", pose="stand", hair="ranger", **k): person(p, x, fy, s, t, face, pose, hair=hair, shirt=KHAKI, **k)
def sparks(p, x, y, r, t, n=7):
    rr = random.Random(int(t * 15))
    for k in range(n):
        a = rr.uniform(0, 2 * math.pi); r0 = r * rr.uniform(0.7, 1.1)
        pts = [(x + math.cos(a) * r0, y + math.sin(a) * r0)]
        for j in range(3): r0 += r * 0.15; pts.append((x + math.cos(a + rr.uniform(-0.25, 0.25)) * r0, y + math.sin(a + rr.uniform(-0.25, 0.25)) * r0))
        p.line(pts, 9); p.line(pts, 4, YEL)
def strike(p, x, y, t, t0=0.0, seed=1, top=-30):
    """bolt from the sky onto (x, y) starting at t0, with a white flash that fades"""
    if t0 <= t < t0 + 0.55 and int((t - t0) * 15) % 3 != 2: bolt(p, x + 160, top, x, y, seed + int(t * 6), 1.1)
    if t >= t0: flash(p, max(0, 0.7 - (t - t0) * 1.8))
def storm(p, t, col=STORM, rain=True):
    bg(p, col)
    for k in range(5): cloud(p, (k * 300 + t * 90) % 1500 - 200, 160 + (k % 3) * 170, 1.3, (110, 115, 140))
    if rain:
        for k in range(36): rx = (k * 97 + t * 80) % W; ry = (k * 211 + t * 1400) % H; p.line([(rx, ry), (rx + 12, ry + 60)], 4, (190, 200, 230))
def hills(p, base, t=0, col=(90, 130, 80), drift=0):
    pts = [(x, base - 120 - 90 * math.sin((x + drift) / 260) - 50 * math.sin((x + drift) / 110)) for x in range(-40, W + 80, 40)]
    p.poly(pts + [(W + 40, H + 40), (-40, H + 40)], col, 6)
def truck(p, x, y, s, t, col=(70, 120, 80)):   # faces RIGHT
    rect(p, x - 240 * s, y - 95 * s, x + 20 * s, y, col, 7)
    p.poly([(x + 20 * s, y - 175 * s), (x + 135 * s, y - 175 * s), (x + 180 * s, y - 100 * s), (x + 255 * s, y - 92 * s), (x + 255 * s, y), (x + 20 * s, y)], col, 7)
    p.poly([(x + 40 * s, y - 158 * s), (x + 122 * s, y - 158 * s), (x + 158 * s, y - 104 * s), (x + 40 * s, y - 104 * s)], (160, 215, 240), 5)
    p.circle(x + 245 * s, y - 60 * s, 16 * s, fill=(255, 240, 150), w=4)
    for wx in (-150, 160):
        p.circle(x + wx * s, y + 8 * s, 50 * s, fill=(50, 50, 55), w=6); a = t * 12
        p.line([(x + wx * s - math.cos(a) * 30 * s, y + 8 * s - math.sin(a) * 30 * s), (x + wx * s + math.cos(a) * 30 * s, y + 8 * s + math.sin(a) * 30 * s)], 5, (180, 180, 185))
def grumpy_cloud(p, x, y, s, t):
    cloud(p, x, y, s, (95, 98, 125))
    for sg in (-1, 1):
        ex = x + sg * 55 * s + 20 * s; p.circle(ex, y, 22 * s, w=5); p.d.ellipse([(ex + 6 * s - 9 * s) * SS, (y + 4 * s - 9 * s) * SS, (ex + 6 * s + 9 * s) * SS, (y + 4 * s + 9 * s) * SS], fill=INK)
        p.line([(ex - 32 * s, y - 40 * s - sg * 10 * s), (ex + 30 * s, y - 30 * s + sg * 10 * s)], 8)
    p.d.arc([(x - 20 * s) * SS, (y + 45 * s) * SS, (x + 70 * s) * SS, (y + 90 * s) * SS], 200, 340, fill=INK, width=int(8 * SS))
def bear(p, x, y, s, t, walk=True):   # faces RIGHT
    BR = (112, 72, 44); ph = t * 7 if walk else 0
    for lx, o in ((-110, 0), (-60, math.pi), (60, 0.6), (110, math.pi + 0.6)):
        fx = x + (lx + 26 * math.sin(ph + o)) * s; p.line([(x + lx * s, y - 120 * s), (fx, y)], 30 * s ** 0.5); p.line([(x + lx * s, y - 120 * s), (fx, y - 3)], 20 * s ** 0.5, BR)
    p.d.ellipse([(x - 170 * s) * SS, (y - 270 * s) * SS, (x + 150 * s) * SS, (y - 90 * s) * SS], fill=BR, outline=INK, width=int(7 * SS))
    hx, hy = x + 170 * s, y - 250 * s
    for ex in (-35, 35): p.circle(hx + ex * s, hy - 60 * s, 26 * s, fill=BR, w=6)
    p.circle(hx, hy, 72 * s, fill=BR, w=7); p.d.ellipse([(hx + 30 * s) * SS, (hy) * SS, (hx + 105 * s) * SS, (hy + 50 * s) * SS], fill=(200, 160, 110), outline=INK, width=int(5 * SS))
    p.d.ellipse([(hx + 88 * s) * SS, (hy + 8 * s) * SS, (hx + 108 * s) * SS, (hy + 26 * s) * SS], fill=INK)
    p.d.ellipse([(hx + 18 * s) * SS, (hy - 30 * s) * SS, (hx + 36 * s) * SS, (hy - 12 * s) * SS], fill=INK)
def fish(p, x, y, s, t, col=(150, 180, 200)):
    a = 0.4 * math.sin(t * 9)
    p.poly([(x - 50 * s, y), (x, y - 26 * s), (x + 45 * s, y), (x, y + 26 * s)], col, 5); p.poly([(x - 50 * s, y), (x - 85 * s, y - 25 * s + a * 20), (x - 85 * s, y + 25 * s + a * 20)], col, 5)
    p.d.ellipse([(x + 20 * s - 5) * SS, (y - 8 * s - 5) * SS, (x + 20 * s + 5) * SS, (y - 8 * s + 5) * SS], fill=INK)
def icons(p, n, y=300, lit_t=None):
    for k in range(7):
        x = 150 + k * 130; on = k < n; pop = 1.0
        if k == n - 1 and lit_t is not None: pop = 1 + 0.6 * max(0, 1 - lit_t * 3)
        sc = 1.0 * pop; c = YEL if on else (80, 84, 110)
        p.poly([(x + 10 * sc, y - 60 * sc), (x - 30 * sc, y + 8 * sc), (x - 2 * sc, y + 8 * sc), (x - 14 * sc, y + 62 * sc), (x + 34 * sc, y - 12 * sc), (x + 4 * sc, y - 12 * sc)], c, 6)
# ---------------------------------------------------------------- shots
def s_hook(p, t):   # frame 1: bolt hitting Roy, sparks, frizzed hair
    storm(p, t, (52, 56, 92))
    p.poly([(140, 1500), (940, 1500), (1040, H + 40), (40, H + 40)], KHAKI, 9); p.line([(540, 1500), (540, 1760)], 8)
    if int(t * 15) % 3 != 2: bolt(p, 760, -30, 560, 700, int(t * 6), 1.8)
    head(p, 540, 1130, 330, "shock", (0, -0.6), False, "frizz", INK, t=t)
    sparks(p, 540, 1130, 470, t, 10); flash(p, 0.3 * (int(t * 15) % 3 == 0))
    label(p, "STRUCK BY LIGHTNING", 200, (255, 255, 255), 72, 8); label(p, "7 TIMES", 330, YEL, 170, 9)
def s_survived(p, t):   # survived every single one: sooty, smoking, grinning
    bg(p, SKY); hills(p, 1450, col=(110, 160, 90))
    roy(p, 540, 1760, 1.1, t, "smile", "wave", hair="frizz")
    icons(p, 7, 330)
    label(p, "SURVIVED ALL 7", 520, RED, 110, 0)
def s_name(p, t):   # name card
    bg(p, (240, 225, 190)); p.circle(540, 820, 360, fill=(110, 160, 110), w=10)
    head(p, 540, 870, 240, "smile", (0, 0), ((t % 2.8) < 0.12), "ranger", INK)
    p.poly([(380, 1110), (700, 1110), (760, 1190), (320, 1190)], KHAKI, 8)
    rect(p, 80, 1290, 1000, 1560, (255, 255, 255), 9); g = ease(t / 0.5)
    p.text(540, 1370, "ROY", 130 * (0.8 + 0.2 * g), RED); p.text(540, 1490, "SULLIVAN", 120 * (0.8 + 0.2 * g), INK)
def s_ranger(p, t):   # park ranger in the Virginia mountains, walking right
    bg(p, SKY); hills(p, 1000, col=(120, 150, 170), drift=t * 30); hills(p, 1250, col=(90, 140, 90), drift=t * 70)
    for k in range(6): tree(p, (k * 260 - t * 160) % 1500 - 160, 1500, 380, 0.7, [G2, G3][k % 2])
    p.d.rectangle([0, 1500 * SS, W * SS, H * SS], fill=(150, 120, 80)); p.line([(0, 1500), (W, 1500)], 6)
    roy(p, 470, 1720, 1.0, t, "smile", "walk", look=(1, 0))
    rect(p, 760, 1250, 1010, 1400, (110, 80, 50), 7); p.line([(885, 1400), (885, 1520)], 12, BROWN); p.text(885, 1300, "PARK", 46, (255, 240, 200)); p.text(885, 1360, "RANGER", 46, (255, 240, 200))
    label(p, "VIRGINIA", 250, (40, 100, 50), 130)
def counter(n):
    def f(p, t):
        bg(p, NIGHT)
        for k in range(30): x, y = (k * 137) % W, (k * 271) % H; p.circle(x, y, 4, fill=(200, 200, 230), w=0)
        if t < 0.35: bolt(p, 700, -30, 540, 1250, n * 7, 1.6)
        icons(p, n, 1250, t)
        g = 1 + 0.25 * max(0, 1 - t * 4)
        p.text(540, 820, "STRIKE", 130 * g, (255, 255, 255), 8); p.text(540, 1010, str(n), 240 * g, YEL, 10)
        if t < 0.3: flash(p, 0.5 - t * 1.6)
    return f
def tower(p, x, base, s):
    for sg in (-1, 1): p.line([(x + sg * 130 * s, base), (x + sg * 75 * s, base - 700 * s)], 12, BROWN)
    for k in range(3): yy = base - 180 * s - k * 180 * s; w_ = 110 - k * 15; p.line([(x - w_ * s, yy), (x + w_ * s, yy - 150 * s)], 7, BROWN); p.line([(x + w_ * s, yy), (x - w_ * s, yy - 150 * s)], 7, BROWN)
    rect(p, x - 130 * s, base - 880 * s, x + 130 * s, base - 700 * s, (150, 100, 60), 7); rect(p, x - 100 * s, base - 850 * s, x + 100 * s, base - 760 * s, (40, 40, 50), 5)
    p.poly([(x - 170 * s, base - 870 * s), (x, base - 980 * s), (x + 170 * s, base - 870 * s)], (110, 70, 45), 7)
def s_tower(p, t):   # hiding in a fire tower in the storm
    storm(p, t); hills(p, 1450, col=(60, 90, 60))
    tower(p, 560, 1900, 1.7)
    head(p, 560 + 30 * math.sin(t * 2), 1900 - 1.7 * 795, 82, "shock", (1, 0), False, "ranger")
    label(p, "FIRE TOWER", 230, (255, 255, 255), 120, 8)
def s_leg(p, t):   # the bolt hits him: burns his leg
    storm(p, t, (52, 56, 92)); hills(p, 1450, col=(60, 90, 60))
    roy(p, 540, 1650, 1.15, t, "shock", "hands_head", hair="frizz" if t > 0.15 else "ranger")
    strike(p, 600, 1300, t, 0.0, 3)
    if t > 0.15:
        p.line([(590, 1440), (610, 1520), (600, 1600)], 16, (40, 30, 30)); p.line([(590, 1440), (610, 1520), (600, 1600)], 6, (255, 120, 40))
        for k in range(3): u = (t * 1.2 + k / 3) % 1; p.circle(640 + k * 20, 1500 - u * 260, 20 + 30 * u, fill=(150, 150, 150), w=4)
    label(p, "BURNS HIS LEG", 260, (255, 255, 255), 100, 8)
def s_shoe(p, t):   # a hole blown straight through his shoe
    bg(p, (60, 90, 60)); p.d.rectangle([0, 1250 * SS, W * SS, H * SS], fill=(110, 90, 60)); p.line([(0, 1250), (W, 1250)], 6)
    p.line([(420, 0), (420, 1000)], 26); p.line([(420, 0), (420, 1000)], 14, KHAKI)
    p.poly([(300, 960), (540, 960), (560, 1040), (880, 1110), (920, 1200), (900, 1270), (300, 1270)], (90, 60, 40), 9); p.line([(300, 1230), (900, 1230)], 6)
    hr = 62 + 6 * math.sin(t * 10); p.circle(700, 1080, hr + 14, fill=(255, 140, 40), w=0); p.circle(700, 1080, hr, fill=(30, 22, 22), w=6)
    for k in range(4): u = (t + k / 4) % 1; p.circle(700 + 40 * math.sin(k * 3 + t * 2), 990 - u * 420, 25 + 40 * u, fill=(150, 150, 150), w=4)
    label(p, "HOLE IN HIS SHOE", 300, (255, 255, 255), 100, 8)
def s_truck(p, t):   # strike 2: through the truck window on a mountain road (truck drives right)
    storm(p, t); hills(p, 1150, col=(60, 90, 60), drift=t * 200)
    p.d.rectangle([0, 1450 * SS, W * SS, H * SS], fill=(90, 90, 95)); p.line([(0, 1450), (W, 1450)], 7)
    for k in range(6): xx = (k * 260 - t * 900) % 1400 - 160; rect(p, xx, 1620, xx + 120, 1640, (240, 240, 240), 0)
    x = 470 + 20 * math.sin(t * 3); truck(p, x, 1600, 1.3, t)
    head(p, x + 105, 1430, 44, "shock" if t > 0.5 else "calm", (1, 0), False, "ranger")
    strike(p, x + 120, 1420, t, 0.5, 5)
    label(p, "THROUGH THE WINDOW", 260, (255, 255, 255), 74, 8)
def s_brows(p, t):   # close-up: his eyebrows... gone
    bg(p, (230, 210, 170)); gone = t > 0.55
    head(p, 540, 1000, 400, "shock" if gone else "calm", (0, -0.6) if gone else (0, 0), False, "ranger")
    if not gone:
        for sg in (-1, 1): bx = 540 + sg * 120 + 48; p.line([(bx - 70, 870), (bx + 70, 860)], 22)
    else:
        for sg in (-1, 1):
            bx = 540 + sg * 120 + 48; u = min(1, (t - 0.55) * 2)
            for k in range(3): p.circle(bx - 40 + k * 40, 860 - u * 150 - k * 20, 25 + 30 * u, fill=(160, 160, 160), w=4)
        label(p, "GONE.", 1620, RED, 170, 8)
    label(p, "HIS EYEBROWS?", 260, INK, 110)
def s_yard(p, t):   # strike 3: in his own front yard (transformer to shoulder)
    storm(p, t, (80, 90, 120), rain=False); p.d.rectangle([0, 1350 * SS, W * SS, H * SS], fill=(100, 150, 80)); p.line([(0, 1350), (W, 1350)], 6)
    house(p, 260, 1360, 2.0, (230, 220, 190))
    p.line([(900, 1360), (900, 500)], 16, BROWN); p.line([(780, 560), (1020, 560)], 12, BROWN); rect(p, 850, 620, 950, 760, (150, 150, 160), 6)
    roy(p, 640, 1700, 1.0, t, "shock" if t > 0.6 else "calm", "stand", look=(1, -0.5))
    if t > 0.4: strike(p, 900, 600, t, 0.4, 9)
    if 0.6 < t < 1.1: bolt(p, 880, 760, 700, 1235, int(t * 9), 0.7)
    if t > 0.7: sparks(p, 700, 1235, 90, t, 6)
    label(p, "HIS OWN FRONT YARD", 230, (255, 255, 255), 74, 8)
def station(p, t):
    bg(p, (150, 110, 75))
    for k in range(0, W, 90): p.line([(k, 0), (k, 1400)], 4, (120, 85, 55))
    rect(p, 640, 320, 1000, 760, (60, 70, 100), 9)
    for k in range(16): rx = 650 + (k * 47) % 340; ry = 330 + (k * 91 + t * 900) % 420; p.line([(rx, ry), (rx + 6, ry + 30)], 3, (180, 190, 220))
    p.line([(820, 320), (820, 760)], 8); rect(p, 120, 360, 480, 640, (235, 225, 190), 7); p.line([(160, 420), (300, 500), (420, 450)], 6, (60, 120, 60)); p.circle(330, 560, 24, fill=RED, w=4)
    p.d.rectangle([0, 1400 * SS, W * SS, H * SS], fill=(110, 80, 55)); p.line([(0, 1400), (W, 1400)], 6)
def s_station(p, t):   # strike 4: inside the ranger station
    station(p, t); roy(p, 540, 1650, 1.15, t, "calm", "stand", look=(1, 0))
    rect(p, 200, 1250, 900, 1330, (120, 80, 50), 8); rect(p, 240, 1330, 860, 1700, (100, 66, 42), 8)
    rect(p, 640, 1150, 800, 1250, (60, 60, 65), 6); p.circle(760, 1200, 16, fill=(90, 220, 90), w=3); p.line([(660, 1150), (640, 1060)], 5)
    label(p, "RANGER STATION", 220, (255, 255, 255), 96, 8)
def s_hairfire(p, t):   # ...and his hair catches fire
    station(p, t); strike(p, 540, 500, t, 0.0, 11, top=-30)
    head(p, 540, 1050, 380, "shock", (0, -0.7), False, "fire", INK, t=t)
    label(p, "HAIR ON FIRE", 1650, (255, 160, 40), 130, 8)
def s_follow(p, t):   # sure a storm cloud is following him
    bg(p, SKY); hills(p, 1350, col=(100, 150, 90)); p.d.rectangle([0, 1500 * SS, W * SS, H * SS], fill=(150, 120, 80))
    grumpy_cloud(p, 520 + 30 * math.sin(t * 2), 560, 1.5, t)
    for k in range(14): rx = 380 + (k * 37) % 300; ry = 680 + (k * 91 + t * 900) % 600; p.line([(rx, ry), (rx + 6, ry + 40)], 4, (120, 150, 200))
    roy(p, 560, 1720, 1.0, t, "sad", "stand", look=(-0.3, -1))
    label(p, "FOLLOWING HIM?", 230, INK, 92)
def s_drive(p, t):   # he drives away from it: truck right, cloud chasing from the left
    bg(p, SKY); hills(p, 1150, col=(100, 150, 90), drift=t * 260)
    p.d.rectangle([0, 1450 * SS, W * SS, H * SS], fill=(90, 90, 95)); p.line([(0, 1450), (W, 1450)], 7)
    for k in range(6): xx = (k * 260 - t * 1300) % 1400 - 160; rect(p, xx, 1620, xx + 120, 1640, (240, 240, 240), 0)
    truck(p, 640, 1600, 1.15, t * 1.6); head(p, 640 + 95, 1450, 40, "shock", (-1, 0), False, "ranger")
    for k in range(3): p.line([(330 - k * 70, 1500 + k * 30), (180 - k * 70, 1500 + k * 30)], 7)
    grumpy_cloud(p, 200 + 60 * t, 620 + 20 * math.sin(t * 3), 1.2, t)
    label(p, "DRIVES AWAY", 230, INK, 110)
def s_getout(p, t):   # gets out of his truck: cloud right above
    bg(p, (110, 130, 160)); hills(p, 1150, col=(90, 130, 80)); p.d.rectangle([0, 1450 * SS, W * SS, H * SS], fill=(90, 90, 95)); p.line([(0, 1450), (W, 1450)], 7)
    truck(p, 330, 1600, 1.15, 0); roy(p, lerp(620, 760, ease(t / 0.8)), 1720, 0.95, t, "calm", "walk", look=(1, 0))
    grumpy_cloud(p, lerp(400, 700, ease(t / 1.0)), 520, 1.4, t)
    label(p, "GETS OUT...", 230, (255, 255, 255), 110, 8)
def s_anyway(p, t):   # and it gets him anyway (strike 5)
    bg(p, (110, 130, 160)); hills(p, 1150, col=(90, 130, 80)); p.d.rectangle([0, 1450 * SS, W * SS, H * SS], fill=(90, 90, 95)); p.line([(0, 1450), (W, 1450)], 7)
    truck(p, 200, 1600, 1.0, 0); grumpy_cloud(p, 700, 420, 1.4, t)
    roy(p, 700, 1720, 1.15, t, "shock", "hands_head", hair="frizz", blinkok=False); strike(p, 700, 900, t, 0.05, 13, top=480)
    sparks(p, 700, 1250, 300, t)
    label(p, "STRIKE 5", 1780 - 1780 + 240, YEL, 150, 9)
def s_run(p, t):   # strike 6: he sees a cloud and runs (right), cloud chasing
    bg(p, SKY); hills(p, 1200, col=(100, 150, 90), drift=t * 300); p.d.rectangle([0, 1500 * SS, W * SS, H * SS], fill=(150, 120, 80)); p.line([(0, 1500), (W, 1500)], 6)
    for k in range(5): tree(p, (k * 300 - t * 500) % 1500 - 160, 1500, 330, 0.6, [G2, G3][k % 2])
    roy(p, 620, 1760, 1.05, t, "shock", "run", look=(1, 0), ph=0.5, blinkok=False)
    for k in range(3): p.line([(470 - k * 50, 1300 + k * 90), (320 - k * 50, 1300 + k * 90)], 7)
    grumpy_cloud(p, 230 + 80 * t, 540, 1.3, t)
    label(p, "HE RUNS", 230, INK, 130)
def s_caught(p, t):   # it still catches him
    bg(p, SKY); hills(p, 1200, col=(100, 150, 90)); p.d.rectangle([0, 1500 * SS, W * SS, H * SS], fill=(150, 120, 80)); p.line([(0, 1500), (W, 1500)], 6)
    grumpy_cloud(p, 640, 480, 1.4, t)
    roy(p, 640, 1760, 1.05, t, "shock", "hands_head", hair="frizz", blinkok=False); strike(p, 640, 1000, t, 0.0, 17, top=560); sparks(p, 640, 1350, 300, t)
    label(p, "CAUGHT HIM", 1790 - 1790 + 1700 - 1450, YEL, 120, 8)
def pond(p, t):
    bg(p, SKY); hills(p, 1100, col=(100, 150, 90)); p.d.rectangle([0, 1250 * SS, W * SS, H * SS], fill=(110, 160, 80)); p.line([(0, 1250), (W, 1250)], 6)
    pts = [(800 + math.cos(a / 30 * 2 * math.pi) * 340, 1640 + math.sin(a / 30 * 2 * math.pi) * 190) for a in range(30)]; p.poly(pts, (90, 160, 205), 7)
    for k in range(5): xx = 620 + (k * 97 + t * 60) % 300; p.line([(xx, 1560 + k * 40), (xx + 50, 1560 + k * 40)], 5, (220, 240, 250))
    tree(p, 120, 1250, 520, 0.9, G2)
def rod(p, x, fy, s, t, fishy=True):
    hx, hy = x + 190 * s, fy - 450 * s; tip = (hx + 330, hy - 300); p.line([(hx - 40, hy + 40), tip], 8, BROWN)
    ly = 1600 + 20 * math.sin(t * 4); p.line([tip, (tip[0] + 30, ly)], 3)
    if fishy: fish(p, tip[0] + 30, ly + 40, 1.0, t)
def s_fishing(p, t):   # strike 7: he's fishing
    pond(p, t); roy(p, 330, 1560, 1.0, t, "smile", "fish", look=(1, 0.5)); rod(p, 330, 1560, 1.0, t)
    label(p, "STRIKE 7", 250, YEL, 150, 9)
def s_fire2(p, t):   # hair on fire again
    pond(p, t); strike(p, 330, 800, t, 0.0, 19)
    roy(p, 330, 1560, 1.0, t, "shock", "fish", hair="fire", look=(0, -1)); rod(p, 330, 1560, 1.0, t)
    label(p, "ON FIRE. AGAIN.", 250, (255, 160, 40), 110, 8)
def s_bear(p, t):   # a bear walks up (left to right) to steal his fish
    pond(p, t); bx = lerp(-420, 40, ease(t / 1.4)); bear(p, bx, 1760, 0.85, t, walk=t < 1.4)
    roy(p, 420, 1560, 0.95, t, "shock", "fish", hair="fire", look=(-1, 0.4)); rod(p, 420, 1560, 0.95, t)
    p.circle(820, 1590, 2, fill=None, w=0)
    label(p, "A BEAR?!", 250, RED, 150, 8)
def s_bonk(p, t):   # Roy hits the bear with a stick
    pond(p, t); bear(p, 130, 1760, 0.95, t, walk=False)
    roy(p, 560, 1600, 1.0, t, "shock", "swing", hair="fire", look=(-1, 0), flip=-1)
    sw = min(1, t * 4); hx, hy = 560 - 160 * sw, 1600 - (700 - 330 * sw)
    p.line([(hx + 60, hy + 40), (hx - 220 + 90 * (1 - sw), hy - 180 * (1 - sw) + 120 * sw)], 18, BROWN)
    if t > 0.3:
        g = 1 + 0.3 * math.sin(t * 20); cx, cy = 420, 1300
        p.poly([(cx + math.cos(k * math.pi / 6) * (120 if k % 2 == 0 else 60) * g, cy + math.sin(k * math.pi / 6) * (120 if k % 2 == 0 else 60) * g) for k in range(12)], YEL, 6)
        p.text(cx, cy, "BONK", 56, RED)
    label(p, "WITH A STICK", 250, INK, 120)
def s_avoid(p, t):   # after that, people stopped standing next to him
    bg(p, (200, 220, 235)); p.d.rectangle([0, 1450 * SS, W * SS, H * SS], fill=(170, 170, 175)); p.line([(0, 1450), (W, 1450)], 6)
    for k in range(4): rect(p, 40 + k * 260, 700, 260 + k * 260, 1450, [(200, 170, 140), (170, 180, 200), (210, 190, 160), (180, 200, 170)][k], 6)
    roy(p, 260, 1720, 1.0, t, "sad", "stand", look=(1, 0))
    for k, px in enumerate((480, 650, 820)):
        person(p, px + t * 170, 1700, 0.85, t + k, "shock", "walk", look=(-1, 0), ph=k, shirt=[(200, 80, 60), (60, 120, 200), (230, 180, 60)][k], hair="short" if k != 1 else "long", hcol=(120, 80, 50))
    label(p, "NOBODY STANDS", 210, INK, 110); label(p, "NEAR ROY", 330, RED, 120)
def s_wife(p, t):   # wife hit hanging laundry, Roy right beside her
    bg(p, (110, 130, 160)); p.d.rectangle([0, 1300 * SS, W * SS, H * SS], fill=(110, 160, 80)); p.line([(0, 1300), (W, 1300)], 6)
    p.line([(80, 1320), (80, 700)], 12, BROWN); p.line([(1000, 1320), (1000, 700)], 12, BROWN); p.line([(80, 720), (540, 760), (1000, 720)], 5)
    for k, cx in enumerate((200, 330, 760, 880)): sw = 6 * math.sin(t * 3 + k); p.poly([(cx - 50, 745 + sw * 0.2), (cx + 50, 745), (cx + 55 + sw, 880), (cx - 55 + sw, 880)], [(220, 90, 90), (90, 140, 220), (240, 230, 220), (240, 200, 80)][k], 5)
    hit = t > 0.55
    person(p, 470, 1640, 0.95, t, "shock" if hit else "calm", "hands_head" if hit else "push", hair="frizz" if hit else "bun", hcol=(120, 74, 44), dress=(60, 150, 160), blinkok=not hit)
    roy(p, 740 + (25 if hit else 0), 1660, 0.95, t, "shock" if hit else "smile", "hands_head" if hit else "stand", look=(-1, 0))
    if hit: strike(p, 470, 1050, t, 0.55, 23)
    label(p, "EVEN HIS WIFE", 230, (255, 255, 255), 110, 8)
def s_end(p, t):   # would you stand next to Roy?
    bg(p, (240, 225, 190)); icons(p, 7, 1750 - 1750 + 1640)
    roy(p, 330, 1480, 1.05, t, "smile", "wave", hair="frizz")
    for k in range(10): a = k / 10 * 2 * math.pi; p.line([(760 + math.cos(a) * 160, 1050 + math.sin(a) * 300), (760 + math.cos(a + 0.2) * 160, 1050 + math.sin(a + 0.2) * 300)], 6, (150, 150, 150))
    p.text(760, 1050, "YOU?", 110 + 10 * math.sin(t * 5), RED)
    label(p, "WOULD YOU STAND", 230, INK, 100); label(p, "NEXT TO ROY?", 350, RED, 120)
S = [("this man", s_hook, 1.0, 1.1, 8), ("and survived", s_survived, 1.0, 1.08, 0), ("his name is", s_name, 1.0, 1.1, 0), ("a park ranger", s_ranger, 1.0, 1.06, 0),
     ("strike one", counter(1), 1.15, 1.0, 6), ("he's hiding", s_tower, 1.0, 1.1, 0), ("the bolt burns", s_leg, 1.0, 1.1, 12), ("and blows a", s_shoe, 1.0, 1.12, 0),
     ("strike two", counter(2), 1.15, 1.0, 6), ("it comes through", s_truck, 1.0, 1.06, 6), ("his eyebrows", s_brows, 1.0, 1.1, 0),
     ("strike three", counter(3), 1.15, 1.0, 6), ("he's standing", s_yard, 1.0, 1.08, 6), ("strike four", counter(4), 1.15, 1.0, 6), ("he's inside", s_station, 1.0, 1.08, 0),
     ("and his hair", s_hairfire, 1.0, 1.12, 10), ("by now", s_follow, 1.0, 1.1, 0), ("so he drives", s_drive, 1.0, 1.05, 0), ("gets out of", s_getout, 1.0, 1.06, 0),
     ("and it gets", s_anyway, 1.0, 1.1, 14), ("strike six", counter(6), 1.15, 1.0, 6), ("he sees a", s_run, 1.0, 1.05, 0), ("it still catches", s_caught, 1.0, 1.1, 14),
     ("strike seven", counter(7), 1.15, 1.0, 6), ("he's fishing", s_fishing, 1.0, 1.06, 0), ("his hair is", s_fire2, 1.0, 1.1, 10), ("and a bear", s_bear, 1.0, 1.06, 0),
     ("so roy hits", s_bonk, 1.0, 1.1, 8), ("after that", s_avoid, 1.0, 1.06, 0), ("even his wife", s_wife, 1.0, 1.08, 6), ("would you stand", s_end, 1.0, 1.08, 0)]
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
    ImageDraw.Draw(o).text((W / 2, 1840), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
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
    if t < 0.12 and i > 0: o = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), o, 0.55 + t / 0.12 * 0.45)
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
    elif sys.argv[1] == "motion":   # 3 frames per shot to check direction of travel
        rows = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            rows.append([frame(s[0] + (nxt - s[0]) * f).resize((135, 240)) for f in (0.15, 0.5, 0.9)])
        sh = Image.new("RGB", (135 * 3 * 4, 240 * ((len(rows) + 3) // 4)))
        for k, r in enumerate(rows):
            for j, tl in enumerate(r): sh.paste(tl, (135 * (3 * (k % 4) + j), 240 * (k // 4)))
        sh.save(f"{JOB}/motion.png")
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
