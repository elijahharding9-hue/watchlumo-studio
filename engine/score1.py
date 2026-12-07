"""THE SCORE - Part 1. Vertical. Style B world (moving cars, people) in the minimal dark Look-2 skin:
black heads with warm rims, dark navy grade, glowing title cards, white phrase captions. python3 score1.py stills | render A B OUT"""
import math, random, os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style_hh as S
S.SIL = True
import vanished as V, ep1, ep1_open as O, ep1_day1 as D, lp1_sets as Z
from ep1 import C, P, INK, figure, who, YOU, street_base, NOANIM, mix, shade
W, H, SS = 1920, 1080, 2
OW, OH, FPS = 1080, 1920, 30
PB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
PX = "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"
if not os.path.exists(PX): PX = PB
F = lambda sz, x=True: ImageFont.truetype(PX if x else PB, int(sz))
JOB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "jobs", "score1")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [w[0].lower().strip('.,?!…"') for w in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]
    if len(hits) <= n: raise KeyError(phrase)
    return WORDS[hits[n]][1] - 0.12
YOU_D = who(YOU, top=(52, 96, 190))          # Look-2 blue top
MOM = dict(top=(130, 80, 170), pants=(40, 40, 52), hair="bun", seed=3.3)
SHOP = dict(top=(40, 40, 46), pants=(30, 30, 36), hair="short", seed=5.1, h=1.05)
NAVY = (18, 20, 40)
# ---------------------------------------------------------------- 2D cards (dark, glowing) drawn on the 1920x1080 canvas, centred for the vertical window
def bg(c, col=NAVY):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=col)
    rr = random.Random(1)
    for k in range(40): x, y = rr.uniform(600, 1320), rr.uniform(0, H); c.ell(x, y, 2, 2, (60, 64, 110), 0)
def ctext(c, x, y, txt, sz, col=(240, 236, 226), x2=True):
    c.d.text(P(x, y), txt, font=F(sz * SS, x2), fill=col, anchor="mm")
def glowbox(c, x0, y0, x1, y1, edge=(230, 80, 70), fill=(28, 30, 58)):
    c.d.rounded_rectangle([P(x0 - 10, y0 - 10), P(x1 + 10, y1 + 10)], radius=34 * SS, fill=edge + (40,))
    c.d.rounded_rectangle([P(x0, y0), P(x1, y1)], radius=26 * SS, fill=fill, outline=edge, width=4 * SS)
def card_title(c, t, l1, l2, col=(236, 84, 72), sub=None):
    bg(c); s = min(1, 0.7 + t * 3)
    glowbox(c, 680, 300, 1240, 640, col)
    ctext(c, 960, 390, l1, 44 * s); ctext(c, 960, 500, l2, 74 * s, col)
    if sub: ctext(c, 960, 590, sub, 30, (170, 176, 210), False)
def grades(c, t):
    bg(c); c.d.rounded_rectangle([P(720, 150), P(1200, 930)], radius=20 * SS, fill=(236, 232, 220))
    ctext(c, 960, 220, "REPORT CARD", 40, (40, 40, 60))
    for j, sub in enumerate(("Maths", "English", "Science", "History", "Art")):
        y = 300 + j * 92; ctext(c, 860, y, sub, 34, (60, 60, 80), False)
        if t > 0.25 + j * 0.25: ctext(c, 1100, y, "F", 64, (220, 50, 50))
    if t > 1.6:
        c.d.rounded_rectangle([P(760, 760), P(1160, 840)], radius=10 * SS, outline=(220, 50, 50), width=6 * SS); ctext(c, 960, 800, "EXPELLED", 46, (220, 50, 50))
def rejections(c, t):
    bg(c); c.d.rounded_rectangle([P(730, 60), P(1190, 1020)], radius=50 * SS, fill=(14, 14, 20), outline=(60, 60, 80), width=6 * SS)
    c.d.rounded_rectangle([P(755, 110), P(1165, 980)], radius=28 * SS, fill=(26, 28, 44))
    n = min(12, 1 + int(t * 5)); ctext(c, 960, 170, "Inbox", 40)
    for j in range(min(n, 5)):
        y = 250 + j * 100; c.d.rounded_rectangle([P(775, y), P(1145, y + 84)], radius=12 * SS, fill=(40, 42, 64))
        ctext(c, 960, y + 28, "Unfortunately…", 26, (210, 210, 230), False); ctext(c, 960, y + 60, f"Application #{n - j}", 20, (140, 140, 170), False)
    c.d.rounded_rectangle([P(800, 770), P(1120, 850)], radius=20 * SS, fill=(220, 50, 50)); ctext(c, 960, 810, f"{n}/12 DENIED", 36)
