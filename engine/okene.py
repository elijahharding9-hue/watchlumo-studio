"""Harrison Okene: 3 days at the bottom of the ocean. Stickman marker style (helpers from juliane.py).
Rule 32 lane 'Impossible But True', test video 1. Owner rule: everything that moves goes LEFT TO RIGHT."""
import math, subprocess, sys, json, random, os
JOB = os.environ.setdefault("ODIR", "/home/claude/okene")
os.environ["JDIR"] = JOB
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import juliane as J
from juliane import Pen, rect, bg, label, rgba, glow, flash, head, person, cloud, lerp, ease, rot, INK, RED, W, H, FPS, SS, BROWN, MARK
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.1
END = WORDS[-1][2] + 1.5
SEA, DEEP, ABYSS, NIGHT = (40, 110, 160), (20, 60, 100), (8, 20, 40), (24, 30, 60)
YEL, SAND, HULL, TUGW = (255, 226, 70), (196, 170, 110), (200, 60, 50), (240, 236, 225)
SKIN_W, CYAN = (240, 240, 245), (120, 220, 255)
def harrison(p, x, fy, s, t, face="calm", pose="stand", **k):
    k.setdefault("shirt", (245, 245, 245)); person(p, x, fy, s, t, face, pose, hair="short", **k)
def chef_hat(p, x, y, r):
    p.poly([(x - r * 0.7, y - r * 0.75), (x + r * 0.7, y - r * 0.75), (x + r * 0.75, y - r * 1.15), (x - r * 0.75, y - r * 1.15)], (255, 255, 255), 6)
    for dx in (-0.45, 0, 0.45): p.circle(x + dx * r, y - r * 1.35, r * 0.38, fill=(255, 255, 255), w=6)
def bubbles(p, t, x0=0, x1=W, n=14, seed=2, y0=H):
    rr = random.Random(seed)
    for k in range(n):
        x = rr.uniform(x0, x1) + 12 * math.sin(t * 3 + k); sp = rr.uniform(160, 320); y = (rr.uniform(0, H) - t * sp) % (H + 100) - 50
        if y < y0: p.circle(x, y, rr.uniform(8, 20), fill=(200, 235, 255), w=4)
def tug(p, x, y, s, a=0.0, t=0):
    """tugboat facing RIGHT, origin at waterline centre, rotated by a"""
    f = rot(x, y, s, a)
    p.poly([f(-300, -40), f(320, -40), f(260, 70), f(-260, 70)], HULL, 7)
    p.poly([f(-300, -40), f(320, -40), f(310, -10), f(-295, -10)], (250, 250, 250), 5)
    p.poly([f(-150, -40), f(120, -40), f(120, -170), f(-150, -170)], TUGW, 7)
    p.poly([f(-40, -170), f(150, -170), f(150, -260), f(-40, -260)], TUGW, 7)
    for wx in (-110, -40, 30): q = f(wx, -110); p.circle(q[0], q[1], 20 * s, fill=(255, 230, 120) if math.cos(a) > 0 else (120, 190, 235), w=4)
    p.poly([f(10, -245), f(130, -245), f(130, -195), f(10, -195)], (120, 190, 235), 5)
    p.poly([f(-120, -170), f(-80, -170), f(-80, -300), f(-120, -300)], (40, 40, 45), 6)
    p.poly([f(-125, -300), f(-75, -300), f(-75, -280), f(-125, -280)], HULL, 4)
def waves(p, y, t, col=SEA, speed=220, amp=30):
    pts = [(x, y + amp * math.sin((x + t * speed) / 90)) for x in range(-40, W + 80, 30)]
    p.poly(pts + [(W + 40, H + 40), (-40, H + 40)], col, 7)
def seabed(p, y, t):
    pts = [(x, y + 25 * math.sin(x / 130)) for x in range(-40, W + 80, 40)]; p.poly(pts + [(W + 40, H + 40), (-40, H + 40)], SAND, 7)
    for k in range(5): sx = 90 + k * 230; p.line([(sx + 10 * math.sin(t * 2 + k + yy / 30), y - yy) for yy in range(0, 200, 25)], 9, (60, 140, 80))
def fish(p, x, y, s, t, col=(250, 180, 60)):   # faces RIGHT
    a = 0.4 * math.sin(t * 9)
    p.poly([(x + 50 * s, y), (x, y - 26 * s), (x - 45 * s, y), (x, y + 26 * s)], col, 5); p.poly([(x - 45 * s, y), (x - 85 * s, y - 25 * s + a * 20), (x - 85 * s, y + 25 * s + a * 20)], col, 5)
    p.d.ellipse([(x + 22 * s - 5) * SS, (y - 8 * s - 5) * SS, (x + 22 * s + 5) * SS, (y - 8 * s + 5) * SS], fill=INK)
