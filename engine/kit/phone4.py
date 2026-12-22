"""Your phone is dirtier than a toilet seat. v4 (3rd review fixes). v3 (2nd review fixes). v2 (after the fresh-eyes review): every line acted out, readable props,
sickly green germs ON the screen, real sink/toilet/bus/lab, meaning-based captions, seamless loop (ends in a copy of the
opening bathroom with the same framing). Came True look, ONE continuous world, gliding camera, only cut = the loop.
python3 phone2.py still t.. | render [ONLY=a,b]"""
import sys, os, math, json, random
sys.path.insert(0, "/home/claude/kit")
import ctrun as R; sys.modules.setdefault("run", R)
from y3026 import *
import ctcam as CC
import side as SD
import handpos
from fx import sparkles
from locations import rug
JOB = "/home/claude/watchlumo-studio/jobs/2026-12-29-phone"; END = 51.1
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json")) if not w.startswith("[")]
def WT(s, n=0): return [w[1] for w in WORDS if w[0].strip('.,?!"').lower() == s][n]
FY = 1800
def cl(x): return max(0.0, min(1.0, x))
def kf(keys, t):
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1: return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]
def lin_(keys, t):
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u) * .35 + u * .65
            return v0 + (v1 - v0) * u
    return keys[-1][1]
T_TEN2, T_BACT, T_CLEANS, T_NOBODY = WT("ten", 1), WT("bacteria"), WT("cleans"), WT("nobody")
T_KITCH, T_BUS, T_GYM, T_SURVEY, T_EIGHT = WT("kitchen"), WT("bus"), WT("gym"), WT("survey"), WT("eight")
T_WASH, T_PICK, T_TWO, T_EVERY, T_PUTS, T_GOOD, T_SCI2, T_HARM, T_WIPE, T_NEXT, T_PRESS, T_FACE = (WT("wash"), WT("pick"), WT("two"), WT("every"), WT("puts"),
    WT("good"), WT("scientists", 1), WT("harmless"), WT("wipe"), WT("next"), WT("press"), WT("face"))

MEc = dict(ME, c_ear=True)
B1, B2, B3 = guy(3), random_casual("mom", 8, MUM), random_casual("mom", 21, MUM)
SCI1 = dress_as(B1, "scientist", "man"); SCI2 = dress_as(B2, "scientist", "mom"); CLEANER = dress_as(B3, "cleaner", "mom")
HOLD = dict(L=(20, 10, False), R=(40, 175, True))            # hand ~ (x+159, fy-460)
AWAY = dict(L=(20, 10, False), R=(10, 150, False))           # arm out, holding it away (hand ~ x+152, fy-421)
REACH = dict(L=(20, 10, False), R=(-20, 40, True))           # hand low (x+110, fy-247)
COUNTERP = dict(L=(20, 10, False), R=(-15, 100, False))      # hand (x+157, fy-347)
CHEER = dict(L=(60, 120, False), R=(60, 120, False))
POINTR = dict(L=(20, 10, False), R=(88, 90, False))
WAVE = dict(L=(20, 10, False), R=(120, 165, False))
def SCRUB(t): return dict(L=(20, 10, False), R=(-25 + 12 * math.sin(t * 14), 20 + 15 * math.sin(t * 14), True))
def q6(v, n=6): return round(v * n) / n
def hand(kind, st, pose, fy=1800, sc=1.0, x=540):
    st = {id(SCI1): B1, id(SCI2): B2, id(CLEANER): B3}.get(id(st), st); mul = 1.0
    if kind == "man": kind, st, mul = "mom", B2, 1.1
    h = handpos.hands(kind, st, 540, 1800, 1.0, pose); sc = sc * mul
    return {k: (x + (v[0] - 540) * sc, fy + (v[1] - 1800) * sc) if v is not None else None for k, v in h.items()}