def bank_letter(c, t):
    bg(c); a = 0.05 * math.sin(t * 1.5)
    c.d.rectangle([P(720, 120), P(1200, 960)], fill=(244, 240, 228))
    ctext(c, 960, 200, "CITY BANK", 44, (30, 50, 110)); ctext(c, 960, 300, "FINAL NOTICE", 50, (40, 40, 60))
    for j in range(6): c.line([(780, 380 + j * 50), (1140 - (j % 3) * 60, 380 + j * 50)], 8, (180, 180, 190))
    if t > 0.5:
        s = min(1, (t - 0.5) * 5); c.d.rounded_rectangle([P(760, 720), P(1160, 840)], radius=10 * SS, outline=(220, 50, 50), width=int(8 * SS))
        ctext(c, 960, 780, "FORECLOSURE", 48, (220, 50, 50))
def money_card(c, t):
    bg(c); glowbox(c, 690, 220, 1230, 820, (236, 84, 72))
    ctext(c, 960, 330, "THE BANK WANTS", 36, (200, 200, 220), False)
    v = int(min(1, t / 0.8) * 10000); ctext(c, 960, 470, f"${v:,}", 120, (236, 84, 72))
    d = max(0, 30 - int(max(0, t - 1.0) * 0)); ctext(c, 960, 640, f"IN {d} DAYS", 64)
def bank_app(c, t):
    bg(c); c.d.rounded_rectangle([P(730, 60), P(1190, 1020)], radius=50 * SS, fill=(14, 14, 20), outline=(60, 60, 80), width=6 * SS)
    c.d.rounded_rectangle([P(755, 110), P(1165, 980)], radius=28 * SS, fill=(24, 40, 70))
    ctext(c, 960, 190, "Balance", 40, (190, 210, 240), False)
    if t < 1.2:
        for j in range(8): a = j / 8 * 2 * math.pi + t * 6; c.ell(960 + math.cos(a) * 60, 420 + math.sin(a) * 60, 10, 10, (190, 210, 240, int(255 * (j / 8))), 0)
    else:
        s = min(1, (t - 1.2) * 4); ctext(c, 960, 420, "$43.00", 110 * (0.8 + 0.2 * s), (255, 255, 255))
        ctext(c, 960, 540, "available", 30, (160, 180, 210), False)
def ab_split(c, t, big=False):
    bg(c)
    for k, (lab, title, sub, col, cx) in enumerate((("A", "RESELL", "play it safe", (80, 210, 140), 820), ("B", "THE DROP", "no questions", (236, 84, 72), 1100))):
        y0 = 260 - (20 if big else 0); s = min(1, 0.6 + max(0, t - k * 0.25) * 3)
        glowbox(c, cx - 125, y0, cx + 125, y0 + 520, col)
        ctext(c, cx, y0 + 110, lab, 150 * s, col); ctext(c, cx, y0 + 290, title, 44); ctext(c, cx, y0 + 360, sub, 26, (180, 184, 210), False)
        if k == 0: c.d.rectangle([P(cx - 50, y0 + 410), P(cx + 50, y0 + 480)], fill=(120, 150, 200))   # folded hoodie
        else: c.d.rounded_rectangle([P(cx - 60, y0 + 400), P(cx + 60, y0 + 490)], radius=20 * SS, fill=(20, 20, 24), outline=(90, 90, 100), width=3 * SS)   # black bag
    ctext(c, 960, 190, "WHAT WOULD YOU DO?", 46)