def underwater(p, t, col=DEEP, rays=True):
    bg(p, col)
    if rays:
        d = rgba(p)
        for k, bx in enumerate((200, 560, 880)): sh = 40 * math.sin(t + k); d.polygon([((bx - 40 + sh) * SS, 0), ((bx + 60 + sh) * SS, 0), ((bx + 220) * SS, H * SS), ((bx + 20) * SS, H * SS)], fill=(200, 240, 255, 22))
def air_room(p, t, level, x0=120, x1=960, top=520, bot=1500, glowon=True):
    """upside-down compartment: dark room, water from the bottom up to `level`, air pocket above it."""
    rect(p, x0 - 40, top - 40, x1 + 40, bot + 40, (70, 70, 80), 9)
    rect(p, x0, top, x1, bot, (30, 36, 50), 7)
    if glowon: glow(p, 540, level - 60, 330, (120, 200, 255), 70)
    wl = [(x, level + 10 * math.sin((x + t * 90) / 70)) for x in range(x0, x1 + 1, 30)]
    p.poly(wl + [(x1, bot), (x0, bot)], (30, 90, 130), 6)
    # upside-down fittings: toilet + sink hanging from the 'ceiling' (old floor)
    p.poly([(x1 - 200, top), (x1 - 80, top), (x1 - 90, top + 90), (x1 - 190, top + 90)], (225, 225, 230), 6)
    p.circle(x1 - 140, top + 130, 55, fill=(225, 225, 230), w=6)
    rect(p, x0 + 40, top, x0 + 70, top + 160, (150, 150, 160), 5)
def hours_counter(p, n):
    rect(p, 700, 60, 1040, 190, (20, 20, 30), 7)
    p.text(870, 115, f"{int(n)} HOURS", 64, YEL)
def diver(p, x, y, s, t, beam=True):   # swims RIGHT, horizontal
    k = math.sin(t * 6)
    if beam:
        d = rgba(p); d.polygon([((x + 230 * s) * SS, (y - 20 * s) * SS), ((x + 900 * s) * SS, (y - 260 * s) * SS), ((x + 900 * s) * SS, (y + 240 * s) * SS)], fill=(255, 250, 200, 55))
    p.poly([(x - 200 * s, y - 70 * s), (x - 60 * s, y - 70 * s), (x - 60 * s, y - 20 * s), (x - 200 * s, y - 20 * s)], (230, 200, 60), 6)   # tank
    p.poly([(x - 230 * s, y - 25 * s), (x + 140 * s, y - 25 * s), (x + 140 * s, y + 35 * s), (x - 230 * s, y + 35 * s)], (40, 45, 55), 7)
    for sg in (-1, 1):
        lx = x - 230 * s; ly = y + 5 * s + sg * 12 * s; fx = lx - 150 * s; fy = ly + (k * sg) * 40 * s
        p.line([(lx, ly), (fx, fy)], 16 * s ** 0.5, (40, 45, 55)); p.poly([(fx, fy - 10 * s), (fx - 90 * s, fy - 30 * s + k * 15 * s), (fx - 90 * s, fy + 30 * s + k * 15 * s), (fx, fy + 10 * s)], (250, 200, 40), 4)
    p.line([(x + 100 * s, y), (x + 210 * s, y - 20 * s)], 14 * s ** 0.5, (40, 45, 55)); rect(p, x + 200 * s, y - 40 * s, x + 250 * s, y, (60, 60, 65), 4)
    p.circle(x + 200 * s, y - 70 * s, 70 * s, fill=(230, 200, 60), w=7); p.circle(x + 222 * s, y - 70 * s, 42 * s, fill=(150, 210, 240), w=6)
    p.d.ellipse([(x + 222 * s - 9 * s) * SS, (y - 78 * s - 9 * s) * SS, (x + 222 * s + 9 * s) * SS, (y - 78 * s + 9 * s) * SS], fill=INK)
    for b in range(3): u = (t * 1.5 + b / 3) % 1; p.circle(x + 200 * s + 20 * math.sin(b + t * 4), y - 160 * s - u * 300 * s, (8 + 10 * u) * s, fill=(200, 235, 255), w=3)
# ---------------------------------------------------------------- shots
def s_hook(p, t):   # frame 1: upside-down boat on the seabed, cutaway, him breathing in a glowing pocket
    underwater(p, t, ABYSS); seabed(p, 1640, t)
    level = 1220 + 6 * math.sin(t * 2)
    p.poly([(20, 560), (1060, 560), (980, 760), (100, 760)], HULL, 9); p.poly([(380, 560), (700, 560), (680, 600), (400, 600)], (60, 60, 65), 6)
    air_room(p, t, level, 110, 970, 760, 1600)
    head(p, 520, level - 130, 165, "shock", (0, -0.6), False, "short", t=t)
    for k in range(2): u = (t * 1.2 + k / 2) % 1; p.circle(650 + 40 * u, level - 160 - u * 120, 18 + 16 * u, fill=(220, 235, 245), w=4)
    bubbles(p, t, 0, 130, 5, 4); bubbles(p, t, 950, W, 5, 6)
    fish(p, (t * 160) % 1300 - 150, 1700, 0.8, t)
    hours_counter(p, min(60, t * 60))
    label(p, "3 DAYS", 290, YEL, 200, 10); label(p, "AT THE BOTTOM", 445, (255, 255, 255), 84, 8); label(p, "OF THE OCEAN", 525, (255, 255, 255), 84, 8)
