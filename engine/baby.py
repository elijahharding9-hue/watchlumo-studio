"""He got hit by a falling baby... twice (Joseph Figlock, Detroit 1937/38). Stickman marker style (juliane.py helpers).
Owner rules: everything that moves goes LEFT TO RIGHT; frame 1 full of motion; loop ending (last shot = hook)."""
import math, subprocess, sys, json, random, os
os.environ.setdefault("JDIR", "/home/claude/jul")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import juliane as J
from juliane import Pen, rect, bg, label, rgba, flash, head, person, cloud, lerp, ease, rot, INK, RED, W, H, FPS, SS, G2, G3, BROWN, MARK
JOB = os.environ.get("BDIR", "/home/claude/baby")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!":') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.08
def wt(word, n=0): return WORDS[[i for i in range(len(WS)) if WS[i] == word][n]][1]
END = WORDS[-1][2] + 0.45
YEL, SKY, BRICK, BRICK2, NAVY = (255, 226, 70), (140, 205, 240), (178, 92, 66), (150, 110, 150), (52, 70, 120)
SHIRT, SKIN = (86, 120, 170), (255, 255, 255)
# ---------------------------------------------------------------- characters
def cap(p, x, y, r):   # flat street-sweeper cap on a head centred (x, y) radius r, brim pointing RIGHT
    p.poly([(x - r * 0.98, y - r * 0.35), (x - r * 0.8, y - r * 0.95), (x + r * 0.2, y - r * 1.12), (x + r * 0.9, y - r * 0.7), (x + r * 1.0, y - r * 0.35)], NAVY, 6 * (r / 120) ** 0.5)
    p.poly([(x + r * 0.5, y - r * 0.42), (x + r * 1.55, y - r * 0.38), (x + r * 1.5, y - r * 0.22), (x + r * 0.5, y - r * 0.25)], (40, 50, 90), 5 * (r / 120) ** 0.5)
def broom(p, x0, y0, x1, y1, s, t):
    p.line([(x0, y0), (x1, y1)], 12 * s ** 0.5, BROWN)
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    bw = 70 * s; bl = 80 * s
    p.poly([(x1 + nx * bw, y1 + ny * bw), (x1 - nx * bw, y1 - ny * bw), (x1 - nx * bw * 1.3 + ux * bl, y1 - ny * bw * 1.3 + uy * bl), (x1 + nx * bw * 1.3 + ux * bl, y1 + ny * bw * 1.3 + uy * bl)], (220, 180, 90), 6)
    for k in range(5): q = (k - 2) / 2.2; p.line([(x1 + nx * bw * q, y1 + ny * bw * q), (x1 + nx * bw * q * 1.3 + ux * bl, y1 + ny * bw * q * 1.3 + uy * bl)], 3, (150, 110, 50))
def dust(p, x, y, t, n=4, s=1.0):   # puffs drift RIGHT
    for k in range(n):
        u = (t * 0.9 + k / n) % 1; p.circle(x + u * 260 * s + k * 10, y - u * 90 * s - k * 6, (18 + 40 * u) * s, fill=(205, 190, 160), w=4)
def joe(p, x, fy, s, t, face="calm", pose="stand", sweep=True, look=(1, 0), blinkok=True, ph=0):
    bob = -abs(math.sin(t * 7)) * 10 * s if pose == "walk" else 0
    person(p, x, fy, s, t, face, "hold" if sweep else pose, look=look, hair="short", shirt=SHIRT, blinkok=blinkok, ph=ph)
    if sweep:
        sw = math.sin(t * 5) * 70 * s
        broom(p, x + 90 * s, fy - 480 * s, x + 230 * s + sw, fy - 40 * s, s, t)
    cap(p, x, fy + bob - 640 * s, 120 * s)