def stat(c, t, opt, risk, col, lines):
    bg(c); glowbox(c, 690, 200, 1230, 880, col)
    ctext(c, 960, 280, f"OPTION {opt}", 52, col)
    ctext(c, 960, 390, "RISK", 34, (180, 184, 210), False)
    lv = {"LOW": 0.2, "HIGH": 0.9}[risk]; u = min(1, t * 2) * lv
    c.d.rounded_rectangle([P(760, 430), P(1160, 480)], radius=24 * SS, fill=(40, 42, 70))
    c.d.rounded_rectangle([P(760, 430), P(760 + 400 * max(0.08, u), 480)], radius=24 * SS, fill=col)
    ctext(c, 960, 530, risk, 60, col)
    for j, l in enumerate(lines): ctext(c, 960, 640 + j * 80, l, 34, (230, 230, 240), False)
def listing(c, t):
    bg(c); c.d.rounded_rectangle([P(730, 60), P(1190, 1020)], radius=50 * SS, fill=(14, 14, 20), outline=(60, 60, 80), width=6 * SS)
    c.d.rounded_rectangle([P(755, 110), P(1165, 980)], radius=28 * SS, fill=(240, 240, 244))
    c.d.rectangle([P(775, 160), P(1145, 560)], fill=(200, 210, 230))
    c.d.polygon([P(860, 240), P(1060, 240), P(1100, 320), P(1060, 330), P(1060, 500), P(860, 500), P(860, 330), P(820, 320)], fill=(52, 96, 190))   # hoodie photo
    ctext(c, 960, 620, "Blue hoodie, worn once", 30, (30, 30, 40), False); ctext(c, 960, 690, "$12", 60, (20, 140, 90))
    ctext(c, 960, 750, f"{int(t * 0.6)} views · 0 likes", 26, (120, 120, 140), False)
    c.d.rounded_rectangle([P(800, 790), P(1120, 850)], radius=30 * SS, fill=(20, 140, 90)); ctext(c, 960, 820, "LISTED", 32)
def days_fly(c, t):
    bg(c)
    for j in range(6):
        u = (t * 1.4 + j / 6) % 1; y = 540 - 300 + u * 600; a = 255 * (1 - abs(u - 0.5) * 2)
        c.d.rounded_rectangle([P(840, y - 80), P(1080, y + 80)], radius=14 * SS, fill=(236, 232, 220, int(a)))
        c.d.text(P(960, y + 10), f"DAY {int(t * 4) + j + 1}", font=F(40 * SS), fill=(40, 40, 60, int(a)), anchor="mm")
    ctext(c, 960, 840, "STILL 0 SALES", 44, (236, 84, 72))
def bag_close(c, t):
    bg(c, (10, 10, 16)); c.d.ellipse([P(560, 200), P(1360, 900)], fill=(60, 50, 90, 60))
    j = 4 * math.sin(t * 40) if (t % 1.6) < 0.25 else 0
    c.d.rounded_rectangle([P(740 + j, 420), P(1180 + j, 760)], radius=60 * SS, fill=(22, 22, 26), outline=(90, 90, 100), width=5 * SS)
    c.line([(780 + j, 470), (1140 + j, 470)], 6, (140, 140, 150)); c.d.arc([P(860 + j, 300), P(1060 + j, 500)], 180, 360, fill=(40, 40, 46), width=24 * SS)
    ctext(c, 960, 820, "???", 80, (236, 84, 72))
def cash(c, t):
    bg(c); n = min(20, int(t * 14))
    for k in range(n): x = 960 + (k % 4 - 1.5) * 40; y = 640 - k * 16; c.d.rounded_rectangle([P(x - 150, y - 40), P(x + 150, y + 40)], radius=8 * SS, fill=(90, 170, 100), outline=(30, 90, 50), width=3 * SS); ctext(c, x, y, "$100", 28, (30, 90, 50))
    ctext(c, 960, 790, f"${min(2000, n * 100):,}", 90, (110, 220, 140))