def s_lived(p, t):   # big face, eyes snap open, AND LIVED
    underwater(p, t, (20, 70, 110)); bubbles(p, t, n=16)
    head(p, 540, 1000, 400, "closed" if t < 0.35 else "shock", (0, -0.4), False, "short")
    if t > 0.35:
        for k in range(8): a = k / 8 * 2 * math.pi; r0 = 450 + 25 * math.sin(t * 8); p.line([(540 + math.cos(a) * r0, 1000 + math.sin(a) * r0), (540 + math.cos(a) * (r0 + 70), 1000 + math.sin(a) * (r0 + 70))], 10, YEL)
    label(p, "AND LIVED", 330, YEL, 150, 9)
def s_true(p, t):   # TRUE STORY stamp slams onto a 2013 news page
    bg(p, (225, 215, 190)); rect(p, 120, 420, 960, 1560, (250, 248, 240), 8)
    p.text(540, 520, "THE DAILY NEWS", 70, INK); p.line([(160, 590), (920, 590)], 6)
    p.text(540, 680, "COOK FOUND ALIVE", 72, INK); p.text(540, 770, "IN SUNKEN TUG", 72, INK)
    for k in range(7): p.line([(170, 880 + k * 70), (910 - (k % 3) * 90, 880 + k * 70)], 8, (170, 170, 170))
    g = 1 + 1.6 * max(0, 1 - t * 5); f = rot(540, 1200, g, -0.2)
    p.poly([f(-330, -110), f(330, -110), f(330, 110), f(-330, 110)], None, 0)
    d = rgba(p); d.polygon([(f(*q)[0] * SS, f(*q)[1] * SS) for q in ((-330, -110), (330, -110), (330, 110), (-330, 110))], outline=(200, 30, 30, 255), width=int(16 * SS * g))
    cx, cy = f(0, 0); p.text(cx, cy, "TRUE STORY", 110 * g, RED)
    label(p, "2013", 300, RED, 150)
def s_clock(p, t):   # 4:50 in the morning, dark cabin, rough sea outside
    bg(p, NIGHT)
    rect(p, 180, 420, 900, 1000, (60, 70, 110), 9)
    p.d.rectangle([200 * SS, 440 * SS, 880 * SS, 980 * SS], fill=(20, 26, 50))
    waves(p, 760, t, (40, 80, 130), 260, 50); p.d.rectangle([0, 0, W * SS, 420 * SS], fill=NIGHT); p.d.rectangle([0, 1000 * SS, W * SS, H * SS], fill=(70, 60, 55))
    p.line([(180, 420), (900, 420), (900, 1000), (180, 1000), (180, 420)], 9)
    rect(p, 300, 1200, 780, 1500, (40, 40, 45), 9); p.text(540, 1350, "4:50", 200, (255, 80, 60) if int(t * 2) % 2 == 0 else (190, 60, 50))
    label(p, "AM", 1620, (255, 255, 255), 110, 8)
def s_cook(p, t):   # Harrison, the cook, stirring a pot in the galley
    bg(p, (235, 215, 180)); rect(p, -20, 1350, W + 20, H + 20, (150, 120, 90), 6)
    rect(p, 80, 1180, 1000, 1360, (180, 180, 185), 8); rect(p, 600, 1060, 860, 1180, (90, 90, 95), 7)
    for k in range(3): u = (t * 0.9 + k / 3) % 1; p.circle(730 + 20 * math.sin(u * 6 + k), 1020 - u * 300, 25 + 25 * u, fill=(240, 240, 240), w=4)
    harrison(p, 420, 1650, 1.0, t, "smile", "hold", look=(1, 0.3))
    chef_hat(p, 420, 1650 - 640, 120)
    p.line([(560, 1170), (700, 1080 + 20 * math.sin(t * 6))], 10, BROWN)
    rect(p, 140, 380, 940, 560, (255, 255, 255), 8); p.text(540, 470, "HARRISON", 120, RED)
    label(p, "THE COOK", 660, INK, 100)
def s_tug(p, t):   # the tugboat at night, ploughing right through big swells
    bg(p, NIGHT)
    for k in range(25): p.circle((k * 137) % W, (k * 71) % 700, 3, fill=(220, 220, 240), w=0)
    for k in range(3): cloud(p, (k * 420 - t * 120) % 1500 - 200, 300 + k * 90, 0.9, (60, 66, 100))
    a = 0.12 * math.sin(t * 2.2); y = 1150 + 30 * math.sin(t * 2.2)
    tug(p, 520 + 40 * t, y, 1.15, a, t)
    waves(p, 1180, t, (30, 70, 120), 380, 60)
    label(p, "A TUGBOAT", 250, (255, 255, 255), 120, 8)