# ======================================================== props
PS = .75                                                      # phone scale
def phone(c, x, y, s, rot, t, feed=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rrect(q, -55, -100, 55, 100, 18), H_("#2a2d3a"))
    c.save(); rrect(c, -44, -84, 44, 84, 10); c.clip(); c.set_source_rgb(*H_("#eaf6ff")); c.paint()
    if feed:                                                  # a scrolling feed on the screen
        off = (t * 60) % 70
        for i in range(-1, 4):
            y0 = -84 + i * 70 - off; c.set_source_rgb(*H_(("#ff9fb0", "#9fd6ff", "#ffe08a", "#b8f0a8")[(i + int(t * 60 // 70)) % 4])); c.rectangle(-36, y0 + 6, 72, 40); c.fill()
            c.set_source_rgb(*H_("#c4cfdb")); c.rectangle(-36, y0 + 52, 50, 6); c.fill()
    c.restore()
    A.shape(lambda q: rrect(q, -16, -96, 16, -88, 4), H_("#2a2d3a"), ol=False); c.restore()
GCOL = ("#7cc242", "#b5d334", "#5fae3a", "#d9d23a", "#8fbf2f")
def germ(c, x, y, s, t, col, mood="evil", seed=0):
    if s < .02: return
    c.save(); c.translate(x, y + 4 * math.sin(t * 7 + seed)); c.scale(s, s); c.rotate(.15 * math.sin(t * 5 + seed)); A = Art(c, 5, OLC)
    w = 1 + .1 * math.sin(t * 9 + seed)
    for k in range(8):
        a = k / 8 * 6.283 + seed; A.limb([(math.cos(a) * 30, math.sin(a) * 30), (math.cos(a) * 48, math.sin(a) * 48)], 8, H_(col)); A.ell(math.cos(a) * 50, math.sin(a) * 50, 6, 6, H_(col))
    A.ell(0, 0, 38 * w, 35 / w, H_(col))
    if mood == "sleepy":
        c.set_source_rgb(*OLC); c.set_line_width(4)
        for dx in (-13, 13): c.arc(dx, -4, 8, .2, 2.94); c.stroke()
        c.arc(0, 14, 5, 0, 6.3); c.stroke()
    else:
        for dx in (-13, 13): A.ell(dx, -5, 10, 12, (1, 1, 1)); A.ell(dx + 2 * math.sin(t * 3 + seed), -3, 5, 6, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(5); c.move_to(-24, -22); c.line_to(-6, -13); c.move_to(24, -22); c.line_to(6, -13); c.stroke()
        A.shape(lambda q: (q.move_to(-16, 9), q.curve_to(-8, 24, 8, 24, 16, 9), q.close_path()), (1, 1, 1))
        c.set_line_width(2.5); c.move_to(-5, 10); c.line_to(-5, 19); c.move_to(5, 10); c.line_to(5, 19); c.stroke()
    c.restore()
OFFS = [(-48, -64), (48, -28), (-50, 22), (46, 66), (6, 96), (-34, 92), (50, -86), (-46, -98), (14, -104), (-20, 40), (24, 10)] + [(0, 0)] * 30
def germs_on(c, x, y, s, rot, n, t, mood="evil", pop=None, sleepy=0, right_only=False, gs=.6):
    cr, sr = math.cos(rot), math.sin(rot)
    for i in range(int(n)):
        ox, oy = OFFS[i]
        if right_only and ox < 0: ox = -ox
        ox *= s; oy *= s; q = 1.0
        if pop is not None: q = back(cl((pop - i * .1) / .25), 1.8) if pop - i * .1 < .25 else 1.0
        if q <= 0: continue
        m = "sleepy" if i < sleepy else mood
        germ(c, x + ox * cr - oy * sr, y + ox * sr + oy * cr, gs * s * q, t, GCOL[i % 5], m, i)
def stink(c, x, y, t, k=1.0):
    if k <= 0: return
    c.set_line_width(7); c.set_line_cap(1)
    for i in range(3):
        u = (t * .8 + i / 3) % 1; c.set_source_rgba(.45, .7, .2, .75 * (1 - u) * k); xx = x - 40 + i * 40
        c.move_to(xx, y - u * 140)
        for j in range(6): c.line_to(xx + 12 * math.sin(j * 1.6 + t * 4), y - u * 140 - j * 18)
        c.stroke()
def splat(c, x, y, s=1.0):
    A = Art(c, 4, OLC); A.ell(x, y, 34 * s, 10 * s, H_("#8fc23a")); A.ell(x + 30 * s, y + 4 * s, 9 * s, 5 * s, H_("#8fc23a")); A.ell(x - 32 * s, y - 2 * s, 7 * s, 4 * s, H_("#8fc23a"))
def toilet(c, x, fy, s=1.0, shine=0.0, tank_w=120, tank_top=560):
    A = Art(c, 8, OLC)
    A.shape(lambda q: rrect(q, x - tank_w * s, fy - tank_top * s, x + tank_w * s, fy - 330 * s, 22 * s), (1, 1, 1))
    A.shape(lambda q: rrect(q, x - 40 * s, fy - (tank_top + 30) * s, x + 40 * s, fy - tank_top * s, 8 * s), H_("#dfe6ef"))
    A.poly([(x - 70 * s, fy - 220 * s), (x + 70 * s, fy - 220 * s), (x + 55 * s, fy), (x - 55 * s, fy)], (1, 1, 1))
    A.shape(lambda q: (q.move_to(x - 190 * s, fy - 330 * s), q.curve_to(x - 190 * s, fy - 150 * s, x + 190 * s, fy - 150 * s, x + 190 * s, fy - 330 * s), q.close_path()), (1, 1, 1))
    A.shape(lambda q: rrect(q, x - 205 * s, fy - 352 * s, x + 205 * s, fy - 312 * s, 18 * s), H_("#e9eef5"))
    if shine > 0:
        c.set_source_rgba(1, 1, 1, .95 * shine); c.set_line_width(10 * s)
        c.move_to(x - 80 * s, fy - 300 * s); c.line_to(x - 30 * s, fy - 230 * s); c.move_to(x - tank_w * s + 30 * s, fy - (tank_top - 30) * s); c.line_to(x - tank_w * s + 30 * s, fy - 380 * s); c.stroke()
def roll(c, x, y):
    A = Art(c, 6, OLC); A.limb([(x - 40, y - 30), (x + 40, y - 30)], 8, H_("#9aa0aa")); A.ell(x, y, 38, 38, (1, 1, 1)); A.ell(x, y, 12, 12, H_("#d6dbe2"))
    A.poly([(x + 20, y + 20), (x + 38, y + 10), (x + 38, y + 90), (x + 20, y + 90)], (1, 1, 1), smooth=False)
def sink(c, x, fy, s=1.0, water=0.0, t=0):
    A = Art(c, 8, OLC)
    A.poly([(x - 50 * s, fy - 520 * s), (x + 50 * s, fy - 520 * s), (x + 40 * s, fy), (x - 40 * s, fy)], (1, 1, 1))
    A.shape(lambda q: (q.move_to(x - 200 * s, fy - 640 * s), q.line_to(x + 200 * s, fy - 640 * s), q.curve_to(x + 200 * s, fy - 500 * s, x - 200 * s, fy - 500 * s, x - 200 * s, fy - 640 * s), q.close_path()), (1, 1, 1))
    A.ell(x, fy - 630 * s, 170 * s, 22 * s, H_("#dfe9f2"), ol=False)
    A.limb([(x + 20 * s, fy - 640 * s), (x + 20 * s, fy - 740 * s), (x - 70 * s, fy - 740 * s), (x - 70 * s, fy - 705 * s)], 20 * s, H_("#b9c2cb"))
    if water > 0:
        c.set_source_rgba(.45, .75, 1, .9); c.set_line_width(16 * s); c.move_to(x - 70 * s, fy - 695 * s); c.line_to(x - 70 * s + 3 * math.sin(t * 30), fy - 600 * s); c.stroke()
def bubbles_at(c, x, y, t, n=8, spread=90):
    for i in range(n):
        r = random.Random(i); yy = y - ((t * 90 + i * 37) % 160); xx = x + r.uniform(-spread, spread) + 8 * math.sin(t * 2 + i)
        c.arc(xx, yy, r.uniform(8, 20), 0, 6.3); c.set_source_rgba(1, 1, 1, .8); c.fill_preserve(); c.set_source_rgba(.4, .6, .9, .9); c.set_line_width(3); c.stroke()
def bench(c, x, y, w):
    A = Art(c, 8, OLC); A.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 40), (x - w / 2, y + 40)], H_("#ffffff"), smooth=False)
    A.poly([(x - w / 2 + 20, y + 40), (x + w / 2 - 20, y + 40), (x + w / 2 - 20, FY), (x - w / 2 + 20, FY)], H_("#4a6fa5"), smooth=False)
    for k in range(3): A.poly([(x - w / 2 + 40 + k * (w - 80) / 3, y + 70), (x - w / 2 + 30 + (k + 1) * (w - 80) / 3, y + 70), (x - w / 2 + 30 + (k + 1) * (w - 80) / 3, FY - 30), (x - w / 2 + 40 + k * (w - 80) / 3, FY - 30)], H_("#5a82bd"), smooth=False)
def microscope(c, x, y, s=1.0):
    A = Art(c, 7, OLC); A.poly([(x - 70 * s, y), (x + 70 * s, y), (x + 60 * s, y - 24 * s), (x - 60 * s, y - 24 * s)], H_("#2f3a4f"), smooth=False)
    A.limb([(x + 30 * s, y - 24 * s), (x + 40 * s, y - 140 * s), (x - 10 * s, y - 200 * s)], 26 * s, H_("#e9eef5"))
    A.poly([(x - 40 * s, y - 260 * s), (x - 5 * s, y - 275 * s), (x + 25 * s, y - 160 * s), (x - 10 * s, y - 150 * s)], H_("#e9eef5"), smooth=False)
    A.limb([(x - 22 * s, y - 150 * s), (x - 22 * s, y - 95 * s)], 18 * s, H_("#9aa0aa")); A.poly([(x - 60 * s, y - 80 * s), (x + 40 * s, y - 80 * s), (x + 40 * s, y - 66 * s), (x - 60 * s, y - 66 * s)], H_("#2f3a4f"), smooth=False)
def flask(c, x, y, s, col):
    A = Art(c, 6, OLC); A.shape(lambda q: (q.move_to(x - 18 * s, y - 120 * s), q.line_to(x + 18 * s, y - 120 * s), q.line_to(x + 18 * s, y - 70 * s), q.line_to(x + 60 * s, y), q.line_to(x - 60 * s, y), q.line_to(x - 18 * s, y - 70 * s), q.close_path()), (.92, .97, 1))
    A.shape(lambda q: (q.move_to(x - 40 * s, y - 30 * s), q.line_to(x + 40 * s, y - 30 * s), q.line_to(x + 60 * s, y), q.line_to(x - 60 * s, y), q.close_path()), H_(col))
def petri(c, x, y, s, n, t, k, label, over=0):
    if k <= 0: return
    q = back(min(1, k), 1.8) * s; c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 7, OLC)
    A.ell(0, 0, 140, 56, H_("#bfe3ff")); A.ell(0, -4, 124, 44, H_("#f7f0cf"), ol=False)
    c.set_source_rgb(*H_("#5aa9e6")); c.set_line_width(10); c.save(); c.scale(1, 56 / 140); c.arc(0, 0, 135, 0, 6.3); c.restore(); c.stroke()
    r = random.Random(4); c.set_source_rgb(*H_("#9cc24a"))
    for i in range(n * 3): c.arc(r.uniform(-100, 100), r.uniform(-30, 26), r.uniform(3, 7), 0, 6.3); c.fill()
    for i in range(n): germ(c, r.uniform(-85, 85), r.uniform(-22, 14), .34, t, GCOL[i % 5], "evil", i)
    for i in range(over): germ(c, r.uniform(-90, 90), -40 - r.uniform(0, 70) - 20 * (i % 3), .36, t, GCOL[(i + 2) % 5], "evil", i + 40)
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(7); c.arc(-50, -14, 70, 3.6, 4.4); c.stroke()
    if label:
        A.shape(lambda q_: rrect(q_, -95, 36, 95, 96, 12), (1, 1, 1)); text(c, label, 0, 82, 44, H_("#c0392b") if label == "PHONE" else OLC)
    c.restore()
def counter_ui(c, v, x, y, k):
    if k <= 0: return
    q = back(min(1, k / .25), 1.6); c.save(); c.translate(x, y); c.scale(q, q)
    rrect(c, -230, -110, 230, 110, 34); c.set_source_rgb(*H_("#10142e")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(9); c.stroke()
    text(c, f"{int(v):,}", 0, 10, 110, H_("#ffd23f")); text(c, "TOUCHES A DAY", 0, 78, 38, (1, 1, 1)); c.restore()
def icons_ui(c, k, lit, t):
    if k <= 0: return
    q = back(min(1, k / .25), 1.6); c.save(); c.translate(540, 762); c.scale(q * .8, q * .8)
    rrect(c, -480, -230, 480, 230, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    text(c, "8 OUT OF 10", 0, -150, 72, H_("#ffd23f"))
    for i in range(10):
        r_, col = divmod(i, 5); x = -360 + col * 180; y = -40 + r_ * 150; on = i < lit; A = Art(c, 6, OLC)
        A.ell(x, y + 50, 56, 36, H_("#ff7a1a") if on else H_("#555a66")); A.ell(x, y - 10, 44, 44, H_("#f6c9a0") if on else H_("#8a8f99"))
        if on: phone(c, x + 44, y + 26, .36, -.2, t, False)
    c.restore()

# ======================================================== the world
def room(c, x0, x1, top, bot, floor):
    c.set_source(lin(300, FY, (0, top), (1, bot))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*H_(floor)); c.rectangle(x0, FY, x1 - x0, 1000); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(x0, FY - 14, x1 - x0, 18); c.fill()
def tiles(c, x0, x1, y0, y1, col="#ffffff", a=.35):
    c.set_source_rgba(*H_(col), a); c.set_line_width(4)
    for x in range(int(x0), int(x1), 110): c.move_to(x, y0); c.line_to(x, y1)
    for y in range(int(y0), int(y1), 110): c.move_to(x0, y); c.line_to(x1, y)
    c.stroke()
def divider(c, x, col="#e9e4da"):
    A = Art(c, 9, OLC); A.poly([(x - 70, -600), (x + 70, -600), (x + 70, 880), (x - 70, 880)], H_(col), smooth=False)
    for sg in (-1, 1): A.poly([(x + sg * 70 - 14, 860), (x + sg * 70 + 14, 860), (x + sg * 70 + 14, FY), (x + sg * 70 - 14, FY)], (1, 1, 1), smooth=False)
    A.poly([(x - 90, 860), (x + 90, 860), (x + 90, 890), (x - 90, 890)], (1, 1, 1), smooth=False)
def ceiling(c, x0, x1, col="#2a2440"):
    c.set_source_rgb(*H_(col)); c.rectangle(x0, -600, x1 - x0, 960); c.fill(); A = Art(c, 7, OLC)
    for x in range(int(x0) + 260, int(x1), 560):
        A.limb([(x, 360), (x, 430)], 6, H_("#555a66")); A.shape(lambda q: (q.move_to(x - 70, 500), q.line_to(x + 70, 500), q.line_to(x + 40, 430), q.line_to(x - 40, 430), q.close_path()), H_("#ffd23f"))
        g = cairo.RadialGradient(x, 520, 10, x, 520, 420); g.add_color_stop_rgba(0, 1, .95, .7, .22); g.add_color_stop_rgba(1, 1, .95, .7, 0); c.set_source(g); c.rectangle(x - 420, 500, 840, 900); c.fill()
def sign(c, x, y, txt, bg="#ffffff", fg="#2a6fd6", w=300):
    A = Art(c, 8, OLC); A.poly([(x - w / 2, y - 70), (x + w / 2, y - 70), (x + w / 2, y + 70), (x - w / 2, y + 70)], H_(bg), smooth=False); text(c, txt, x, y + 30, 84, H_(fg))
LAB = (-2300, -200); BATH = (-200, 1250); KIT = (1250, 1950); BUS = (1950, 2750); GYM = (2750, 3250); LOO = (3250, 4550); LIV = (4550, 5450)
DX = 5650; BATHB = (BATH[0] + DX, BATH[1] + DX)
TOILET1, SINK1, JA = 300, 1060, 500
LABTOILET, BENCHX, DISH_T, DISH_P, WOMX = -1950, -1250, -1130, -1400, -1680
COUNTER, SEATX, MATX, TOILET2, SINK2, SOFA = 1700, 2200, 3000, 3750, 4290, 5100
def bath(c, t, shine):
    room(c, *BATH, "#cfeaf5", "#a9d8ea", "#e9e4da"); tiles(c, BATH[0], BATH[1], 1000, FY, "#ffffff", .45); ceiling(c, *BATH, "#2a3a4a")
    P.plant(c, 1180, FY, 1.1); divider(c, BATH[0], "#bfe3f7"); roll(c, TOILET1 - 290, 1330); shelf_(c, 1060, 1000)
    A = Art(c, 7, OLC); A.limb([(-70, 1120), (60, 1120)], 10, H_("#9aa0aa")); A.poly([(-50, 1120), (40, 1120), (40, 1400), (-50, 1400)], H_("#ff9fb0"), smooth=False)   # towel
    toilet(c, TOILET1, FY, 1.0, shine)
    if shine and (t < 4.7 or t > 47.0 or T_CLEANS < t < 15.8): sparkles(c, TOILET1 + 20, FY - 420, t, 6, 220, 1.1, 2)   # behind him
def shelf_(c, x, y):
    A = Art(c, 7, OLC); A.poly([(x - 150, y), (x + 150, y), (x + 150, y + 18), (x - 150, y + 18)], (1, 1, 1), smooth=False)
    for i, (col, h) in enumerate((("#3fa7ff", 90), ("#ff9fb0", 70), ("#ffd23f", 110), ("#35a36a", 80))): A.shape(lambda q: rrect(q, x - 120 + i * 65, y - h, x - 80 + i * 65, y, 10), H_(col))
def window_day(c, x, y, t):
    """window whose sky goes day > night > day during "...times a day" """
    u = cl((t - 34.6) / 2.2); night = math.sin(math.pi * u)
    c.save(); c.rectangle(x - 110, y - 130, 220, 260); c.clip()
    top = (0.55 - .45 * night, 0.78 - .65 * night, 0.98 - .6 * night); c.set_source_rgb(*top); c.paint()
    ang = math.pi * (1 - u) ; sx, sy = x + 90 * math.cos(ang * 2) if False else x - 80 + 160 * u, y + 60 - 120 * math.sin(math.pi * u)
    A = Art(c, 5, OLC)
    if night < .5: A.ell(sx, sy, 30, 30, H_("#ffd23f"))
    else: A.ell(sx, sy, 26, 26, H_("#f3f1d8")); A.ell(sx + 12, sy - 8, 22, 22, top, ol=False)
    c.restore(); A = Art(c, 10, OLC); A.poly([(x - 110, y - 130), (x + 110, y - 130), (x + 110, y + 130), (x - 110, y + 130)], (1, 1, 1, 0), smooth=False) if False else None
    c.set_source_rgb(*OLC); c.set_line_width(12); c.rectangle(x - 110, y - 130, 220, 260); c.stroke(); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.move_to(x, y - 130); c.line_to(x, y + 130); c.move_to(x - 110, y); c.line_to(x + 110, y); c.stroke()
def world(c, t, v):
    lo, hi = v.x - W / v.z - 100, v.x + W / v.z + 100
    def vis(r): return r[1] > lo and r[0] < hi
    if vis(LAB):
        room(c, *LAB, "#f6f9fd", "#e1e9f2", "#d5dde6"); ceiling(c, *LAB, "#24304a"); tiles(c, LAB[0], LAB[1], FY, FY + 600, "#aebccc", .6)
        sign(c, -1020, 1060, "LAB"); A = Art(c, 7, OLC)
        A.poly([(-2140, 1040), (-2020, 1240), (-2260, 1240)], H_("#ffd23f"), smooth=False); text(c, "!", -2140, 1225, 90, OLC)
        P.fridge(c, -560, FY, 1.6)
        bench(c, BENCHX, 1430, 700); microscope(c, BENCHX + 250, 1430, 1.0)
        for i, col in enumerate(("#3fa7ff", "#5fd35f")): flask(c, BENCHX - 300 + i * 60, 1430, .55, col)
        toilet(c, LABTOILET, FY, .8, 0)
    if vis(BATH): bath(c, t, 1.0 if (t < 4.7 or T_CLEANS < t < 15.8) else 0)
    if vis(BATHB): c.save(); c.translate(DX, 0); bath(c, t, 1.0); c.restore()
    if vis(KIT):
        room(c, *KIT, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, *KIT); P.window(c, 1450, 900, 1.0); P.kitchen_unit(c, COUNTER, FY, 1.6, "#2bb5a5", width=420, hob=False, sink=False)
        P.wall_clock(c, 1860, 1000, 1.0, 8, 5); divider(c, KIT[0], "#cfeaf5")
        rr = random.Random(9); A = Art(c, 4, OLC)
        for i in range(7): A.ell(COUNTER - 150 + rr.uniform(0, 300), FY - 326 + rr.uniform(-3, 3), 6, 3, H_("#a0642e"))
    if vis(BUS):                                                                             # a long bus with its front wall cut away
        x0, x1 = BUS; outside_(c, x0 - 40, x1 + 40); A = Art(c, 10, OLC)
        A.shape(lambda q: rrect(q, x0 + 10, 800, x1 - 10, FY - 30, 70), H_("#d8232f"))
        A.shape(lambda q: rrect(q, x0 + 50, 870, x1 - 50, FY - 60, 30), H_("#f0e6d6"))
        c.save(); c.rectangle(x0 + 70, 930, x1 - x0 - 140, 290); c.clip(); c.set_source(lin(930, 1220, (0, "#8fd0ff"), (1, "#dff1fb"))); c.paint()
        for i in range(6): tx = x0 + ((i * 220 - t * 600) % (x1 - x0 + 300)) - 150; P.tree(c, tx, 1290, .4)
        c.restore()
        for k in range(5): wx = x0 + 70 + k * (x1 - x0 - 140) / 4; A.poly([(wx - 10, 930), (wx + 10, 930), (wx + 10, 1220), (wx - 10, 1220)], H_("#d8232f"), smooth=False)
        A.poly([(x0 + 70, 1215), (x1 - 70, 1215), (x1 - 70, 1240), (x0 + 70, 1240)], H_("#d8232f"), smooth=False)
        A.limb([(x0 + 60, 905), (x1 - 60, 905)], 10, H_("#ffd23f"))
        for hx in range(int(x0) + 120, int(x1) - 60, 130): A.limb([(hx, 905), (hx, 960)], 5, H_("#555a66")); A.ell(hx, 975, 16, 20, H_("#ffd23f"))   # hanging straps
        A.shape(lambda q: rrect(q, x1 - 190, 960, x1 - 70, FY - 70, 10), H_("#9fd6ff")); A.limb([(x1 - 130, 960), (x1 - 130, FY - 70)], 8, H_("#555a66"))   # door
        A.shape(lambda q: rrect(q, (x0 + x1) / 2 - 170, 812, (x0 + x1) / 2 + 170, 862, 10), H_("#1d1b33")); text(c, "BUS  22", (x0 + x1) / 2, 852, 40, H_("#ffb43f"))
        for sx in (SEATX, SEATX + 220, SEATX + 440):
            A.shape(lambda q: rrect(q, sx - 100, 1300, sx + 100, FY - 220, 24), H_("#2a6fd6")); A.shape(lambda q: rrect(q, sx - 110, FY - 250, sx + 110, FY - 190, 16), H_("#3a7fe6"))
            A.limb([(sx - 70, FY - 190), (sx - 70, FY - 70)], 14, H_("#555a66")); A.limb([(sx + 70, FY - 190), (sx + 70, FY - 70)], 14, H_("#555a66"))
        A.limb([(x0 + 100, 905), (x0 + 100, FY - 70)], 14, H_("#ffd23f"))
        for wx in (x0 + 160, x1 - 160): A.ell(wx, FY - 10, 80, 80, H_("#1d1b33")); A.ell(wx, FY - 10, 34, 34, H_("#b9c2cb"))
    if vis(GYM):
        room(c, *GYM, "#e8eef5", "#cfd9e4", "#6a6f7a"); ceiling(c, *GYM, "#1c1e2c"); A = Art(c, 8, OLC)
        A.poly([(GYM[0] + 60, 980), (GYM[1] - 60, 980), (GYM[1] - 60, 1090), (GYM[0] + 60, 1090)], H_("#cde7ff"), smooth=False)
        sign(c, (GYM[0] + GYM[1]) / 2 + 60, 1190, "GYM", "#ffd23f", "#1d1b33", 240)
        A.poly([(GYM[0] + 40, FY - 140), (GYM[0] + 190, FY - 140), (GYM[0] + 190, FY - 110), (GYM[0] + 40, FY - 110)], H_("#1d1b33"), smooth=False)
        A.limb([(GYM[0] + 60, FY - 110), (GYM[0] + 60, FY)], 10, H_("#555a66")); A.limb([(GYM[0] + 170, FY - 110), (GYM[0] + 170, FY)], 10, H_("#555a66"))
        A.poly([(MATX - 220, FY + 6), (MATX + 220, FY + 6), (MATX + 250, FY + 56), (MATX - 250, FY + 56)], H_("#35a36a"), smooth=False)
        rx = GYM[1] - 55; A.limb([(rx - 70, 1450), (rx - 70, FY)], 12, H_("#555a66")); A.limb([(rx + 70, 1450), (rx + 70, FY)], 12, H_("#555a66"))
        for yy in (1500, 1660):
            A.limb([(rx - 90, yy + 30), (rx + 90, yy + 30)], 12, H_("#555a66"))
            for dxp in (-45, 45): A.limb([(rx + dxp - 30, yy), (rx + dxp + 30, yy)], 10, H_("#9aa0aa")); A.ell(rx + dxp - 32, yy, 16, 26, H_("#e23b3b")); A.ell(rx + dxp + 32, yy, 16, 26, H_("#e23b3b"))
    if vis(LOO):
        room(c, *LOO, "#e3d4f7", "#cdb8f0", "#e9e4da"); tiles(c, LOO[0], LOO[1], 1000, FY, "#ffffff", .45); ceiling(c, *LOO, "#2a2440"); divider(c, LOO[0], "#e8eef5")
        P.mirror(c, SINK2, 880, 1.1); P.plant(c, 3400, FY, 1.1); roll(c, TOILET2 + 200, 1450)
        A = Art(c, 7, OLC); A.poly([(SINK2 + 140, FY - 600), (SINK2 + 330, FY - 600), (SINK2 + 330, FY - 586), (SINK2 + 140, FY - 586)], H_("#cfe8f7"), smooth=False)   # glass shelf
        A.limb([(SINK2 + 160, FY - 586), (SINK2 + 160, FY - 560)], 6, H_("#9aa0aa")); A.limb([(SINK2 + 310, FY - 586), (SINK2 + 310, FY - 560)], 6, H_("#9aa0aa"))
        toilet(c, TOILET2, FY, .55, 0, tank_w=240, tank_top=900); sink(c, SINK2, FY, .69, 0, t)
    if vis(LIV):
        room(c, *LIV, "#d9a1a1", "#c98a8a", "#8a5a3a"); ceiling(c, *LIV); divider(c, LIV[0], "#cdb8f0"); P.picture(c, 4860, 1050, 1.0)
        window_day(c, 5300, 980, t); P.floor_lamp(c, 4630, FY, 1.4); P.sofa(c, SOFA, FY, 2.0, "#3a6fd6"); rug(c, SOFA, FY + 120, 560, 110)
        divider(c, LIV[1], "#cfeaf5")
        if 45.9 < t < 46.85:
            for i in range(4): germ(c, LIV[1] - 70, 1230 + i * 80, .4 * cl((t - 45.9 - i * .08) / .2), t, GCOL[i], "evil", 100 + i)     # germs on the door frame
def outside_(c, x0, x1):
    c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#dff1fb"))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#bdb7ab")); c.rectangle(x0, FY - 20, x1 - x0, 1000); c.fill()

# ======================================================== Jake
JE = JA + DX
JX = [(0, JA), (4.55, JA), (5.6, -760), (10.4, -760), (12.6, 620), (15.6, 620), (17.4, COUNTER - 157), (18.5, COUNTER - 157), (19.0, SEATX), (19.75, SEATX),
      (20.1, MATX - 90), (20.9, MATX - 90), (22.25, TOILET2), (27.85, TOILET2), (28.4, SINK2 - 150), (31.3, SINK2 - 150), (32.85, SOFA - 120), (46.0, SOFA - 120),
      (47.55, JE), (END, JE)]
def jx(t): return lin_(JX, t)
def jv(t): return (jx(t + .03) - jx(t - .03)) / .06
LIE = 41                                                      # half the phone's thickness when lying flat
STOP_K = (17.45, 18.5, COUNTER, FY - 320 - LIE)
STOP_B = (19.05, 19.75, SEATX + 220, FY - 250 - LIE)
STOP_G = (20.1, 20.9, MATX - 136, FY + 6 - LIE)
STOPS = (STOP_K, STOP_B, STOP_G)
def sitting(t):
    if 19.05 <= t < 19.75: return FY - 70
    if 22.3 <= t < 27.85: return FY - 20
    if 32.9 <= t < 45.95: return FY - 70
    return None

# ======================================================== camera
CAMK = [  # t, x, y, z
    (0, 560, 1213, 1.55), (0.5, 560, 1200, 1.85), (2.6, 560, 1200, 1.95), (3.2, 470, 1260, 1.2), (4.6, 470, 1260, 1.2), (5.1, -560, 1260, 1.25), (6.45, -580, 1270, 1.28),
    (6.85, -1810, 1420, 1.5), (7.7, -1810, 1420, 1.5), (8.4, -1400, 1330, 1.33), (10.3, -1400, 1330, 1.36), (10.9, -700, 1270, 1.15), (11.4, -150, 1260, 1.15),
    (11.9, 330, 1260, 1.15), (13.6, 330, 1260, 1.15), (14.1, 680, 1290, 1.85), (15.3, 680, 1290, 1.9), (16.0, 900, 1260, 1.2),
    (17.4, 1600, 1330, 1.3), (18.5, 1660, 1330, 1.3), (19.05, 2350, 1360, 1.15), (19.75, 2350, 1360, 1.15), (20.1, 2950, 1380, 1.3), (20.9, 2950, 1380, 1.3),
    (22.3, 3780, 1230, 1.2), (23.0, 3780, 1230, 1.2), (23.6, 3840, 1370, 2.3), (24.3, 3840, 1370, 2.3), (24.9, 3780, 1150, 1.2), (27.6, 3780, 1160, 1.3),
    (28.4, 4200, 1280, 1.3), (29.5, 4240, 1290, 1.35), (30.0, 4300, 1300, 1.6), (30.9, 4300, 1300, 1.6), (31.4, 4200, 1260, 1.3),
    (32.9, 5040, 1250, 1.22), (36.6, 5040, 1250, 1.3), (37.2, 5060, 1320, 2.3), (38.6, 5060, 1320, 2.3), (39.1, 5100, 1400, 1.7), (40.2, 5100, 1400, 1.7),
    (40.8, 5120, 1260, 1.15), (43.6, 5120, 1260, 1.28), (44.2, 5130, 1420, 1.6), (45.2, 5130, 1420, 1.6), (45.8, 5060, 1260, 1.25),
    (47.6, JE + 60, 1213, 1.4), (END - .35, JE + 60, 1213, 1.55), (END, JE + 60, 1213, 1.55)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 3 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(1.0, z), 0)
CAM = Cam()

# ======================================================== people
def walker(c, kind, st, x, fy, sc, lt, exp, v, pose=None, seed=0, **kw):
    if abs(v) > 60:
        body = {"kid": "kid", "mom": "woman", "man": "man"}[kind]; mode = "run" if abs(v) > 900 else "walk"
        per, spd = SD.gait(body, st, mode); se = {"smug": "happy", "angry": "idle"}.get(exp, exp)
        c.save(); c.translate(x, fy); c.scale(sc, sc); c.translate(-x, -fy)
        if v < 0: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
        SD.draw(c, body, dict(st, c_ear=True), x, abs(x) / spd + seed, mode, se, fy); c.restore(); return False
    A_(c, kind, st, x, fy, sc, lt, exp, pose or P0, seed, **kw); return True
def ndirt(t):
    if t < 14.0: return 6 if 4.6 < t else 9
    if t < 15.0: return 6 + int(4 * cl((t - 14.0) / .7))
    if t < 17.4: return 10
    if t < 22: return 8 + sum(1 for a, *_ in STOPS if t > a + .55)
    if t < T_WIPE: return 9
    if t < 46.8: return 0
    return min(9, int(4 * cl((t - 46.8) / .4)) + max(0, int((t - 47.6) * 2.2)))
def zz(c, x, y, t):
    c.select_font_face("Poppins", 0, 1)
    for i in range(2):
        u = (t * .6 + i * .5) % 1; c.set_font_size(26 + 14 * u); c.set_source_rgba(1, 1, 1, 1 - u); c.move_to(x + 20 * u + i * 6, y - 60 * u); c.show_text("z")
def people(c, t, v):
    fy = FY + 20
    # ---- lab
    if v.x < 200:
        wav = 4.6 < t < 5.6; sw1 = 5.65 < t < 6.5; sh = T_TEN2 + .2 < t < 11.4
        mp = dict(L=(10 + 5 * math.sin(t * 9), 40, True), R=(20, 10, False)) if sw1 else (dict(L=(70 + 20 * math.sin(t * 10), 120, False), R=(20, 10, False)) if wav else (dict(L=(40, 100, False), R=(40, 100, False)) if sh else P0))
        def draw_man(): A_(c, "man", SCI1, -400, fy + 30, 1.0, t, "happy" if wav else ("unsure" if sw1 else ("shocked" if sh else "idle")), mp, 3)
        if not (4.75 < t < 5.6): draw_man()
        else: G["man_after"] = draw_man
        if sw1: G["swab"] = hand("man", SCI1, dict(L=(q6(10 + 5 * math.sin(t * 9), 1), 40, True), R=(20, 10, False)), fy + 30, 1.0, -400)["L"]
        sw2 = 6.4 < t < 7.6; pt = 8.0 < t < T_TEN2 + .1; ws = T_TEN2 + .1 < t < 11.4
        wp = dict(L=(q6(-10 + 6 * math.sin(t * 9), 1), 20, True), R=(20, 10, False)) if sw2 else (dict(L=(20, 10, False), R=(70, 60, False)) if pt else (CHEER if ws else P0))
        A_(c, "mom", SCI2, WOMX, fy, .98, t, "unsure" if sw2 else ("shocked" if ws else ("happy" if pt else "idle")), wp, 4, jump=90 if T_TEN2 + .1 < t < T_TEN2 + .6 else 0)
        if sw2:
            h = hand("mom", SCI2, wp, fy, .98, WOMX)["L"]; tx, ty = LABTOILET + 90 + 40 * math.sin(t * 9), FY - 285
            A = Art(c, 5, OLC); A.limb([h, (tx, ty)], 10, (1, 1, 1)); A.ell(tx, ty, 17, 24, (1, 1, 1))
        kd = (t - 7.7) / .3; grow = cl((t - 7.9) / 1.9)
        petri(c, DISH_T, 1400, 1.0, 1, t, kd, "TOILET"); petri(c, DISH_P, 1400, 1.0, 2 + int(14 * grow), t, kd, "PHONE", int(12 * cl((t - 9.0) / .9)))
        if T_TEN2 + .2 < t < 10.45:
            k = cl((t - T_TEN2 - .25) / .25); tag(c, "10x MORE", DISH_P, 1205, 66, k, "#ffffff", "#c0392b")
            if k > .5: A = Art(c, 6, OLC); A.poly([(DISH_P - 26, 1250), (DISH_P + 26, 1250), (DISH_P, 1290)], H_("#c0392b"), smooth=False)
    # ---- bathroom: the cleaner scrubs the toilet
    if 11.85 < t < 16.2 and -300 < v.x < 1500:
        CK = [(11.85, -260), (12.4, TOILET1 - 215), (16.2, TOILET1 - 215)]; cx_ = lin_(CK, t); cv = (lin_(CK, t + .03) - cx_) / .03 if t < 12.4 else 0
        sc_ = SCRUB(q6(t, 15)); still_c = walker(c, "mom", CLEANER, cx_, fy - 50, .92, t, "happy", cv, sc_, 6)
    if 12.4 < t < 16.2 and -300 < v.x < 1500:
        h = hand("mom", CLEANER, sc_, fy - 50, .92, TOILET1 - 215)["R"]; A = Art(c, 6, OLC)
        A.shape(lambda q: rrect(q, h[0] - 38, h[1] - 24, h[0] + 42, h[1] + 24, 10), H_("#ffd23f")); A.shape(lambda q: rrect(q, h[0] - 38, h[1] + 8, h[0] + 42, h[1] + 24, 6), H_("#35a36a"))
        bubbles_at(c, h[0] + 30, h[1], t, 5, 40); sparkles(c, TOILET1 + 40, FY - 380, t, 6, 180, 1.0, 3)
    # ---- the living-room scientist ("scientists think...")
    if T_SCI2 - .3 < t < 43.9:
        SK = [(T_SCI2 - .3, 5700), (T_SCI2 + .4, 5410), (43.4, 5410), (43.9, 5750)]; sx = lin_(SK, t); sv = (lin_(SK, t + .03) - sx) / .03
        walker(c, "man", SCI1, sx, fy - 30, .95, t, "happy", sv if abs(sv) > 60 else 0, dict(L=(20, 10, False), R=(40, 100, False)), 3)
    # ---- surface germs waiting for the phone
    for a, b, sx, sy in STOPS:
        if v.x < 1000 or v.x > 3300: break
        gy = sy + LIE - 20
        if t < a + .3:
            for i in range(2): germ(c, sx - 70 + i * 140, gy, .3, t, GCOL[i + 2], "evil", 50 + i)
        else:
            for i in range(2):
                u = ease(cl((t - a - .3) / .35))
                if u < 1: germ(c, sx - 70 + i * 140 + (70 - i * 140) * u, gy - 130 * math.sin(math.pi * u), .3, t, GCOL[i + 2], "evil", 50 + i)
        if t > b - .05: splat(c, sx, sy + LIE + 2, 1.0)
    # ---- Jake
    x = jx(t); vel = jv(t); sfy = sitting(t)
    pose, exp, held = HOLD, "idle", True
    call = t < 2.75 or t >= 47.45
    if t < 2.75: exp = "shocked"
    elif t < 4.55: exp, pose = "scared", AWAY
    elif t < 10.4: exp, pose = ("unsure", REACH) if 5.6 < t < 6.6 else ("shocked" if t > T_TEN2 else "unsure", HOLD)
    elif t < 13.95: exp = "happy"
    elif t < 15.6: exp, pose = ("unsure", HOLD) if t < 14.55 else ("scared", AWAY)
    elif t < 22.3: exp = "happy"
    elif t < 27.85: exp = "unsure" if t < T_EIGHT else ("happy" if (t * 1.2) % 2 < 1.3 else "smug")
    elif t < 31.3:
        if T_WASH - .3 < t < T_PICK + .1: exp, pose, held = "happy", dict(L=(20, 10, False), R=(q6(10 + 6 * math.sin(t * 16), 1), 150, False)), False
        elif t > WT("straight") - .05: exp = "scared"
        else: exp = "happy"
    elif t < T_EVERY: exp = "unsure" if t < 34.5 else "shocked"
    elif t < 40.4: exp = "scared"
    elif t < 45.95: exp = "happy"
    else: exp = "unsure" if t < T_FACE else "shocked"
    if 47.45 <= t: exp = "shocked"
    stop = [s_ for s_ in STOPS if s_[0] - .05 < t < s_[1] + .05]
    if stop:
        s0 = stop[0]; pose = COUNTERP if s0 is STOP_K else (REACH if s0 is STOP_B else dict(REACH, legs="crouch"))
    putdown = 38.85 < t < 40.35; wiping = T_WIPE - .1 < t < T_WIPE + 1.0
    if sfy is not None and (putdown or wiping): pose = dict(L=(20, 10, False), R=(q6(-20 + (8 * math.sin(t * 14) if wiping else 0), 1), 40, True))
    shk = 2.6 if (t < 2.75 or t > 47.5) else (2.0 if (2.8 < t < 3.6 or 14.55 < t < 15.2 or 30.6 < t < 31.2) else 0)
    if sfy is not None:
        fyj = sfy; hop = 45 if T_GOOD - .1 < t < T_GOOD + .5 else (25 if 26.0 < t < 26.4 else int(7 * abs(math.sin(t * 2.6))))
        A_(c, "kid", ME, x, fyj, 1.0, t, exp, dict(pose, legs="sit"), 1, hop=hop)
        hp = hand("kid", ME, dict(pose, legs="sit"), fyj, 1.0, x)["R"]
        if hop: hp = (hp[0], hp[1])
    else:
        fyw = fy + 55 * cl((abs(vel) - 60) / 300)
        fyj = fy; still = walker(c, "kid", ME, x, fyw, 1.0, t, exp, vel, pose, 1, jump=110 if 2.85 < t < 3.4 else 0, shake=shk)
        if not still: held = "walk"; fyj = fyw
        hp = hand("kid", ME, pose, fy, 1.0, x)["R"]
        if 2.85 < t < 3.4: hp = (hp[0], hp[1] - 110 * math.sin(math.pi * (t - 2.85) / .55))
    if G.get("man_after"): G.pop("man_after")()
    # where the phone is
    if held == "walk": d_ = 1 if vel > 0 else -1; px, py, rot = x + 88 * d_, fyj - 330, .1 * d_
    else: px, py, rot = hp[0] - 4, hp[1] - 62, 0.0
    if stop:
        a, b, sx, sy = stop[0]; k = min(cl((t - a) / .18), cl((b - t) / .18)); px, py = px + (sx - px) * ease(k), py + (sy - py) * ease(k); rot = 1.57 * ease(k)
    if 27.95 < t < T_PICK + .5:                                                             # on the glass shelf while he washes, then grabbed
        k = min(cl((t - 27.95) / .3), cl((T_PICK + .5 - t) / .4)); px, py = px + (SINK2 + 235 - px) * ease(k), py + (FY - 600 - LIE - py) * ease(k); rot = 1.57 * ease(k)
    if putdown:
        k = min(cl((t - 38.85) / .2), cl((40.35 - t) / .2)); px, py = px + (x + 170 - px) * ease(k), py + (FY - 220 - LIE - py) * ease(k); rot = 1.57 * ease(k)
    if wiping:
        k = min(cl((t - T_WIPE + .1) / .15), cl((T_WIPE + 1.0 - t) / .15)); px, py = px + (x + 170 - px) * ease(k), py + (FY - 220 - LIE - py) * ease(k); rot = 1.57 * ease(k)
    if call:                                                                                # at his ear, bottom in his hand, clear of his eyes
        hh = hand("kid", ME, HOLD, fyj, 1.0, x)["R"]; k = 1.0 if t < 2.75 else ease(cl((t - 47.45) / .35))
        if 2.55 < t < 2.75: k = 1 - ease(cl((t - 2.55) / .2))
        cx_, cy_, cr_ = hh[0] - 22, hh[1] - 80, -.26
        px, py, rot = px + (cx_ - px) * k, py + (cy_ - py) * k, rot + (cr_ - rot) * k
    if shk and held is True and not stop: px += 3 * math.sin(t * 60)
    phone(c, px, py, PS, rot, t)
    n = ndirt(t); sleepy = 0
    if T_SCI2 - .1 < t < T_WIPE: sleepy = int(9 * cl((t - T_SCI2 + .1) / 1.2))
    pop = None
    if 46.8 < t < 47.4: pop = (t - 46.8) * 3
    if wiping:
        k = cl((t - T_WIPE) / .8); n = int(9 * (1 - k))
        for i in range(6):
            u = cl((t - T_WIPE - i * .1) / .5)
            if 0 < u < 1: germ(c, px + (i - 2.5) * 70 * u, py - 160 * math.sin(math.pi * u * .8) - 40 * u, .32 * (1 - .5 * u), t, GCOL[i % 5], "evil", 60 + i)
    germs_on(c, px, py, PS, rot, n, t, "evil", pop, sleepy, right_only=call, gs=.74 if call else .62)
    if sleepy: zz(c, px + 40, py - 90, t)
    if n >= 6 and held is True and not call and not stop: stink(c, px + 30, py - 110, t, 1.0)
    if t < 2.75 or t > 47.5:                                                                # germs dripping off the phone
        for i in range(3):
            u = (t * .9 + i / 3) % 1; germ(c, px + 40 + i * 16, py + 60 + 260 * u * u, .24 * (1 - .4 * u), t, GCOL[i + 1], "evil", 110 + i)
    if G.get("swab") is not None and 5.65 < t < 6.5:
        tx, ty = px - 10 + 25 * math.sin(t * 10), py + 30 * math.cos(t * 7); A = Art(c, 5, OLC); A.limb([G["swab"], (tx, ty)], 10, (1, 1, 1)); A.ell(tx, ty, 17, 24, (1, 1, 1))
    G["swab"] = None
    A = Art(c, 6, OLC); sk = ME["skin"]
    if call:
        hh = hand("kid", ME, HOLD, fyj, 1.0, x)["R"] if not (2.55 < t < 2.75) else hp
        A.ell(hh[0] - 6, hh[1] - 14, 30, 34, sk); c.set_source_rgb(*OLC); c.set_line_width(4)
        for i in range(3): c.move_to(hh[0] - 30, hh[1] - 34 + i * 14); c.line_to(hh[0] - 10, hh[1] - 34 + i * 14); c.stroke()
        for i in range(3 if t < 2.75 else min(3, int((t - 47.6) * 2.5))):                  # germs creeping onto his cheek (below the eye)
            germ(c, x + 56 + i * 4, fyj - 520 + i * 26, .26, t, GCOL[i], "evil", 70 + i)
    elif held is True and not stop and not putdown and not wiping:
        if sfy is not None and (22.6 < t < 27.8 or 33.1 < t < 38.8):                        # thumb swiping the feed
            fast = 33.1 < t < 37.0; sw = 26 * math.sin(t * (16 if fast else 7))
            A.ell(hp[0] + 4, hp[1] - 4, 28, 30, sk); A.limb([(hp[0] + 22, hp[1] - 18), (px + 2 + sw, py + 30)], 20, sk)
            c.set_source_rgba(.55, .85, 1, .18); c.arc(x, fyj + 125 - 560, 95, 0, 6.3); c.fill()
            if fast:
                for j in range(3):
                    u = (t * 2.2 + j / 3) % 1; c.select_font_face("Poppins", 0, 1); c.set_font_size(40); c.set_source_rgba(1, .85, .2, 1 - u); c.move_to(px + 70, py - 60 - 120 * u); c.show_text("+1")
                c.set_source_rgba(1, 1, 1, .9); c.set_line_width(5)
                for j in range(3): c.move_to(px + 60, py - 30 + j * 30); c.line_to(px + 90, py - 40 + j * 30); c.stroke()
        else:
            A.ell(hp[0] + 2, hp[1] - 8, 26, 30, sk); c.set_source_rgb(*OLC); c.set_line_width(4)
            for i in range(3): c.move_to(hp[0] - 22, hp[1] - 24 + i * 13); c.line_to(hp[0] - 4, hp[1] - 24 + i * 13); c.stroke()
    elif held == "walk": A.ell(px - 8 * d_, py + 34, 24, 26, sk)
    if 2.75 < t < 4.55:                                                                     # x1 on the toilet vs x10 on the phone
        k = cl((t - 2.8) / .25); germ(c, TOILET1, FY - 372, .34 * k, t, GCOL[0], "evil", 5)
        tag(c, "x1", TOILET1, FY - 470, 60, cl((t - 2.85) / .25), "#ffffff", "#2a6fd6"); tag(c, "x10", px + 100, py - 110, 60, cl((t - 3.05) / .25), "#ffffff", "#c0392b")
    if 37.1 < t < 38.8:                                                                     # every touch picks something up: germs leap onto his thumb
        for i in range(5):
            u = ease(cl((t - 37.25 - i * .25) / .4)); gx = px - 30 + i * 15; gy = py - 40 + i * 12
            germ(c, gx + (hp[0] - 4 + (i % 3) * 16 - gx) * u, gy + (hp[1] - 52 + (i // 3) * 26 - gy) * u - 80 * math.sin(math.pi * u), .42, t, GCOL[i % 5], "evil", 80 + i)
    if putdown:
        for i in range(4):
            u = ease(cl((t - 39.2 - i * .2) / .4)); gx0, gy0 = x + 170, FY - 236; tx = x + 240 + i * 55; ty = FY - 238
            if u > 0: germ(c, gx0 + (tx - gx0) * u, gy0 + (ty - gy0) * u - 70 * math.sin(math.pi * u), .28, t, GCOL[i], "evil", 90 + i)
    if 39.4 < t < 45.95:
        for i in range(4): splat(c, x + 240 + i * 55, FY - 230, .65)
    if wiping:
        A.shape(lambda q: rrect(q, hp[0] - 58, hp[1] - 34, hp[0] + 58, hp[1] + 30, 14), H_("#7fd0ff")); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(5)
        for j in range(3): c.move_to(hp[0] - 46, hp[1] - 18 + j * 16); c.line_to(hp[0] + 46, hp[1] - 18 + j * 16); c.stroke()
        A.ell(hp[0], hp[1] - 38, 24, 22, sk); sparkles(c, px, py, t, 7, 130, .9, 8)
        for j in range(4): u = (t * 2 + j * .25) % 1; c.set_source_rgba(.4, .75, 1, 1 - u); c.arc(px - 60 + j * 40, py - 30 - 60 * u, 7, 0, 6.3); c.fill()
    if T_WIPE + 1.0 < t < 46.6: sparkles(c, px, py, t, 4, 90, .7, 11)
    if 28.45 < t < 29.25:                                                                   # water + soap
        c.set_source_rgba(.45, .75, 1, .9); c.set_line_width(14); c.move_to(SINK2 - 48, FY - 480); c.line_to(hp[0] + 6 * math.sin(t * 30), hp[1] - 10); c.stroke()
        bubbles_at(c, hp[0] + 10, hp[1] + 10, t, 10, 55)
    if 29.25 < t < 29.8 and t > 28.45: sparkles(c, hp[0], hp[1], t, 6, 70, .8, 13)                        # sparkling clean hands...
    if WT("straight") - .05 < t < 31.4 and held is True:                                    # ...and germs jump straight back on
        for i in range(3):
            u = ease(cl((t - WT("straight") - i * .15) / .35)); gx, gy = px, py
            germ(c, gx + (hp[0] - 24 + i * 24 - gx) * u, gy + (hp[1] + 4 - gy) * u - 60 * math.sin(math.pi * u), .4, t, GCOL[i + 1], "evil", 120 + i)
G = {}

def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt):
    if 24.55 < lt < 27.6: icons_ui(c, lt - 24.55, 8 if lt > 25.4 else int(cl((lt - 24.65) / .75) * 8), lt)
    if T_TWO - .4 < lt < 36.9: counter_ui(c, 2600 * ease(cl((lt - T_TWO + .4) / 2.0)), 540, 690, lt - T_TWO + .4)
def title(c):
    rrect(c, 30, 480, 1050, 790, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "YOUR PHONE IS DIRTIER", 540, 600, 70, "#ffffff", 14); outline_text(c, "THAN A TOILET SEAT", 540, 730, 84, "#ffd23f", 16)
PHRASES = ["Your phone is dirtier", "than a toilet seat.", "About ten times dirtier.", "Scientists swabbed", "phones", "and toilet seats...", "and the phones",
           "came back with", "roughly ten times", "more bacteria.", "Here's why.", "Someone cleans", "the toilet.", "Nobody cleans", "your phone.", "And it goes",
           "everywhere you go.", "The kitchen counter.", "The bus seat.", "The gym floor.", "And yes...", "the bathroom.", "In one survey,", "eight out of ten",
           "young people", "admitted they scroll", "on the toilet.", "Then you wash", "your hands...", "and pick the phone", "straight back up.", "One study found",
           "people touch", "their phones", "about two thousand six hundred", "times a day.", "Every touch", "picks something up...", "and puts", "something back down.",
           "The good news?", "Scientists think", "most of those germs", "are harmless,", "and a quick wipe", "now and then", "makes a big difference.", "But next time",
           "you press it", "against your face", "to call someone...", "just remember..."]
DISP = {}
def build_caps():
    out, i = [], 0
    for ph in PHRASES:
        n = len(ph.split()); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
WD = [list(w) for w in WORDS]
for i, w in enumerate(WD):
    if w[0] == "two" and WD[i + 1][0] == "thousand": WD[i][0] = "2,600"; WD[i + 1][0] = WD[i + 2][0] = WD[i + 3][0] = ""
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t0 = WD[a][1] - .04; t1 = WD[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        s_ = " ".join(w[0] for w in WD[a:b + 1] if w[0]); s_ = s_.rstrip(".,")
        c.select_font_face("Poppins", 0, 1); c.set_font_size(76); size = min(76, 76 * 820 / c.text_extents(s_)[2]); c.set_font_size(size); e = c.text_extents(s_); q = .9 + .1 * ease(cl((t - t0) / .1))
        c.save(); c.translate(540, 440); c.scale(q, q); rrect(c, -e[2] / 2 - 36, -66, e[2] / 2 + 36, 66, 32); c.set_source_rgba(.03, .03, .10, .93); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s_); c.restore(); return
CAP = build_caps()
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
frame = CC.make_frame(SH, CAM, END, caption, title, "world", 2.4, no_whip=("world",))

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": CC.stills(frame, a[2:], "/tmp/ph.png")
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "phone4", "/home/claude/phone4_v.mp4", only)