def baby(p, x, y, s, a, t, face="calm", kid=False, look=(0, 0)):
    """Baby centred at (x, y), rotated by a. kid=True: the two-year-old (bigger, tuft of hair, shirt)."""
    f = rot(x, y, s, a); W8 = 7 * max(0.5, s) ** 0.4; fl = math.sin(t * 16) * 18
    body = (230, 150, 70) if kid else (255, 255, 255)
    for sg in (-1, 1):   # flailing arms + legs
        p.line([f(sg * 40, -40), f(sg * 110, -100 + fl * sg), f(sg * 150, -170 - fl * sg)], W8)
        p.line([f(sg * 30, 60), f(sg * 70 + fl * 0.6, 140), f(sg * 60 - fl * 0.4, 210)], W8)
    p.poly([f(-62, -70), f(62, -70), f(70, 70), f(-70, 70)], body, W8 * 0.8)
    if not kid: p.poly([f(-70, 20), f(70, 20), f(55, 95), f(-55, 95)], (255, 255, 255), W8 * 0.8)   # nappy
    hx, hy = f(0, -170 if kid else -160); hr = (100 if kid else 95) * s
    head(p, hx, hy, hr, face, look, False, "none", INK, t=t)
    if kid:
        for k in range(3): ang = a - 0.5 + k * 0.5; p.line([(hx + math.sin(ang) * hr * 0.9, hy - math.cos(ang) * hr * 0.9), (hx + math.sin(ang) * hr * 1.35, hy - math.cos(ang) * hr * 1.35)], W8)
    else:
        ang = a; p.d.arc([(hx + math.sin(ang) * hr - 22 * s) * SS, (hy - math.cos(ang) * hr - 40 * s) * SS, (hx + math.sin(ang) * hr + 22 * s) * SS, (hy - math.cos(ang) * hr + 4 * s) * SS], 180, 360, fill=INK, width=int(W8 * SS))
def speed_up(p, t, n=10, col=(255, 255, 255)):   # lines streaking UP past a falling thing
    for k in range(n):
        x = (k * 113) % W; y = (k * 371 - t * 2600) % (H + 400) - 200; p.line([(x, y), (x, y + 260)], 6, col)
def stars(p, x, y, r, t, n=4):
    for k in range(n):
        a = t * 4 + k / n * 2 * math.pi; sx, sy = x + math.cos(a) * r, y + math.sin(a) * r * 0.35
        p.poly([(sx + math.cos(j * math.pi / 5) * (26 if j % 2 == 0 else 11), sy + math.sin(j * math.pi / 5) * (26 if j % 2 == 0 else 11)) for j in range(10)], YEL, 4)
def bonk(p, x, y, t, word="BONK!"):
    g = 1 + 0.25 * math.sin(t * 22); r1, r2 = 170 * g, 85 * g
    p.poly([(x + math.cos(k * math.pi / 7) * (r1 if k % 2 == 0 else r2), y + math.sin(k * math.pi / 7) * (r1 if k % 2 == 0 else r2)) for k in range(14)], YEL, 7)
    p.text(x, y, word, 64 if len(word) < 7 else 46, RED)
# ---------------------------------------------------------------- sets
def facade(p, x0, x1, top, base, col, scroll=0.0, cols=3, lit=None):
    """brick building face with a grid of windows; scroll moves the windows UP (falling camera)."""
    rect(p, x0, top, x1, base, col, 7); fw = (x1 - x0) / cols
    for k in range(-1, 9):
        y = top + 60 + k * 300 - scroll % 300
        if y < top - 200 or y > base - 40: continue
        for c in range(cols):
            wx = x0 + fw * c + fw * 0.22; ww = fw * 0.56
            rect(p, wx, y, wx + ww, y + 190, (60, 70, 90) if lit is None else lit, 6); p.line([(wx + ww / 2, y), (wx + ww / 2, y + 190)], 5); p.line([(wx - 14, y + 200), (wx + ww + 14, y + 200)], 9)
    for k in range(0, int(base - top), 60): p.line([(x0 + 10, top + k), (x1 - 10, top + k)], 2, tuple(max(0, c - 25) for c in col))
def alley(p, t, col1=BRICK, col2=BRICK2, ground=1500, trash=True):
    bg(p, SKY); facade(p, -40, 330, -100, ground, col1, cols=1); facade(p, 750, 1120, -100, ground, col2, cols=1)
    p.d.rectangle([0, ground * SS, W * SS, H * SS], fill=(150, 140, 130)); p.line([(0, ground), (W, ground)], 7)
    p.line([(330, ground), (-40, H)], 5); p.line([(750, ground), (1120, H)], 5)
    for k in range(4): y = ground + 60 + k * 100; p.line([(330 - k * 90, y), (750 + k * 90, y)], 3, (120, 112, 104))
    if trash:
        rect(p, 820, ground - 40, 960, ground + 120, (110, 120, 120), 6); p.poly([(810, ground - 40), (970, ground - 40), (950, ground - 80), (830, ground - 80)], (130, 140, 140), 6)