def toilet_room(p, t, tilt=0.0):
    bg(p, (210, 225, 220))
    f = rot(540, 1100, 1.0, tilt)
    p.poly([f(-600, -900), f(600, -900), f(600, 500), f(-600, 500)], (210, 225, 220), 0)
    for k in range(-5, 6): p.line([f(k * 110, -900), f(k * 110, 500)], 3, (190, 205, 200))
    p.poly([f(-700, 500), f(700, 500), f(700, 1000), f(-700, 1000)], (150, 160, 170), 6)
    p.poly([f(170, 260), f(380, 260), f(360, 500), f(190, 500)], (245, 245, 250), 7); p.poly([f(150, 140), f(400, 140), f(400, 270), f(150, 270)], (245, 245, 250), 7)
    p.poly([f(-560, -300), f(-360, -300), f(-360, -80), f(-560, -80)], (40, 60, 80), 7)
    q = f(-460, -190); p.circle(q[0], q[1], 70, fill=(30, 50, 80), w=7)
    return f
def s_toilet(p, t):   # he's in the toilet (washing hands at the sink)
    f = toilet_room(p, t)
    harrison(p, 520, 1600, 1.0, t, "calm", "hold", look=(1, 0))
    label(p, "IN THE TOILET", 250, INK, 110)
def s_roll(p, t):   # the whole boat starts to roll: room tilts, he grabs his head
    a = 0.35 * math.sin(min(1, t * 1.2) * 1.4); f = toilet_room(p, t, a)
    harrison(p, 520 + 120 * a, 1600, 1.0, t, "shock", "hands_head", blinkok=False)
    for k in range(3): p.d.arc([(520 - 380 - k * 40) * SS, (1000 - 380 - k * 40) * SS, (520 + 380 + k * 40) * SS, (1000 + 380 + k * 40) * SS], 200 + k * 10, 250 + k * 10, fill=INK, width=8 * SS)
    label(p, "IT STARTS TO ROLL", 250, RED, 96, 0)
def s_smash(p, t):   # water smashes in through the door
    f = toilet_room(p, t, 0.35)
    lv = lerp(1900, 1250, ease(t / 1.2)); wl = [(x, lv + 30 * math.sin((x + t * 600) / 80)) for x in range(-40, W + 80, 30)]
    harrison(p, 540, 1650, 1.0, t, "shock", "jump", blinkok=False)
    p.poly(wl + [(W + 40, H + 40), (-40, H + 40)], (60, 140, 200), 7)
    for k in range(10): rr = random.Random(k); x = (rr.uniform(-100, 400) + t * 900) % 1300 - 100; y = rr.uniform(500, 1300); p.circle(x, y, rr.uniform(20, 45), fill=(170, 215, 245), w=5)
    p.poly([(-40, 560)] + [(lerp(0, 520, ease(t / 0.8)) * k / 10, 560 - 120 * math.sin(k / 10 * math.pi) + 15 * math.sin(t * 9 + k)) for k in range(11)] + [(lerp(0, 520, ease(t / 0.8)), 760), (-40, 1000)], (90, 170, 230), 7)
    label(p, "WATER SMASHES IN", 250, (255, 255, 255), 92, 8)
def s_flip(p, t):   # exterior: the boat flips upside down
    bg(p, NIGHT); a = lerp(0.1, math.pi, ease(t / 1.4))
    tug(p, 540, 1100, 1.2, a, t); waves(p, 1120, t, (30, 70, 120), 380, 60)
    for k in range(8): rr = random.Random(k + 3); x = 300 + rr.uniform(0, 500); y = 1100 - (t * 500 + rr.uniform(0, 200)) % 400; p.circle(x, y, 18, fill=(200, 230, 255), w=4)
    label(p, "UPSIDE DOWN", 260, (255, 255, 255), 130, 8)
def s_sink(p, t):   # sinks, depth counter rising, boat drifting down (and slightly right)
    underwater(p, t, lerp(0, 1, 0) and SEA or (24, 80, 130)); u = ease(t / 2.0)
    tug(p, 500 + 60 * u, lerp(500, 1250, u), 1.0, math.pi, t)
    bubbles(p, t, 300, 800, 16, 8)
    ft = int(lerp(0, 100, u)); rect(p, 60, 1600, 460, 1760, (20, 20, 30), 7); p.text(260, 1680, f"{ft} FT", 90, YEL)
    p.line([(1000, 300), (1000, 1700)], 6, (200, 230, 255)); p.circle(1000, lerp(300, 1700, u), 20, fill=RED, w=5)
    label(p, "DOWN...", 230, (255, 255, 255), 130, 8)