def packages(c, t):
    """the same black bag from the corner shop man, unzipping to show the packages are inside it"""
    bg(c, (10, 10, 16)); c.d.ellipse([P(560, 200), P(1360, 900)], fill=(60, 50, 90, 60))
    op = min(1, max(0, (t - 1.4) * 1.5))   # unzips as the voice says "three packages inside"
    c.d.rounded_rectangle([P(740, 420), P(1180, 760)], radius=60 * SS, fill=(22, 22, 26), outline=(90, 90, 100), width=5 * SS)
    c.d.arc([P(860, 300), P(1060, 500)], 180, 360, fill=(40, 40, 46), width=24 * SS)
    gx0, gx1 = 960 - 190 * op, 960 + 190 * op   # the gap opening along the zip
    if op > 0.05:
        c.d.ellipse([P(gx0, 440), P(gx1, 530)], fill=(6, 6, 10))
        for k in range(3):   # three taped packages inside the bag
            x = 960 + (k - 1) * 120 * op; y = 470 - 40 * op + (k % 2) * 10
            c.d.rectangle([P(x - 55, y - 45), P(x + 55, y + 35)], fill=(160, 120, 80), outline=INK, width=4 * SS); c.line([(x - 55, y - 5), (x + 55, y - 5)], 6, (200, 170, 120))
    c.line([(gx0 - 20, 470), (gx0, 470)], 8, (140, 140, 150)); c.line([(gx1, 470), (gx1 + 20, 470)], 8, (140, 140, 150))
    ctext(c, 960, 820, "1 BAG" if op < 0.3 else "3 PACKAGES INSIDE", 50)
def comments(c, t):
    bg(c); ctext(c, 960, 150, "COMMENTS", 44)
    rr = random.Random(3); names = ["jayden", "mia_x", "kofi", "lil_tom", "ava", "deshawn", "sami", "zara"]
    for j in range(min(6, int(t * 4) + 1)):
        y = 260 + j * 92; ab = rr.choice("AABBB")
        c.d.rounded_rectangle([P(760, y), P(1160, y + 76)], radius=16 * SS, fill=(30, 32, 60))
        ctext(c, 860, y + 38, "@" + names[j], 26, (170, 176, 210), False); ctext(c, 1100, y + 38, ab, 46, (80, 210, 140) if ab == "A" else (236, 84, 72))
def letter_slam(c, t):
    """frame 1: the bank letter slams down, FORECLOSURE stamp hits"""
    bg(c, (14, 14, 30)); c.d.rectangle([P(0, 700), P(W, H)], fill=(60, 44, 36))   # table
    u = min(1, t / 0.22); u = u * u; y = -600 + u * 790; a = (1 - u) * 0.3
    c.poly([(720, y + 0), (1200, y + 20), (1200, y + 840), (720, y + 820)], (244, 240, 228), 0)
    ctext(c, 960, y + 90, "CITY BANK", 44, (30, 50, 110)); ctext(c, 960, y + 190, "FINAL NOTICE", 50, (40, 40, 60))
    for j in range(5): c.line([(780, y + 270 + j * 46), (1140 - (j % 3) * 60, y + 270 + j * 46)], 8, (180, 180, 190))
    if t > 0.55:
        s_ = max(1.0, 2.4 - (t - 0.55) * 6); cx, cy = 960, y + 560
        c.d.rounded_rectangle([P(cx - 210 * s_, cy - 60 * s_), P(cx + 210 * s_, cy + 60 * s_)], radius=10 * SS, outline=(220, 50, 50), width=int(9 * SS))
        c.d.text(P(cx, cy), "FORECLOSURE", font=F(52 * s_ * SS), fill=(220, 50, 50), anchor="mm")
def money_drop(c, t):
    bg(c); glowbox(c, 700, 260, 1220, 780, (80, 210, 140))
    ctext(c, 960, 360, "WORST CASE", 40, (180, 184, 210), False)
    v = max(0, 43 - int(t * 30)); ctext(c, 960, 520, f"${v}", 130, (80, 210, 140) if v else (236, 84, 72))
    ctext(c, 960, 680, "that's all you lose", 30, (200, 200, 220), False)
def bag_prop(c, p, k):
    c.d.rounded_rectangle([P(p[0] - 0.18 * k, p[1]), P(p[0] + 0.18 * k, p[1] + 0.24 * k)], radius=int(0.05 * k * SS) + 1, fill=(22, 22, 26), outline=(90, 90, 100), width=2 * SS)
    c.d.arc([P(p[0] - 0.08 * k, p[1] - 0.08 * k), P(p[0] + 0.08 * k, p[1] + 0.06 * k)], 180, 360, fill=(40, 40, 46), width=max(2, int(0.03 * k * SS)))