def street(p, t, car=True):
    bg(p, SKY); cloud(p, (200 + t * 40) % 1400 - 200, 260, 0.8)
    for k, (x0, c, tp) in enumerate(((-40, BRICK, 380), (300, (200, 170, 120), 520), (620, BRICK2, 300), (900, (170, 120, 90), 460))): facade(p, x0, x0 + 330, tp, 1420, c, cols=2)
    p.d.rectangle([0, 1420 * SS, W * SS, H * SS], fill=(120, 120, 125)); p.line([(0, 1420), (W, 1420)], 7)
    for k in range(6): xx = (k * 260 - t * 500) % 1400 - 160; rect(p, xx, 1660, xx + 120, 1680, (240, 240, 240), 0)
    if car: oldcar(p, lerp(-300, 1300, (t * 0.35) % 1), 1620, 1.0, t)
def oldcar(p, x, y, s, t, col=(40, 40, 50)):   # 1930s car facing RIGHT
    p.poly([(x - 230 * s, y - 40 * s), (x - 200 * s, y - 120 * s), (x - 90 * s, y - 130 * s), (x - 60 * s, y - 220 * s), (x + 80 * s, y - 220 * s), (x + 120 * s, y - 130 * s), (x + 230 * s, y - 110 * s), (x + 250 * s, y - 40 * s)], col, 7)
    rect(p, x - 40 * s, y - 200 * s, x + 70 * s, y - 140 * s, (160, 215, 240), 5); p.circle(x + 240 * s, y - 90 * s, 18 * s, fill=(255, 240, 150), w=4)
    for wx in (-140, 150):
        p.circle(x + wx * s, y - 30 * s, 52 * s, fill=(30, 30, 35), w=6); a = t * 12; p.line([(x + wx * s - math.cos(a) * 30 * s, y - 30 * s - math.sin(a) * 30 * s), (x + wx * s + math.cos(a) * 30 * s, y - 30 * s + math.sin(a) * 30 * s)], 5, (180, 180, 185))
# ---------------------------------------------------------------- shots
def hook_scene(p, t, twice=True, kid=False):
    """FRAME 1 + LOOP END: camera falling with the baby, windows rushing up, Joseph far below looking up."""
    bg(p, SKY); sc = t * 1500
    facade(p, -40, 400, -400, H + 400, BRICK, sc, cols=1); facade(p, 680, 1120, -400, H + 400, BRICK2, sc + 120, cols=1)
    speed_up(p, t, 12)
    gy = 1460
    p.d.rectangle([0, gy * SS, W * SS, H * SS], fill=(150, 140, 130)); p.line([(0, gy), (W, gy)], 7)
    joe(p, 540, 1800, 0.55, t, "shock", sweep=False, pose="hands_head", look=(0, -1), blinkok=False)
    baby(p, 540 + 40 * math.sin(t * 3), 820, 1.45, 0.6 * math.sin(t * 2.5), t, "shock", kid, (0, 0.8))
    label(p, "HIT BY A FALLING BABY", 210, (255, 255, 255), 78, 8)
    if twice:
        g = 1 + 0.5 * max(0, 1 - (t - (wt("twice") - SHOTS0)) * 4) if t > wt("twice") - SHOTS0 else 0
        if g: p.text(540, 360, "TWICE", 170 * g, YEL, 10)
SHOTS0 = 0.0
def s_hook(p, t): hook_scene(p, t, True)
def s_detroit(p, t):
    street(p, t + 2); label(p, "DETROIT, 1937", 230, INK, 120, 0)
def s_name(p, t):
    alley(p, t); joe(p, 470 + t * 40, 1720, 1.0, t, "smile"); dust(p, 760 + t * 40, 1660, t)
    rect(p, 80, 1180 - 900, 1000, 1180 - 640, (255, 255, 255), 9); g = ease(t / 0.4)
    p.text(540, 345, "JOSEPH", 120 * (0.8 + 0.2 * g), RED); p.text(540, 465, "FIGLOCK", 110 * (0.8 + 0.2 * g), INK)