def s_seabed(p, t):   # lands on the seabed in a puff of sand; a fish swims past (right)
    underwater(p, t, (16, 56, 96)); seabed(p, 1480, t)
    land = min(1, t * 2.5); tug(p, 560, lerp(1150, 1400, land), 1.1, math.pi, t)
    if t > 0.4:
        u = min(1, (t - 0.4) * 1.5)
        for k in range(6): p.circle(560 + (k - 2.5) * 190 * (0.8 + u), 1530 - 30 * u * (k % 2 + 1), 30 + 30 * u, fill=(210, 190, 140), w=4)
    fish(p, -100 + t * 420, 700, 1.0, t); fish(p, -300 + t * 380, 850, 0.7, t, (240, 120, 160))
    label(p, "THE SEABED", 250, SAND, 130, 8)
def s_dark(p, t):   # pitch dark: only his eyes
    bg(p, (4, 6, 10)); blink = (t % 1.8) < 0.12
    for sg in (-1, 1):
        ex = 540 + sg * 120
        if blink: p.line([(ex - 60, 1000), (ex + 60, 1000)], 10, (230, 230, 230))
        else: p.circle(ex, 1000, 60, fill=(240, 240, 240), w=0); p.d.ellipse([(ex + 10 * math.sin(t * 2) - 22) * SS, (1000 - 22) * SS, (ex + 10 * math.sin(t * 2) + 22) * SS, (1000 + 22) * SS], fill=INK)
    label(p, "PITCH DARK", 300, (120, 120, 140), 120)
def s_pocket(p, t):   # he finds a tiny pocket of air against the ceiling
    underwater(p, t, ABYSS, rays=False); level = 1200
    air_room(p, t, level, 140, 940, 640, 1560, glowon=t > 0.3)
    y = lerp(level + 120, level - 95, ease(t / 0.6)); head(p, 520, y, 110, "shock", (0, -1), False, "short", t=t)
    pr = 230 + 10 * math.sin(t * 6); p.d.ellipse([(540 - pr) * SS, (level - 120 - pr * 0.6) * SS, (540 + pr) * SS, (level - 120 + pr * 0.6) * SS], outline=YEL, width=9 * SS)
    label(p, "A POCKET OF AIR", 330, CYAN, 104, 8)
def s_breathe(p, t):   # close: water at his chin, breathing hard
    underwater(p, t, ABYSS, rays=False); glow(p, 540, 800, 500, (120, 200, 255), 60)
    head(p, 540, 900, 330, "shock", (0, -0.3), False, "short")
    b = (math.sin(t * 5) + 1) / 2; p.circle(820, 1100 - 60 * b, 30 + 40 * b, fill=(220, 235, 245), w=5)
    wl = [(x, 1180 + 14 * math.sin((x + t * 120) / 60)) for x in range(-40, W + 80, 30)]; p.poly(wl + [(W + 40, H + 40), (-40, H + 40)], (30, 90, 130), 7)
    label(p, "JUST ENOUGH", 300, (255, 255, 255), 120, 8); label(p, "TO BREATHE", 430, CYAN, 120, 8)
def body_in_water(p, t, level, face="sad", shiver=0.0):
    x = 540 + shiver * math.sin(t * 40)
    harrison(p, x, 1820, 1.25, t, face, "tired", shirt=None, blinkok=face != "shock")
    p.poly([(x - 75, 1820 - 1.25 * 280), (x + 75, 1820 - 1.25 * 280), (x + 85, 1820 - 1.25 * 200), (x - 85, 1820 - 1.25 * 200)], (245, 245, 250), 6)
    wl = [(xx, level + 12 * math.sin((xx + t * 120) / 60)) for xx in range(-40, W + 80, 30)]
    d = rgba(p); d.polygon([(a * SS, b * SS) for a, b in wl + [(W + 40, H + 40), (-40, H + 40)]], fill=(40, 110, 160, 150)); p.line(wl, 6)
def s_underwear(p, t):   # in his underwear
    underwater(p, t, (20, 30, 50), rays=False); glow(p, 540, 700, 500, (120, 200, 255), 50)
    body_in_water(p, t, 1500, "sad")
    label(p, "IN HIS UNDERWEAR", 250, (255, 255, 255), 96, 8)
def s_freeze(p, t):   # freezing: shivers, frost, thermometer low
    underwater(p, t, (20, 30, 50), rays=False)
    body_in_water(p, t, 1450, "sad", shiver=6)
    for k in range(10): rr = random.Random(k); x, y = rr.uniform(60, 1020), rr.uniform(500, 1300); a = t * 0.5 + k
    for k in range(8):
        rr = random.Random(k); x, y = rr.uniform(80, 1000), rr.uniform(450, 1300)
        for j in range(3): aa = j * math.pi / 3; p.line([(x - 22 * math.cos(aa), y - 22 * math.sin(aa)), (x + 22 * math.cos(aa), y + 22 * math.sin(aa))], 5, (220, 240, 255))
    rect(p, 900, 700, 960, 1200, (255, 255, 255), 6); p.circle(930, 1240, 50, fill=(60, 130, 230), w=6); rect(p, 915, 1050 + 20 * math.sin(t * 3), 945, 1200, (60, 130, 230), 0)
    label(p, "FREEZING", 250, (180, 230, 255), 150, 8)
