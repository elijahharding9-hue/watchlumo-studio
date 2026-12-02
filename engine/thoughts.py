"""What if you could hear 1,000,000 thoughts? Stickman style, Stickadox formula."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFont
import stick_demo as sdm
import last_person as lp
from stick_demo import Pen, sun, INK, MARK, W, H, FPS, SS
from last_person import rect, buildings, phone, glow, lerp, ease, SKY, GROUND, ROAD
WORDS = json.load(open("/home/claude/th/words.json"))
WS = [x[0].lower().strip('.,?!"') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.1
END = WORDS[-1][2] + 1.3
# ---------------------------------------------------------------- heads with different hair so every character is recognisable
HAIR = ["curly"]
def myhead(p, x, y, r, face="calm", look=(0, 0), blink=False):
    st = HAIR[0]
    if st == "pony": p.circle(x - r * 1.0, y - r * 0.1, r * 0.45, fill=(110, 70, 40), w=5)
    p.circle(x, y, r)
    if st == "curly": sdm.hair(p, x, y, r)
    elif st in ("straight", "pony", "grey"):
        col = {"straight": (60, 40, 30), "pony": (110, 70, 40), "grey": (190, 190, 190)}[st]
        p.d.chord([(x - r * 1.05) * SS, (y - r * 1.1) * SS, (x + r * 1.05) * SS, (y + r * 0.35) * SS], 180, 360, fill=col, outline=INK, width=int(5 * SS))
    elif st == "cap":
        p.d.chord([(x - r * 1.05) * SS, (y - r * 1.15) * SS, (x + r * 1.05) * SS, (y + r * 0.25) * SS], 180, 360, fill=(40, 90, 200), outline=INK, width=int(5 * SS))
        p.line([(x - r * 0.2, y - r * 0.45), (x + r * 1.5, y - r * 0.45)], 12 * r / 120, (40, 90, 200))
    # face (same as stick_demo.head minus the hair)
    for sg in (-1, 1):
        ex, ey = x + sg * r * 0.3 + r * 0.12, y + r * 0.05; er = r * (0.2 if face == "shock" else 0.16)
        if blink: p.line([(ex - er, ey), (ex + er, ey)], 6); continue
        p.circle(ex, ey, er, w=5); pr = er * (0.35 if face == "shock" else 0.5)
        p.d.ellipse([(ex + look[0] * er * 0.4 - pr) * SS, (ey + look[1] * er * 0.4 - pr) * SS, (ex + look[0] * er * 0.4 + pr) * SS, (ey + look[1] * er * 0.4 + pr) * SS], fill=INK)
    if st == "grey":
        for sg in (-1, 1): p.circle(x + sg * r * 0.3 + r * 0.12, y + r * 0.05, r * 0.24, fill=None, w=4) if False else p.d.ellipse([(x + sg * r * 0.3 + r * 0.12 - r * 0.25) * SS, (y + r * 0.05 - r * 0.25) * SS, (x + sg * r * 0.3 + r * 0.12 + r * 0.25) * SS, (y + r * 0.05 + r * 0.25) * SS], outline=INK, width=int(5 * SS))
    mx, my = x + r * 0.12, y + r * 0.5
    if face == "shock": p.circle(mx, my, r * 0.13, fill=INK, w=4)
    elif face == "smile": p.d.arc([(mx - r * 0.25) * SS, (my - r * 0.2) * SS, (mx + r * 0.25) * SS, (my + r * 0.12) * SS], 20, 160, fill=INK, width=6 * SS)
    elif face == "shout": p.d.ellipse([(mx - r * 0.22) * SS, (my - r * 0.15) * SS, (mx + r * 0.22) * SS, (my + r * 0.25) * SS], fill=(150, 30, 30), outline=INK, width=int(5 * SS))
    elif face == "sad": p.d.arc([(mx - r * 0.22) * SS, (my - r * 0.02) * SS, (mx + r * 0.22) * SS, (my + r * 0.3) * SS], 200, 340, fill=INK, width=6 * SS)
    else: p.line([(mx - r * 0.15, my), (mx + r * 0.15, my - r * 0.02)], 6)
    if face in ("shock", "shout", "sad", "worried"):
        for sg in (-1, 1): p.line([(x + sg * r * 0.3 + r * 0.12 - r * 0.16, y - r * 0.38 + (sg * r * 0.08 if face in ("sad", "worried") else 0)), (x + sg * r * 0.3 + r * 0.12 + r * 0.16, y - r * 0.42 - (sg * r * 0.08 if face in ("sad", "worried") else sg * r * 0.05))], 6)
lp.head = myhead
def man(p, x, fy, s, t, face="calm", pose="stand", look=(0, 0), ph=0, flip=1, hair="curly"):
    HAIR[0] = hair; lp.man(p, x, fy, s, t, face, pose, look, ph, flip); HAIR[0] = "curly"
def head(p, x, y, r, face="calm", look=(0, 0), blink=False, hair="curly"):
    HAIR[0] = hair; myhead(p, x, y, r, face, look, blink); HAIR[0] = "curly"
# ---------------------------------------------------------------- thought bubbles
BF = {}
def bubble(p, x, y, txt, sz=48, tail=None, col=(255, 255, 255), tcol=INK, pop=1.0):
    if pop <= 0: return
    f = BF.setdefault(sz, ImageFont.truetype(MARK, int(sz * SS * pop)))
    f = ImageFont.truetype(MARK, max(4, int(sz * SS * pop)))
    tw = p.d.textlength(txt, font=f) / SS; w2, h2 = tw / 2 + 40 * pop, sz * 0.9 * pop + 20
    pts = [(x + math.cos(a / 18 * 2 * math.pi) * (w2 + 10 * math.sin(a * 2.3)), y + math.sin(a / 18 * 2 * math.pi) * (h2 + 8 * math.cos(a * 1.7))) for a in range(18)]
    p.poly(pts, col, 6)
    if tail:
        for k, rr in enumerate((18, 12)): p.circle(lerp(x, tail[0], 0.55 + k * 0.25), lerp(y + h2, tail[1], 0.55 + k * 0.25), rr, fill=col, w=4)
    p.d.text((x * SS, y * SS), txt, font=f, fill=tcol, anchor="mm")
def card(p, txt, y=300, col=(200, 40, 30), sz=130, bg=None):
    if bg: rect(p, 140, y - sz * 0.75, 940, y + sz * 0.75, bg, 8)
    p.text(540, y, txt, sz, col)
def pop_in(t, d=0.2): return ease(t / d)
def room(p, col=(240, 222, 190), floor=(170, 120, 80), fy=1450):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=col); rect(p, -20, fy, W + 20, H + 20, floor, 6)
def street(p, horizon=1150):
    sdm.sky_ground(p, horizon, SKY, ROAD); buildings(p, horizon)
def lorry(p, x, y, s):
    p.poly([(x - 330 * s, y - 330 * s), (x + 120 * s, y - 330 * s), (x + 120 * s, y), (x - 330 * s, y)], (235, 235, 240), 8)
    p.poly([(x + 120 * s, y - 230 * s), (x + 260 * s, y - 230 * s), (x + 320 * s, y - 120 * s), (x + 320 * s, y), (x + 120 * s, y)], (220, 60, 50), 8)
    p.poly([(x + 150 * s, y - 210 * s), (x + 250 * s, y - 210 * s), (x + 290 * s, y - 130 * s), (x + 150 * s, y - 130 * s)], (170, 220, 245), 5)
    for wx in (-250, -100, 220): p.circle(x + wx * s, y + 20 * s, 55 * s, fill=(50, 50, 55), w=6)
# ---------------------------------------------------------------- shots
def s_wake(p, t):
    room(p); rect(p, 600, 300, 1000, 900, (150, 215, 245), 8)
    man(p, 360, 1440, 1.0, t, "shock" if t > 1.0 else "calm", "hands_head" if t > 1.4 else "stand", look=(0.5, -0.5))
    rect(p, 80, 1210, 760, 1470, (90, 140, 200), 7)
    for k, (bx, by, tx) in enumerate(((700, 1080, "...milk?"), (250, 420, "late again"), (820, 230, "is it Friday?"), (300, 650, "cat ate it"))):
        bubble(p, bx, by, tx, 44, pop=pop_in(t - 0.6 - k * 0.35))
def s_not(p, t, txt, sz=150):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(250, 235, 200)); card(p, txt, 900, INK, sz * (1 + 0.05 * t))
def s_not1(p, t):
    s_not(p, t, "NOT 1"); man(p, 540, 1750, 0.8, t, "calm", "stand")
def s_not100(p, t):
    s_not(p, t, "NOT 100")
    for k in range(10): man(p, 80 + k * 102, 1750 - (k % 2) * 40, 0.35, t, "calm", "stand", ph=k, hair=["straight", "curly", "pony", "cap", "grey"][k % 5])
def s_million(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(40, 45, 90)); rr = random.Random(4)
    for k in range(70):
        x, y = rr.uniform(40, W - 40), rr.uniform(500, 1500); bubble(p, x, y, rr.choice(["!", "?", "...", "hmm", "lol", "ugh"]), 30, pop=pop_in(t - k * 0.02, 0.15))
    card(p, "1,000,000", 330, (255, 215, 60), 150 * (1 + 0.04 * t))
    for k in range(9): head(p, 60 + k * 120, 1720 + (k % 2) * 60, 70, "calm", (0, -1), hair=["straight", "curly", "pony", "cap", "grey"][k % 5])
def bus_inside(p):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(235, 225, 205))
    for wx in (60, 400, 740): rect(p, wx, 300, wx + 280, 700, (160, 210, 240), 7)
    rect(p, -20, 1500, W + 20, H + 20, (120, 120, 130), 6); p.line([(0, 250), (W, 250)], 10, (200, 180, 60))
def s_bus(p, t):
    bus_inside(p); card(p, "DAY 1", 160, (200, 40, 30), 110)
    for k, (x, hr) in enumerate(((180, "straight"), (420, "cap"), (660, "pony"), (900, "grey"))): man(p, x, 1600, 0.7, t, "calm", "stand", ph=k, hair=hr)
    man(p, 540, 1850, 0.95, t, "shock", "hands_head")
    rr = random.Random(9)
    for k in range(10): bubble(p, rr.uniform(120, 960), rr.uniform(450, 1050), rr.choice(["blah", "ugh", "lunch?", "!!!", "late", "zzz", "hmm"]), 38, pop=pop_in(t - k * 0.12))
def s_money(p, t):
    bus_inside(p); man(p, 540, 1800, 1.3, t, "worried", "hands_head", hair="straight")
    bubble(p, 540, 520, "HOW DO I PAY RENT?!", 60, tail=(540, 800), pop=pop_in(t - 0.2))
    for k in range(3): p.text(200 + k * 340, 1000 + 30 * math.sin(t * 3 + k), "$", 90, (60, 150, 60))
def s_driver(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(235, 225, 205)); rect(p, 60, 250, 1020, 900, (160, 210, 240), 9)
    p.circle(700, 1350, 220, fill=(60, 60, 65), w=10); p.circle(700, 1350, 150, fill=(235, 225, 205), w=8)
    man(p, 420, 1900, 1.2, t, "smile", "hold", look=(0.6, 0), hair="cap")
    bubble(p, 600, 600, "la la LAAA", 70, tail=(450, 950), pop=pop_in(t - 0.2))
    for k in range(4): p.text(260 + k * 170, 400 - 40 * ((t * 2 + k) % 2), "♪" if False else "~", 80, (200, 40, 30))
def s_girl(p, t):
    bus_inside(p); man(p, 360, 1800, 1.15, t, "calm", "stand", look=(1, 0.8), hair="pony")
    bubble(p, 520, 520, "ew... those shoes", 58, tail=(400, 900), pop=pop_in(t - 0.2))
    if t > 1.0: man(p, 820, 1800, 1.15, t, "shock", "stand", look=(0, 1)); [p.circle(820 + sg * 105, 1800, 36, fill=(240, 120, 200), w=6) for sg in (-1, 1)]
def s_focus(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(220, 230, 245)); card(p, "DAY 3", 170, (200, 40, 30), 110)
    rr = random.Random(3); fade = max(0, 1 - t / 2.0)
    for k in range(14):
        if rr.random() < fade + 0.1: bubble(p, rr.uniform(120, 960), rr.uniform(400, 1100), rr.choice(["blah", "ugh", "lunch?", "hmm"]), 34, col=(255, 255, 255) if k != 5 else (255, 240, 150))
    head(p, 540, 1450, 300, "calm", (0, -0.2), (t % 3) < 0.12)
    for sg in (-1, 1): p.line([(540 + sg * 320, 1250), (540 + sg * 400, 1170)], 9)
def s_teacher(p, t):
    room(p, (210, 225, 210), (150, 110, 80)); rect(p, 120, 300, 960, 900, (50, 80, 60), 10)
    p.text(540, 600, "TEST TOMORROW", 70, (240, 240, 240))
    man(p, 300, 1700, 1.05, t, "calm", "point_up", hair="grey")
    bubble(p, 700, 1100, "1-B  2-C  3-A", 60, tail=(400, 1150), pop=pop_in(t - 0.2))
def s_mate(p, t):
    street(p); man(p, 400, 1750, 1.15, t, "smile", "stand", hair="straight")
    if t < 1.5: bubble(p, 650, 850, '"I\'m fine!"', 64, pop=pop_in(t - 0.1), col=(255, 255, 255))
    else: bubble(p, 650, 850, "I'm not okay...", 60, col=(150, 160, 190), tcol=(255, 255, 255), tail=(450, 1050), pop=pop_in(t - 1.5))
def s_talk(p, t):
    sdm.sky_ground(p, 1200, (250, 200, 150), GROUND); rect(p, 220, 1500, 860, 1540, (150, 100, 65), 6)
    man(p, 380, 1700, 1.0, t, "calm", "sit", look=(1, 0)); man(p, 700, 1700, 1.0, t + 1, "sad", "sit", look=(-1, 0.3), flip=-1, hair="straight")
    for k in range(3): p.text(560 + 60 * k, 1000 - 50 * ((t * 1.5 + k) % 1.5), "...", 60)
def s_crossing(p, t):
    street(p, 1050); card(p, "DAY 7", 170, (200, 40, 30), 110)
    for k in range(7): rect(p, 60 + k * 140, 1350, 150 + k * 140, 1650, (255, 255, 255), 0)
    for k, hr in enumerate(("straight", "pony", "cap", "grey", "curly", "straight")): man(p, 120 + k * 170, 1800, 0.55, t, "calm", "stand", ph=k, hair=hr)
def s_brakes(p, t):
    street(p, 1050); lorry(p, 540 + 10 * math.sin(t * 30), 1500, 1.4)
    bubble(p, 540, 620, '"THE BRAKES AREN\'T WORKING!"', 54, tail=(800, 1100), col=(255, 230, 230), tcol=(180, 20, 20), pop=pop_in(t - 0.1))
def s_speed(p, t):
    street(p, 1050)
    for k in range(7): rect(p, 60 + k * 140, 1600, 150 + k * 140, 1800, (255, 255, 255), 0)
    for k, hr in enumerate(("straight", "pony", "cap", "grey")): man(p, 140 + k * 260, 1880, 0.45, t, "calm", "stand", ph=k, hair=hr)
    x = lerp(-500, 400, ease(t / 2.0)); lorry(p, x, 1450, 1.0)
    for k in range(3): p.line([(x - 400 - k * 70, 1250 + k * 60), (x - 560 - k * 70, 1250 + k * 60)], 7)
def s_scream(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(255, 210, 120)); shake = 8 * math.sin(t * 50) if t < 1.2 else 0
    head(p, 540 + shake, 1150, 430, "shout", (0, 0))
    card(p, "EVERYONE,", 300, (200, 40, 30), 120); card(p, "GET BACK!", 440, (200, 40, 30), 130)
def s_jump(p, t):
    street(p, 1050)
    for k in range(7): rect(p, 60 + k * 140, 1500, 150 + k * 140, 1700, (255, 255, 255), 0)
    x = lerp(-600, 1500, t / 1.6); lorry(p, x, 1650, 1.0)
    for k, (bx, hr) in enumerate(((150, "straight"), (930, "pony"), (380, "cap"), (720, "grey"))):
        dx = (-1 if bx < 540 else 1) * 120 * ease(t / 0.5); man(p, bx + dx, 1350, 0.55, t * 1.3 + k, "shock", "jump", hair=hr)
def s_safe(p, t):
    street(p, 1050)
    for k, (bx, hr) in enumerate(((150, "straight"), (360, "pony"), (720, "cap"), (930, "grey"))): man(p, bx, 1750, 0.6, t, "shock", "stand", look=(0.6 if bx < 540 else -0.6, 0), hair=hr)
    man(p, 540, 1800, 0.75, t, "calm", "stand", look=(0, -0.2))
    for k in range(4): bubble(p, 150 + k * 260, 1050 + (k % 2) * 80, "how did he know?", 30, pop=pop_in(t - 0.8 - k * 0.2))
def s_day30(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(30, 35, 70)); card(p, "DAY 30", 170, (255, 215, 60), 110)
    for k in range(6): a = k / 6 * 2 * math.pi + t * 0.5; x, y = 540 + math.cos(a) * 360, 1100 + math.sin(a) * 300; rect(p, x - 80, y - 50, x + 80, y + 50, (240, 240, 245), 5); p.text(x, y, "NEWS", 34, (200, 40, 30))
    man(p, 540, 1500, 0.8, t, "shock", "stand")
def s_police(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(90, 95, 110)); rect(p, 160, 1250, 920, 1300, (120, 90, 60), 6)
    glow(p.im, 540, 500, 350, (255, 240, 180), 160); p.line([(540, 0), (540, 420)], 6); p.circle(540, 450, 40, fill=(255, 230, 120), w=5)
    man(p, 280, 1700, 0.9, t, "calm", "point_up", hair="cap"); man(p, 800, 1700, 0.9, t, "worried", "stand", look=(-1, 0))
    bubble(p, 300, 800, "Is he lying?", 50, pop=pop_in(t - 0.2))
def s_billions(p, t):
    room(p, (225, 230, 240), (130, 130, 140))
    for k, x in enumerate((220, 860)):
        man(p, x, 1700, 0.95, t + k, "smile", "hold", look=(1 if x < 540 else -1, 0), flip=1 if x < 540 else -1, hair="straight")
        rect(p, x + (60 if x < 540 else -180), 1230, x + (180 if x < 540 else -60), 1320, (40, 40, 45), 6); p.text(x + (120 if x < 540 else -120), 1275, "$", 60, (90, 200, 90))
    man(p, 540, 1700, 0.9, t, "shock", "stand"); card(p, "$1,000,000,000", 350, (60, 150, 60), 100)
def s_valuable(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(250, 220, 170)); rect(p, 200, 300, 880, 1600, (255, 255, 255), 9)
    p.text(540, 420, "TIME", 120, (200, 40, 30)); head(p, 540, 900, 250, "smile")
    p.text(540, 1300, "MOST VALUABLE", 60); p.text(540, 1400, "PERSON ON EARTH", 60)
def s_change(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(60, 50, 80)); rr = random.Random(11)
    n = int(10 + t * 18)
    for k in range(min(n, 60)): bubble(p, rr.uniform(80, 1000), rr.uniform(250, 1300), rr.choice(["blah", "!!!", "why", "ugh", "...", "hmm", "no"]), 34)
    man(p, 540, 1800, 1.1, t, "worried", "hands_head")
def s_sleep(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(25, 30, 60)); rect(p, 100, 1300, 980, 1500, (90, 110, 160), 7)
    head(p, 300, 1230, 120, "worried", (0, -0.5)); rr = random.Random(5)
    for k in range(22): x, y = rr.uniform(80, 1000), rr.uniform(250, 1100); a = 0.5 + 0.5 * math.sin(t * 2 + k); p.text(x, y, "psst", 34, (int(150 * a + 80),) * 3)
    card(p, "1,000,000 WHISPERS", 160, (255, 255, 255), 70)
def s_friends(p, t):
    street(p);
    for k, (x, hr) in enumerate(((220, "straight"), (860, "pony"))): man(p, x, 1700, 1.0, t, "smile", "stand", look=(1 if x < 540 else -1, 0), hair=hr)
    man(p, 540, 1700, 1.0, t, "sad", "stand")
    bubble(p, 230, 720, "so annoying", 46, tail=(220, 980), col=(150, 160, 190), tcol=(255, 255, 255), pop=pop_in(t - 0.3))
    bubble(p, 840, 560, "why is he here?", 46, tail=(860, 980), col=(150, 160, 190), tcol=(255, 255, 255), pop=pop_in(t - 0.8))
def s_family(p, t):
    room(p, (240, 215, 180), (150, 100, 70)); rect(p, 150, 1350, 930, 1400, (150, 100, 65), 6)
    man(p, 300, 1600, 0.85, t, "calm", "stand", hair="grey"); man(p, 780, 1600, 0.85, t, "calm", "stand", hair="pony")
    if t > 0.5:
        bubble(p, 300, 720, "...", 80, col=(150, 160, 190), tcol=(255, 255, 255), pop=pop_in(t - 0.6)); bubble(p, 780, 720, "...", 80, col=(150, 160, 190), tcol=(255, 255, 255), pop=pop_in(t - 0.9))
    rect(p, 940, 700, 1080, 1450, (150, 100, 65), 7)
def s_doctor(p, t):
    room(p, (225, 240, 240), (190, 200, 205)); man(p, 360, 1700, 1.1, t, "calm", "hold", look=(1, 0), hair="grey")
    rect(p, 350, 1230, 560, 1260, (220, 230, 240), 5); p.line([(560, 1245), (640, 1245)], 4)
    man(p, 820, 1700, 1.0, t, "worried", "stand", look=(-1, 0))
    card(p, "THE CURE", 300, (60, 140, 200), 110)
def s_never(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(180, 180, 190)); street(p, 1050)
    lay = ImageDraw.Draw(p.im, "RGBA"); lay.rectangle([0, 0, W * SS, H * SS], fill=(120, 120, 140, 150))
    lorry(p, 540, 1500, 1.0); card(p, "NO MORE SAVES", 300, (255, 255, 255), 100)
def s_needle(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(230, 240, 240))
    rect(p, 140, 820, 820, 900, (220, 230, 240), 8); rect(p, 820, 845, 960, 875, (200, 200, 210), 5); p.line([(960, 860), (1060, 860)], 5)
    rect(p, 40, 830, 140, 890, (200, 200, 210), 6); p.text(540, 860, "", 10)
    card(p, '"10 SECONDS"', 400, (200, 40, 30), 110); head(p, 540, 1400, 280, "worried", (0.8, -0.6))
def s_count(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(30, 30, 40))
    seq = [("10", "ten"), ("9", "nine"), ("8", "eight"), ("3", "three"), ("2", "two"), ("1", "one")]
    T = SHOTS[[s[1] for s in SHOTS].index(s_count)][0] + t; cur = "10"
    for num, w in seq:
        i = WS.index(w, WS.index("needle"));
        if WORDS[i][1] - 0.1 <= T: cur = num
    card(p, cur, 900, (255, 80, 60), 420); head(p, 540, 1550, 160, "worried", (0, -0.5))
def s_choice(p, t):
    p.d.rectangle([0, 0, W * SS, H * SS], fill=(250, 235, 200))
    rect(p, 60, 500, 520, 1200, (90, 200, 120), 9); p.text(290, 760, "KEEP", 100, (255, 255, 255)); p.text(290, 900, "THE POWER", 60, (255, 255, 255))
    rect(p, 560, 500, 1020, 1200, (230, 80, 70), 9); p.text(790, 760, "SILENCE", 90, (255, 255, 255)); p.text(790, 900, "FOREVER", 60, (255, 255, 255))
    man(p, 540, 1850, 0.8, t, "worried", "stand", look=(math.sin(t * 2), -0.3))
    card(p, "WHAT WOULD YOU DO?", 300, INK, 76)
S = [("what if you woke", s_wake, 1.0, 1.06), ("not one person", s_not1, 1.0, 1.1), ("not a hundred", s_not100, 1.0, 1.1), ("one million", s_million, 1.0, 1.12),
     ("day one", s_bus, 1.0, 1.06), ("the man behind", s_money, 1.0, 1.1), ("the driver", s_driver, 1.08, 1.0), ("the girl next", s_girl, 1.0, 1.08),
     ("day three", s_focus, 1.0, 1.1), ("your teacher", s_teacher, 1.0, 1.08), ("your best mate", s_mate, 1.0, 1.1), ("so you ask", s_talk, 1.08, 1.0),
     ("day seven", s_crossing, 1.0, 1.06), ("the brakes", s_brakes, 1.0, 1.12), ("a lorry is", s_speed, 1.0, 1.0), ("you scream", s_scream, 1.0, 1.08),
     ("people jump", s_jump, 1.0, 1.0), ("nobody gets", s_safe, 1.0, 1.08), ("day thirty", s_day30, 1.0, 1.1), ("police want", s_police, 1.0, 1.08),
     ("companies offer", s_billions, 1.0, 1.08), ("you're the most", s_valuable, 1.0, 1.1), ("but it starts", s_change, 1.0, 1.08), ("even when you sleep", s_sleep, 1.0, 1.1),
     ("what your friends", s_friends, 1.0, 1.08), ("and what your family", s_family, 1.0, 1.1), ("then a doctor", s_doctor, 1.0, 1.08), ("but you'd never", s_never, 1.0, 1.1),
     ("the doctor holds", s_needle, 1.0, 1.12), ("ten nine", s_count, 1.0, 1.0), ("would you keep", s_choice, 1.0, 1.06)]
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
    ImageDraw.Draw(o).text((W / 2, 1640), txt, font=SUBF, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=INK)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGB", (W * SS, H * SS)); p = Pen(im, int(T * FPS) // 3 * 7 + i); p.im = im
    st[1](p, t)
    z = lerp(st[2], st[3], ease(u)); o = im.resize((W, H), Image.LANCZOS, box=(W * SS * (1 - 1 / z) / 2, H * SS * (1 - 1 / z) / 2, W * SS * (1 + 1 / z) / 2, H * SS * (1 + 1 / z) / 2))
    subtitle(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END; T = s[0] + (nxt - s[0]) * 0.75
            tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        sh = Image.new("RGB", (180 * 8, 320 * 4)); [sh.paste(tl, (180 * (k % 8), 320 * (k // 8))) for k, tl in enumerate(tiles)]; sh.save("/home/claude/th/review.png"); print(len(SHOTS), END)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            T = fr / FPS; o = frame(T)
            if T > END - 0.4: o = Image.blend(Image.new("RGB", (W, H)), o, max(0, (END - T) / 0.4))
            pr.stdin.write(o.tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