def s_normal(p, t):   # wide: tiny alley, sun, a bird hopping right
    alley(p, t); p.circle(540, 220, 90, fill=YEL, w=6)
    joe(p, 400 + t * 60, 1650, 0.7, t, "calm"); dust(p, 600 + t * 60, 1610, t, 3, 0.7)
    bx = 620 + t * 120; by = 1560 - abs(math.sin(t * 8)) * 40; p.circle(bx, by, 30, fill=(150, 120, 90), w=5); p.poly([(bx + 26, by - 6), (bx + 52, by), (bx + 26, by + 6)], YEL, 3)
    label(p, "NORMAL DAY", 420, INK, 110)
def s_broom(p, t):   # close-up: broom sweeping, dust puffs drifting right
    bg(p, (150, 140, 130)); p.line([(0, 1300), (W, 1300)], 6)
    for k in range(8): p.line([(k * 160 - 40, 1300), (k * 160 + 80, H)], 3, (120, 112, 104))
    sw = math.sin(t * 5) * 180; broom(p, 200 + sw * 0.4, -60, 560 + sw, 1260, 2.2, t)
    dust(p, 700 + sw, 1220, t, 6, 2.0)
    for k in range(5): x = (k * 230 + t * 120) % 1200 - 60; p.circle(x, 1420 + (k % 2) * 140, 10, fill=(90, 80, 70), w=0)
    w = ["BROOM.", "DUST.", "QUIET."][min(2, int((t + SH["broom"] - wt("dust")) >= 0) + int((t + SH["broom"] - wt("quiet")) >= 0))]
    label(p, w, 300, (255, 255, 255), 130, 8)
def s_floors(p, t):   # tilt up the building, counting floors 1-4 as the camera rises
    bg(p, SKY); u = ease(min(1, t / 1.3)); off = u * 1000
    facade(p, 200, 880, -400 + off, 2400 + off, BRICK, cols=3)
    if 1700 + off < H: p.d.rectangle([0, (1700 + off) * SS, W * SS, H * SS], fill=(150, 140, 130))
    n = min(4, 1 + int(t / 0.33))
    for k in range(n): p.text(960, 1500 + off - k * 300, str(k + 1), 80, YEL, 8)
    label(p, f"{n} FLOORS UP", 230, INK, 110)
def window_close(p, t, kid=False, out=0.0):
    bg(p, BRICK)
    for k in range(0, H, 70): p.line([(0, k), (W, k)], 3, (150, 76, 54))
    rect(p, 140, 420, 940, 1300, (70, 80, 105), 9); rect(p, 170, 450, 910, 1270, (250, 235, 200), 0)
    for sg in (-1, 1):   # curtains blowing RIGHT
        cx = 540 + sg * 260; sw = 40 * math.sin(t * 3 + sg) + 30
        p.poly([(cx - 110, 450), (cx + 110, 450), (cx + 110 + sw, 1150), (cx - 110 + sw * 0.6, 1220)], (220, 90, 100) if not kid else (90, 150, 220), 6)
    rect(p, 100, 1300, 980, 1370, (200, 190, 170), 8)
def s_window(p, t):   # a window's open: baby crawling toward the sill
    window_close(p, t); baby(p, 380 + t * 120, 1170, 0.9, 0.15 * math.sin(t * 6), t, "smile", look=(1, 0.3))
    label(p, "WINDOW'S OPEN", 230, (255, 255, 255), 100, 8)
def s_rolls(p, t):   # and a baby rolls right out (to the RIGHT, over the sill)
    window_close(p, t); u = ease(min(1, t / 1.0))
    bx = lerp(560, 1060, u); by = 1170 + u * u * 700; baby(p, bx, by, 0.9, u * 4.2, t, "shock", look=(0, 1))
    label(p, "ROLLS RIGHT OUT", 230, (255, 255, 255), 100, 8)