def s_soda(p, t):   # a few cans of soda bobbing; he grabs one
    underwater(p, t, (20, 30, 50), rays=False); glow(p, 540, 900, 500, (120, 200, 255), 50)
    lv = 1150; wl = [(x, lv + 12 * math.sin((x + t * 120) / 60)) for x in range(-40, W + 80, 30)]; p.poly(wl + [(W + 40, H + 40), (-40, H + 40)], (30, 90, 130), 6)
    for k, cx in enumerate((220, 400, 860)):
        b = 10 * math.sin(t * 3 + k); f = rot(cx, lv - 20 + b, 1.0, 0.3 * math.sin(t * 2 + k))
        p.poly([f(-38, -80), f(38, -80), f(38, 80), f(-38, 80)], [(210, 40, 40), (60, 140, 220), (90, 180, 80)][k], 6); p.poly([f(-38, -30), f(38, -30), f(38, 20), f(-38, 20)], (255, 255, 255), 0)
    hx = lerp(1100, 700, ease(t / 0.8)); p.line([(hx + 400, 900), (hx + 80, 1080)], 18); p.circle(hx + 40, 1100, 45)
    label(p, "A FEW CANS OF SODA", 280, YEL, 92, 8)
    label(p, "THAT'S ALL", 400, (255, 255, 255), 90, 8)
def s_hours(p, t):   # the hours crawl by: clock hands spinning
    bg(p, (14, 18, 30)); c = (540, 1000); p.circle(*c, 380, fill=(240, 236, 225), w=12)
    for k in range(12): a = k / 12 * 2 * math.pi; p.line([(c[0] + math.cos(a) * 330, c[1] + math.sin(a) * 330), (c[0] + math.cos(a) * 360, c[1] + math.sin(a) * 360)], 9)
    a1 = t * 6; a2 = t * 0.5
    p.line([c, (c[0] + math.sin(a1) * 300, c[1] - math.cos(a1) * 300)], 12); p.line([c, (c[0] + math.sin(a2) * 200, c[1] - math.cos(a2) * 200)], 18, RED)
    label(p, "HOURS CRAWL BY", 380, (255, 255, 255), 100, 8)
def s_rise(p, t):   # the water creeps higher: up to his chin
    underwater(p, t, ABYSS, rays=False)
    level = lerp(1300, 1080, ease(t / 1.6)); air_room(p, t, level, 140, 940, 640, 1560)
    head(p, 520, 1000, 110, "shock", (0, 1), False, "short", t=t)
    wl = [(x, level + 10 * math.sin((x + t * 90) / 70)) for x in range(140, 941, 30)]; p.poly(wl + [(940, 1560), (140, 1560)], (30, 90, 130), 6)
    for k in range(3): ay = level - 20 - k * 40 - (t * 60 % 40); p.poly([(990, ay), (1040, ay + 40), (940, ay + 40)], YEL, 4)
    label(p, "THE WATER", 300, (255, 255, 255), 110, 8); label(p, "CREEPS HIGHER", 430, RED, 110, 8)
def s_sixty(p, t):   # after sixty hours
    bg(p, (6, 10, 20)); g = 1 + 0.3 * max(0, 1 - t * 3)
    p.text(540, 900, "60", 420 * g, YEL, 12); p.text(540, 1200, "HOURS", 160, (255, 255, 255), 8)
    for k in range(12): a = k / 12 * 2 * math.pi + t * 0.3; p.circle(540 + math.cos(a) * 520, 1000 + math.sin(a) * 520, 10, fill=(80, 80, 110), w=0)
def s_light(p, t):   # a light appears in the black water
    bg(p, (4, 8, 16)); r = lerp(40, 380, ease(t / 1.0))
    glow(p, 540, 900, r * 2.2, (255, 250, 200), 140); p.circle(540, 900, r * 0.25, fill=(255, 252, 220), w=0)
    for k in range(10): a = k / 10 * 2 * math.pi; p.line([(540 + math.cos(a) * r * 0.5, 900 + math.sin(a) * r * 0.5), (540 + math.cos(a) * r, 900 + math.sin(a) * r)], 6, (255, 240, 170))
    label(p, "A LIGHT", 1500, YEL, 170, 9)