def end_card(c, t):
    bg(c); glowbox(c, 700, 300, 1220, 760, (236, 84, 72))
    ctext(c, 960, 400, "YOU DECIDE", 70); ctext(c, 960, 510, "A  or  B", 90, (236, 84, 72)); ctext(c, 960, 610, "…or comment your own idea", 32, (255, 214, 90), False); ctext(c, 960, 655, "best one might make it into the story", 24, (200, 200, 220), False); ctext(c, 960, 720, "PART 2 SOON", 36, (200, 200, 220), False)
# ---------------------------------------------------------------- world scenes (Look-2 skin on the style B sets)
def night_street(**k):
    def f():
        ep1.LOCK[0] = None; k.setdefault("bus", False); return street_base("night", lit=k.pop("lit", 0.45), **k)
    return f
def B(fn, *a, **k):
    def f(): ep1.LOCK[0] = None; c = C(); fn(c, *a, **k); return c
    return f
def cars_by(c, t):   # cars still driving: left lane toward camera, right lane away (right-hand traffic)
    items = []
    for k, col in enumerate(((190, 60, 50), (225, 225, 230), (70, 110, 180), (246, 196, 50))):
        u = (t * 7 + k * 13) % 40
        items.append((45 - u, -2.5, col, True) if k % 2 == 0 else (5 + u, 2.5, col, False))
    for Zc, X, col, fr in sorted(items, key=lambda q: -q[0]): S.car(c, X, Zc, col, fr)
def walkers(c, t):
    for k in range(4): S.side_walker(c, -4.2 + ((t * 1.3 + k * 2.1) % 8.4), 17.4 + (k % 2) * 1.0, dict(top=[(150, 90, 150), (52, 96, 190), (200, 120, 60), (90, 160, 130)][k], seed=k * 1.3))