def s_drops(p, t):   # POV looking straight down: the alley, Joseph tiny, baby falling away from camera
    bg(p, (150, 140, 130)); z = 1 + t * 0.6
    for sg in (-1, 1): p.poly([(540 + sg * 540, 0), (540 + sg * 540, H), (540 + sg * 300 / z, 960 + 500 / z), (540 + sg * 300 / z, 960 - 500 / z)], BRICK if sg < 0 else BRICK2, 7)
    for k in range(6): u = ((k / 6) + t * 0.9) % 1; yy = lerp(960 - 450 / z, 0, u); p.line([(540 - 520 * u - 280 / z, yy), (540 - 520 * u - 280 / z, yy + 120 * u)], 4)
    p.d.ellipse([(560 - 95 * z) * SS, (1000 - 40 * z) * SS, (560 + 95 * z) * SS, (1000 + 40 * z) * SS], fill=SHIRT, outline=INK, width=int(6 * SS)); p.line([(560 + 60 * z, 1000), (560 + 170 * z, 1060)], 6 * z ** 0.5, BROWN)
    p.circle(560, 1000, 50 * z, fill=NAVY, w=6); p.poly([(560 + 30 * z, 985), (560 + 85 * z, 990), (560 + 85 * z, 1010), (560 + 30 * z, 1015)], (40, 50, 90), 4)
    p.text(560, 1000 + 110 * z, "JOSEPH", 34 * z, (255, 255, 255), 4)
    s = 1.1 - t * 0.35; baby(p, 540 + 40 * math.sin(t * 4), 700 + t * 160, max(0.3, s), t * 3, t, "shock", look=(0, 1))
    speed_up(p, t, 8); label(p, "IT DROPS...", 230, (255, 255, 255), 120, 8)
def s_lands(p, t):   # lands straight on Joseph's head: BONK
    alley(p, t); u = min(1, t / 0.45); hit = t > 0.45
    if not hit: baby(p, 540, lerp(-250, 860, u * u), 0.8, t * 6, t, "shock", look=(0, 1)); joe(p, 520, 1720, 1.0, t, "calm", sweep=True)
    else:
        sq = max(0, 1 - (t - 0.45) * 3) * 0.12
        joe(p, 520, 1720, 1.0 - sq, t, "shock", sweep=False, pose="hands_head", blinkok=False); baby(p, 540, 830, 0.8, 0.2, t, "shock")
        bonk(p, 830, 700, t); stars(p, 520, 960, 230, t)
    label(p, "ON HIS HEAD", 230, INK, 120)
def s_hurt(p, t):   # both hurt: Joseph sitting dazed with a bandage, baby with a plaster
    alley(p, t, trash=False)
    person(p, 420, 1740, 0.95, t, "sad", "tired", hair="short", shirt=SHIRT); cap(p, 420, 1740 - 640 * 0.95, 114)
    p.poly([(380, 1050), (520, 1030), (530, 1080), (390, 1100)], (255, 255, 255), 5); p.line([(450, 1040), (455, 1090)], 4, RED)
    baby(p, 780, 1580, 0.8, 0.0, t, "sad"); stars(p, 430, 960, 160, t, 3)
    label(p, "BOTH HURT...", 230, INK, 120)
def s_live(p, t):   # but they both live: hugging, hearts
    alley(p, t, trash=False); joe(p, 470, 1740, 1.0, t, "smile", sweep=False, pose="hold"); baby(p, 640, 1250, 0.7, 0.1 * math.sin(t * 3), t, "smile")
    for k in range(3): u = (t * 0.7 + k / 3) % 1; hx, hy = 700 + k * 90 + u * 120, 1000 - u * 400; p.poly([(hx, hy + 30), (hx - 40, hy - 5), (hx - 22, hy - 30), (hx, hy - 15), (hx + 22, hy - 30), (hx + 40, hy - 5)], (235, 70, 90), 4)
    label(p, "BOTH LIVE", 230, RED, 140, 0)
def s_once(p, t):   # once in a lifetime, right? Joseph relaxed, shrugging, 1-in-a-million card
    bg(p, (240, 225, 190)); g = ease(t / 0.4)
    rect(p, 140, 380, 940, 820, (255, 255, 255), 9); p.text(540, 520, "1 IN A", 110 * (0.8 + 0.2 * g), INK); p.text(540, 680, "LIFETIME", 120 * (0.8 + 0.2 * g), RED)
    joe(p, 540, 1780, 1.05, t, "smile", sweep=False, pose="wave")
def s_year(p, t):   # a year later: calendar pages fly off to the RIGHT, 1937 -> 1938
    bg(p, (240, 225, 190)); rect(p, 240, 560, 840, 1360, (255, 255, 255), 9); rect(p, 240, 560, 840, 700, RED, 9)
    for k in range(4): p.circle(320 + k * 150, 560, 22, fill=(200, 200, 200), w=5)
    n = min(12, int(t * 15)); flipping = n < 12
    p.text(540, 1000, "1938" if not flipping else "1937", 190, INK)
    if flipping:
        u = (t * 15) % 1; f = rot(540 + u * 700, 1000 - u * 300, 1, u * 1.6); p.poly([f(-300, -300), f(300, -300), f(300, 360), f(-300, 360)], (250, 250, 245), 7)
    label(p, "A YEAR LATER", 300, INK, 120)