def s_diver(p, t):   # a diver swims in from the left (moving right), torch beam ahead
    underwater(p, t, (10, 30, 56)); seabed(p, 1620, t)
    tug(p, 900, 1450, 0.9, math.pi, t)
    diver(p, lerp(-200, 360, ease(t / 1.6)), 1000, 1.0, t)
    label(p, "A DIVER", 250, YEL, 140, 8); label(p, "SENT FOR BODIES", 390, (255, 255, 255), 96, 8)
def s_hand(p, t):   # diver's POV: torch circle finds a hand in the murk
    bg(p, (4, 8, 16)); cx = 560 + 40 * math.sin(t * 1.5); cy = 980
    m = Image.new("L", p.im.size, 0); ImageDraw.Draw(m).ellipse([(cx - 420) * SS, (cy - 420) * SS, (cx + 420) * SS, (cy + 420) * SS], fill=255)
    lay = Image.new("RGB", p.im.size, (40, 90, 110)); lp = Pen(lay, 5)
    wig = 10 * math.sin(t * 6)
    lp.line([(1100, 1150), (640, 1000)], 90); lp.line([(1100, 1150), (640, 1000)], 66, (90, 70, 60))
    lp.circle(600, 990, 115, fill=(90, 70, 60), w=9)
    for k, (dx, dy) in enumerate(((-150, -170), (-230, -80), (-235, 20), (-200, 110), (-30, -200))): lp.line([(560, 990), (560 + dx + wig * (k % 2), 990 + dy)], 50); lp.line([(560, 990), (560 + dx + wig * (k % 2), 990 + dy)], 30, (90, 70, 60))
    p.im.paste(lay, (0, 0), m); p.d = ImageDraw.Draw(p.im)
    label(p, "A HAND", 300, (255, 255, 255), 150, 8)
def big_arms(p, t, gx, hx, sh=0, grab=False):
    p.line([(-200, 1120 + sh), (gx, 1020 + sh)], 130); p.line([(-200, 1120 + sh), (gx, 1020 + sh)], 100, (40, 45, 55))
    p.circle(gx + 60, 1010 + sh, 120, fill=(250, 200, 40), w=10)
    p.line([(1300, 1100 + sh), (hx, 1000 + sh)], 80); p.line([(1300, 1100 + sh), (hx, 1000 + sh)], 56, (90, 70, 60)); p.circle(hx - 20, 1000 + sh, 85, fill=(90, 70, 60), w=9)
    for k in range(4):
        if grab: pts = [(hx - 40, 960 + k * 30 + sh), (gx + 60, 900 + k * 60 + sh), (gx - 10, 950 + k * 45 + sh)]
        else: pts = [(hx - 60, 960 + k * 30 + sh), (hx - 160, 930 + k * 40 + sh)]
        p.line(pts, 44); p.line(pts, 26, (90, 70, 60))
def s_reach(p, t):   # the diver's glove reaches toward the hand (left to right)
    bg(p, (30, 70, 90)); bubbles(p, t, n=10)
    big_arms(p, t, lerp(-60, 300, ease(t / 1.0)), 820)
    label(p, "HE REACHES...", 300, (255, 255, 255), 110, 8)
def s_grab(p, t):   # the hand GRABS him back
    bg(p, (30, 70, 90)); bubbles(p, t, n=20, seed=9)
    sh = 22 * math.sin(t * 50) * max(0, 1 - t)
    big_arms(p, t, 400, 680, sh, grab=True)
    flash(p, max(0, 0.7 - t * 2.5))
    g = 1 + 0.4 * max(0, 1 - t * 4); label(p, "IT GRABS HIM", 330, YEL, 120 * g, 9); label(p, "BACK", 500, RED, 190 * g, 10)
def s_scream(p, t):   # diver's face behind the mask: pure shock
    bg(p, (30, 70, 90)); bubbles(p, t, n=24, seed=11)
    p.circle(540, 1000, 440, fill=(230, 200, 60), w=12); p.circle(540, 1000, 330, fill=(150, 210, 240), w=10)
    head(p, 540, 1000, 250, "shock", (0, 0), False, "short")
    for k in range(4): u = (t * 2 + k / 4) % 1; p.circle(540 + 60 * math.sin(k * 2), 600 - u * 500, 30 + 30 * u, fill=(220, 240, 255), w=5)
    label(p, "HE'S ALIVE!", 1650, YEL, 150, 9)
def s_years(p, t):   # two years later: calendar flips 2013 -> 2015
    bg(p, (230, 240, 245)); rect(p, 240, 600, 840, 1300, (255, 255, 255), 9); rect(p, 240, 600, 840, 780, RED, 9)
    yr = 2013 + min(2, int(t * 3)); g = 1 + 0.25 * max(0, 1 - (t * 3 % 1) * 4)
    p.text(540, 1040, str(yr), 200 * g, INK)
    for k in range(2): p.circle(380 + k * 320, 600, 26, fill=(200, 200, 200), w=6)
    label(p, "2 YEARS LATER", 360, INK, 110)