def SH():
    sh = []
    def add(phrase, base, anim=NOANIM, cam=(1.0, 1.05, 0, 0, 0, 0), n=0, lab=None):
        sh.append(dict(p=phrase, n=n, base=base, anim=anim, cam=cam, lab=lab))
    fig = lambda X, Zc, spec: (lambda c, t: figure(c, X, Zc, spec))
    add("your mom's about", C, letter_slam, (1.0, 1.15, 0, 0, 0, 30), lab=("MOM'S LOSING THE HOUSE", True))
    add("are you willing", B(Z.lounge), lambda c, t: (Z.tv_anim(c, t), figure(c, 0.0, 2.6, who(MOM, sit=True, pose="head_hand", expr="cry", look=(0, 0.5)))), (1.15, 1.3, 0, 0, 40, 60), lab=("MOM'S LOSING THE HOUSE", True))
    add("to help her", night_street(), lambda c, t: (cars_by(c, t), figure(c, -6.9, 5.0, who(SHOP, pose="point", prop=bag_prop, look=(0.6, 0))), figure(c, -5.4, 3.6, who(YOU_D, back=True))), (1.2, 1.35, -55, -55, 60, 60), lab=("HOW FAR WOULD YOU GO?", True))
    add("so imagine you're", night_street(), lambda c, t: (walkers(c, t), cars_by(c, t), figure(c, -6.2, 2.7, who(YOU_D, expr="calm", look=(0.3 * math.sin(t), 0)))), (1.25, 1.15, -100, -100, 40, 40), lab=("YOU'RE 18", False))
    add("it's monday and", B(ep1.hallway, dark=True), lambda c, t: figure(c, 0.0, 6.0 - 0.6 * t, who(YOU_D, pose="walk", expr="worried")), (1.3, 1.45, 0, 0, 60, 60), lab=("EXPELLED", True))
    add("for bad behaviour", C, grades, (1.0, 1.06, 0, 0, 0, 0))
    add("and all twelve", C, rejections, (1.0, 1.06, 0, 0, 0, 0))
    add("but then you hear", B(Z.hall_keys), lambda c, t: figure(c, 1.0, 3.4, who(YOU_D, expr="worried", look=(0.8, 0))), (1.0, 1.08, 95, 95, 0, 20))
    add("she's found a letter", B(Z.lounge), lambda c, t: (Z.tv_anim(c, t), figure(c, 1.1, 4.8, who(YOU_D, expr="worried", look=(-0.6, 0.2))), figure(c, -0.1, 3.2, who(MOM, sit=True, pose="phone_down", expr="cry", look=(0, 0.7)))), (1.05, 1.15, 50, 50, 20, 30))
    add("from the bank", C, bank_letter, (1.0, 1.08, 0, 0, 0, 0))
    add("ten thousand dollars", C, money_card, (1.0, 1.06, 0, 0, 0, 0))
    add("or she loses the", B(Z.house_front), lambda c, t: (figure(c, -0.7, 3.8, who(MOM, expr="cry", look=(0.4, 0))), figure(c, 0.6, 4.0, who(YOU_D, expr="worried", look=(-0.4, 0)))), (1.0, 1.1, 0, 0, 20, 20))
    add("but when you check", night_street(), lambda c, t: (cars_by(c, t), figure(c, -6.0, 2.9, who(YOU_D, pose="phone_down", expr="worried", look=(0, 0.6)))), (1.2, 1.3, -100, -100, 40, 40))
    add("see what you could", C, bank_app, (1.0, 1.08, 0, 0, 0, 0))
    add("you've got forty three", night_street(camh=1.3), lambda c, t: figure(c, -5.8, 1.4, who(YOU_D, expr="shock", look=(0, 0.3))), (1.0, 1.06, 0, 0, -60, -60), lab=("$43 LEFT", True))
    add("so what are you", C, ab_split, (1.0, 1.06, 0, 0, 0, 0))
    add("option a", C, lambda c, t: stat(c, t, "A", "LOW", (80, 210, 140), ["Resell clothes online", "Worst case: lose $43"]), (1.0, 1.05, 0, 0, 0, 0))
    add("you play it safe", B(Z.lounge), lambda c, t: (Z.tv_anim(c, t), figure(c, 0.0, 3.0, who(YOU_D, pose="phone_up", expr="calm", look=(0.3, -0.3)))), (1.1, 1.2, 0, 0, 30, 30))
    add("and try reselling", C, listing, (1.0, 1.08, 0, 0, 0, 0))
    add("the risk is low", C, money_drop, (1.0, 1.06, 0, 0, 0, 0))
    add("but it's slow", C, days_fly, (1.0, 1.05, 0, 0, 0, 0))
    add("it could take weeks", night_street(), lambda c, t: (cars_by(c, t), figure(c, -5.55, 3.4, who(YOU_D, sit=True, pose="phone_down", expr="worried", look=(0, 0.7)))), (1.2, 1.3, -60, -60, 60, 60))
    add("or option b", C, lambda c, t: stat(c, t, "B", "HIGH", (236, 84, 72), ["One drop", "No questions asked"]), (1.0, 1.05, 0, 0, 0, 0))
    add("you do a no", night_street(lit=0.3), lambda c, t: (cars_by(c, t), figure(c, -6.9, 5.0, who(SHOP, pose="point", prop=bag_prop, look=(0.6, 0))), figure(c, -5.4, 3.6, who(YOU_D, back=True))), (1.2, 1.3, -55, -55, 60, 60))
    add("for the man who", night_street(lit=0.3, camh=1.3), lambda c, t: figure(c, -6.0, 1.6, who(SHOP, expr="calm", look=(-0.2, 0.1))), (1.0, 1.08, -20, -20, -60, -60), lab=("THE CORNER SHOP MAN", True))
    add("the risk is high", night_street(lit=0.3, camh=1.3), lambda c, t: figure(c, -5.8, 1.45, who(YOU_D, expr="worried", look=(0.5 * math.sin(t * 2), 0.1))), (1.0, 1.06, 0, 0, -60, -60), lab=("HIGH RISK", True))
    add("you don't know what's", C, bag_close, (1.0, 1.12, 0, 0, 0, 0))
    add("it could be anything", night_street(lit=0.3), lambda c, t: (cars_by(c, t), figure(c, -6.0, 2.9, who(YOU_D, pose="point", prop=bag_prop, expr="worried", look=(0.4, 0.4)))), (1.15, 1.25, -100, -100, 50, 50))
    add("but it pays two", C, cash, (1.0, 1.06, 0, 0, 0, 0))
    add("for just one bag", C, packages, (1.0, 1.06, 0, 0, 0, 0))
    add("so what would you", C, lambda c, t: ab_split(c, t, True), (1.05, 1.0, 0, 0, 0, 0))
    add("comment a or b", C, comments, (1.0, 1.05, 0, 0, 0, 0))
    add("that's what happens next", C, end_card, (1.0, 1.06, 0, 0, 0, 0))
    return sh