def s_diff(p, t):   # a different alley (green, laundry lines), sweeping again
    alley(p, t, (90, 140, 110), (210, 180, 120))
    for k, cx in enumerate((420, 560, 700)): sw = 8 * math.sin(t * 3 + k); p.poly([(cx - 50, 640), (cx + 50, 640), (cx + 55 + sw, 780), (cx - 55 + sw, 780)], [(220, 90, 90), (90, 140, 220), (240, 200, 80)][k], 5)
    p.line([(330, 630), (750, 640)], 5)
    joe(p, 430 + t * 50, 1720, 1.0, t, "smile"); dust(p, 720 + t * 50, 1660, t)
    label(p, "DIFFERENT ALLEY", 230, INK, 100)
def s_window2(p, t):   # another open window
    window_close(p, t, kid=True); baby(p, 430 + t * 60, 1130, 0.85, 0.1 * math.sin(t * 5), t, "smile", True, (1, 0.4))
    label(p, "ANOTHER WINDOW", 230, (255, 255, 255), 100, 8)
def s_kid(p, t):   # another baby, two years old: close-up toddler leaning out
    window_close(p, t, kid=True); baby(p, 560 + 20 * math.sin(t * 2), 1080, 1.4, 0.15 + 0.08 * math.sin(t * 3), t, "smile", True, (1, 0.6))
    g = ease(t / 0.35); p.text(540, 1600, "2 YEARS OLD", 120 * (0.8 + 0.2 * g), YEL, 9)
    label(p, "ANOTHER BABY", 230, (255, 255, 255), 110, 8)
def s_fall2(p, t): hook_scene(p, t + 0.8, False, True); p.text(540, 360, "4 FLOORS...", 110, YEL, 9)
def s_again(p, t):   # lands on Joseph. Again. BONK 2
    alley(p, t, (90, 140, 110), (210, 180, 120)); u = min(1, t / 0.4); hit = t > 0.4
    if not hit: baby(p, 540, lerp(-250, 830, u * u), 0.8, t * 6, t, "shock", True, (0, 1)); joe(p, 520, 1720, 1.0, t, "calm")
    else:
        joe(p, 520, 1720, 0.95, t, "shock", sweep=False, pose="hands_head", blinkok=False); baby(p, 545, 800, 0.8, -0.15, t, "shock", True)
        bonk(p, 830, 690, t, "BONK x2"); stars(p, 520, 960, 230, t)
    if t + SH["again"] >= wt("again") - 0.05: label(p, "AGAIN.", 300, RED, 170, 0)
def s_survive(p, t):   # and again... they both survive
    alley(p, t, (90, 140, 110), (210, 180, 120), trash=False)
    person(p, 420, 1740, 0.95, t, "smile", "wave", hair="short", shirt=SHIRT); cap(p, 420, 1740 - 640 * 0.95, 114)
    p.poly([(380, 1050), (520, 1030), (530, 1080), (390, 1100)], (255, 255, 255), 5)
    baby(p, 780, 1560, 0.85, 0.0, t, "smile", True)
    label(p, "BOTH SURVIVE", 230, INK, 110); label(p, "AGAIN", 360, RED, 120)
def s_paper(p, t):   # it even made the magazine: newspaper spins in from the left
    bg(p, (60, 66, 90)); u = ease(min(1, t / 0.35)); f = rot(lerp(-300, 540, u), 1000, lerp(0.3, 1, u), (1 - u) * -6.0)
    p.poly([f(-400, -560), f(400, -560), f(400, 560), f(-400, 560)], (245, 240, 225), 8)
    if u > 0.9:
        p.text(540, 560, "MAGAZINE  1938", 50, INK); p.line([(170, 610), (910, 610)], 5)
        p.text(540, 710, "MAN HIT BY", 90, INK); p.text(540, 830, "FALLING BABY", 90, RED); p.text(540, 945, "...AGAIN", 90, INK)
        rect(p, 200, 1040, 880, 1490, (220, 215, 200), 5); joe(p, 470, 1470, 0.45, t, "shock", sweep=False, pose="hands_head", blinkok=False); baby(p, 480, 1130, 0.3, 0.1, t, "shock")