def s_diverhim(p, t):   # Harrison in a dive suit holding his diver certificate, waving
    bg(p, SKY := (130, 205, 240)); waves(p, 1350, t, SEA, 120, 25)
    rect(p, -20, 1500, W + 20, H + 20, (150, 110, 70), 7)
    harrison(p, 400, 1760, 1.05, t, "smile", "wave", shirt=(40, 45, 55))
    rect(p, 600, 1100, 1000, 1400, (255, 250, 230), 8); p.text(800, 1170, "CERTIFIED", 52, INK); p.text(800, 1250, "DIVER", 80, RED); p.line([(660, 1340), (940, 1340)], 5)
    label(p, "HARRISON", 230, INK, 120); label(p, "BECAME A DIVER", 360, RED, 104)
def s_end(p, t):   # would you ever go back in the water? (loops back to the ocean)
    bg(p, (130, 205, 240)); waves(p, 1150, t, SEA, 150, 30)
    underwater_y = 1150
    for k in range(3): fish(p, (k * 400 + t * 200) % 1400 - 200, 1450 + k * 120, 0.9, t)
    rect(p, -20, 1050, 420, 1150, (150, 110, 70), 7)
    person(p, 260, 1050, 0.75, t, "shock", "stand", look=(1, 1), hair="curly", shirt=(226, 92, 52))
    p.text(760, 750, "YOU?", 140 + 10 * math.sin(t * 5), RED, 6)
    label(p, "WOULD YOU EVER", 230, INK, 100); label(p, "GO BACK IN?", 360, RED, 130)
S = [("he spent three", s_hook, 1.12, 1.0, 0), ("and lived", s_lived, 1.0, 1.1, 8), ("and this really", s_true, 1.0, 1.06, 10),
     ("it's four fifty", s_clock, 1.0, 1.08, 0), ("harrison is the", s_cook, 1.0, 1.06, 0), ("on a tugboat", s_tug, 1.0, 1.06, 0),
     ("and he's in", s_toilet, 1.0, 1.06, 0), ("the whole boat", s_roll, 1.0, 1.08, 6), ("water smashes in", s_smash, 1.0, 1.1, 14),
     ("the boat flips", s_flip, 1.0, 1.06, 8), ("and sinks a", s_sink, 1.0, 1.06, 0), ("to the seabed", s_seabed, 1.0, 1.08, 10),
     ("in the pitch", s_dark, 1.0, 1.1, 0), ("he finds a", s_pocket, 1.0, 1.08, 0), ("just enough to", s_breathe, 1.0, 1.1, 0),
     ("he's in his", s_underwear, 1.0, 1.06, 0), ("it's freezing", s_freeze, 1.0, 1.08, 4), ("all he has", s_soda, 1.0, 1.06, 0),
     ("the hours crawl", s_hours, 1.0, 1.06, 0), ("the water creeps", s_rise, 1.0, 1.08, 0), ("then after sixty", s_sixty, 1.15, 1.0, 6),
     ("a light", s_light, 1.0, 1.1, 0), ("a diver sent", s_diver, 1.0, 1.05, 0), ("the diver sees", s_hand, 1.0, 1.08, 0),
     ("and reaches for", s_reach, 1.0, 1.08, 0), ("and the hand", s_grab, 1.0, 1.12, 18), ("him back", s_scream, 1.0, 1.08, 6),
     ("two years later", s_years, 1.0, 1.06, 0), ("harrison became a", s_diverhim, 1.0, 1.06, 0), ("would you ever", s_end, 1.0, 1.06, 0)]
COUNTER = (at("he finds a"), at("then after sixty"))
def _shot_t(i, s):
    if i == 0: return 0.0
    try: return at(s[0])
    except IndexError: print("MISSING PHRASE", s[0]); return None
SHOTS = [(tt,) + s[1:] for i, s in enumerate(S) if (tt := _shot_t(i, s)) is not None]
SHOTS.sort(key=lambda x: x[0])
GROUPS = []; cur = []
for i, x in enumerate(WORDS):
    cur.append(i)
    if len(cur) >= 4 or x[0][-1:] in '.,?!":': GROUPS.append(cur); cur = []
if cur: GROUPS.append(cur)
SUBF = ImageFont.truetype(MARK, 58)
def subtitle(o, T):
    if T < 2.2: return   # the hook text carries the first 2s
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    txt = " ".join(WORDS[i][0] for i in g if WORDS[i][1] - 0.08 <= T)
    ImageDraw.Draw(o).text((W / 2, 1840), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i)
    st[1](p, t)
    if COUNTER[0] <= T < COUNTER[1] and st[1] not in (s_dark,):
        hours_counter(p, lerp(1, 59, (T - COUNTER[0]) / (COUNTER[1] - COUNTER[0])))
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
    elif sys.argv[1] == "motion":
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
            if T > END - 1.2: o = Image.blend(Image.new("RGB", (W, H)), o, max(0, (END - T) / 1.2))
            pr.stdin.write(o.tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