SHOTS = []
for s in SH():
    try: s["t"] = 0.0 if not SHOTS else at(s["p"], s["n"])
    except KeyError: print("MISSING", s["p"]); continue
    SHOTS.append(s)
SHOTS.sort(key=lambda s: s["t"])
END = WORDS[-1][2] + 1.2
V.SHOTS[:] = SHOTS; V.END = END; V._B.clear(); V.FONTB = lambda sz: F(sz)
_frame = V.frame
_VIG = None
def grade(im):   # minimal dark: pull saturation down, push toward navy, vignette
    global _VIG
    im = ImageEnhance.Color(im).enhance(0.72); im = ImageEnhance.Brightness(im).enhance(0.8)
    im = Image.blend(im, Image.new("RGB", im.size, (26, 24, 60)), 0.16)
    if _VIG is None:
        v = Image.new("L", im.size, 0); dv = ImageDraw.Draw(v); dv.ellipse([-260, -200, OW + 260, OH + 200], fill=255); _VIG = v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im, Image.new("RGB", im.size, (8, 8, 20)), _VIG)
def caption(im, T):
    """white phrase captions near the bottom, current word highlighted (reference style)"""
    idx = [i for i, w in enumerate(WORDS) if w[1] <= T + 0.05]
    if not idx: return
    i = idx[-1]
    if T > WORDS[i][2] + 0.6: return
    g0 = i - (i % 3); grp = WORDS[g0:g0 + 3]
    d = ImageDraw.Draw(im); f = F(60); txt = [w[0].strip('…"') for w in grp]
    total = sum(d.textlength(t + " ", font=f) for t in txt); x = OW / 2 - total / 2; y = 1620
    for k, (w, gw) in enumerate(zip(txt, grp)):
        col = (255, 214, 90) if g0 + k == i else (255, 255, 255)
        d.text((x, y), w, font=f, fill=col, anchor="lm", stroke_width=5, stroke_fill=(10, 10, 20)); x += d.textlength(w + " ", font=f)
def frame(T):
    im = _frame(min(T, END - 0.01)); im = grade(im)
    if 0.2 < T < 0.5 or 0.6 < T < 0.95:
        a = int(18 * (1 - ((T - 0.2) % 0.4) / 0.35)); im = im.transform(im.size, Image.AFFINE, (1, 0, random.Random(int(T * 60)).randint(-a, a), 0, 1, random.Random(int(T * 60) + 7).randint(-a, a)), fillcolor=(8, 8, 20))
    i = max(j for j, s in enumerate(SHOTS) if s["t"] <= T); s = SHOTS[i]
    if s["lab"]: V.label(im, s["lab"][0], T - s["t"], s["lab"][1])
    caption(im, T)
    if T >= at("you've got forty three"):   # stakes counter in the corner from the $43 reveal on
        d = ImageDraw.Draw(im, "RGBA"); d.rounded_rectangle([40, 60, 430, 150], radius=22, fill=(10, 10, 24, 210)); d.text((235, 105), "DAY 1 · $43 / $10K", font=F(34), fill=(255, 214, 90), anchor="mm")
    return im
V.label_orig = V.label
def _nolabel(*a, **k): pass
if __name__ == "__main__":
    for s in SHOTS: s["lab_keep"] = s["lab"]
    _orig = V.frame
    def vf(T):   # stop vanished.frame drawing labels before the grade; we draw them after
        labs = [s.get("lab") for s in V.SHOTS]
        for s in V.SHOTS: s["lab"] = None
        try: return _orig(T)
        finally:
            for s, l in zip(V.SHOTS, labs): s["lab"] = l
    _frame = vf
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.85):
                T = s["t"] + (nxt - s["t"]) * f; im = frame(T).resize((180, 320)); ImageDraw.Draw(im).text((3, 3), f"{T:.1f} {s['p'][:14]}", fill=(255, 0, 0)); tiles.append(im)
        cols = 12; rows = (len(tiles) + cols - 1) // cols; out = Image.new("RGB", (180 * cols, 320 * rows))
        for k, tl in enumerate(tiles): out.paste(tl, (180 * (k % cols), 320 * (k // cols)))
        out.save("/home/claude/score_sheet.png"); print(len(SHOTS), "shots", round(END, 1))
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", out)