def s_would(p, t):   # would you ever walk under a window again? looking up at rows of windows
    bg(p, SKY); sc = t * 60; facade(p, 60, 1020, -200, 1500, BRICK, sc, cols=3)
    p.d.rectangle([0, 1500 * SS, W * SS, H * SS], fill=(150, 140, 130)); p.line([(0, 1500), (W, 1500)], 6)
    for k in range(3): p.circle(250 + k * 290, 700 + (k % 2) * 300 - sc % 300, 0, fill=None, w=0)
    label(p, "WOULD YOU WALK", 240, (255, 255, 255), 100, 8); label(p, "UNDER A WINDOW?", 360, YEL, 96, 8)
    person(p, 540, 1760, 0.9, t, "shock", "stand", look=(0, -1), hair="curly", shirt=(220, 90, 70))
def s_did(p, t):   # because Joseph did: walking right under the windows, whistling
    street(p, t, car=False); joe(p, 280 + t * 160, 1720, 0.95, t, "smile", sweep=False, pose="walk")
    for k in range(3): u = (t * 1.3 + k / 3) % 1; p.text(420 + t * 160 + u * 120, 1000 - u * 160, "~", 70, INK)
    label(p, "JOSEPH DID", 230, INK, 120)
def s_loop(p, t): hook_scene(p, t - (END - SH['loop']), False)
S = [("a man got", s_hook, 1.0, 1.06, 0), ("detroit nineteen", s_detroit, 1.08, 1.0, 0), ("joseph figlock is", s_name, 1.0, 1.08, 0),
     ("normal day", s_normal, 1.12, 1.0, 0), ("broom dust quiet", s_broom, 1.0, 1.1, 0), ("then four floors", s_floors, 1.0, 1.05, 0),
     ("a window's open", s_window, 1.0, 1.1, 0), ("and a baby rolls", s_rolls, 1.05, 1.0, 4), ("it drops", s_drops, 1.0, 1.15, 0),
     ("and lands straight", s_lands, 1.0, 1.06, 0), ("they both get", s_hurt, 1.1, 1.0, 0), ("but they both", s_live, 1.0, 1.08, 0),
     ("once in a", s_once, 1.0, 1.08, 0), ("a year later", s_year, 1.06, 1.0, 0), ("joseph's sweeping a", s_diff, 1.0, 1.08, 0),
     ("another open window", s_window2, 1.08, 1.0, 0), ("another baby two", s_kid, 1.0, 1.1, 0), ("four floors and", s_fall2, 1.0, 1.06, 0),
     ("and it lands", s_again, 1.0, 1.06, 0), ("and again they", s_survive, 1.08, 1.0, 0), ("it even made", s_paper, 1.0, 1.06, 0),
     ("so would you", s_would, 1.0, 1.1, 0), ("because joseph did", s_did, 1.05, 1.0, 0), ("and that's how", s_loop, 1.06, 1.0, 0)]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
SH = {s[1].__name__[2:]: SHOTS[i][0] for i, s in enumerate(S)}
# impact shake: driven by the real BONK times
HITS = [SH["lands"] + 0.45, SH["again"] + 0.4]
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
    z = lerp(st[2], st[3], ease(u)); shk = sum(22 * math.exp(-(T - h) * 5) for h in HITS if T >= h)
    if shk > 0.5: z = max(z, 1.03)
    cx, cy = W * SS / 2 + shk * math.sin(T * 63) * SS, H * SS / 2 + shk * math.cos(T * 47) * SS; hw, hh = W * SS / 2 / z, H * SS / 2 / z
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    o = im.resize((W, H), Image.LANCZOS, box=(cx - hw, cy - hh, cx + hw, cy + hh))
    if t < 0.1 and 0 < i < len(SHOTS) - 1: o = Image.blend(Image.new("RGB", (W, H), (255, 255, 255)), o, 0.6 + t / 0.1 * 0.4)
    subtitle(o, T)
    return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.25, 0.8):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 0, 0)); tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]; sh.save(f"{JOB}/review.png"); print(len(SHOTS), END)
    elif sys.argv[1] == "one":
        frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))):
            pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
