"""Your phone is dirtier than a toilet seat. SLOW version (owner: slower + longer, easier to follow).
Came True look, ONE continuous world: lab < bathroom > kitchen > bus > gym > gym loo > living room.
Camera glides (slow eased keyframes, no whips), one beat at a time. Only cut = loop back to frame 1.
python3 phone.py still t.. | match | render [ONLY=a,b]"""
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

T_SCI, T_TEN2, T_BACT, T_WHY, T_CLEANS, T_NOBODY = WT("scientists"), WT("ten", 1), WT("bacteria"), WT("here's"), WT("cleans"), WT("nobody")
T_EVERYW, T_KITCH, T_BUS, T_GYM, T_YES, T_BATH, T_SURVEY, T_EIGHT, T_SCROLL = WT("everywhere"), WT("kitchen"), WT("bus"), WT("gym"), WT("yes"), WT("bathroom"), WT("survey"), WT("eight"), WT("scroll")
T_WASH, T_PICK, T_STUDY, T_TWO, T_EVERY, T_PUTS, T_GOOD, T_HARM, T_WIPE, T_NEXT, T_PRESS, T_FACE, T_REM = (WT("wash"), WT("pick"), WT("study"), WT("two"),
    WT("every"), WT("puts"), WT("good"), WT("harmless"), WT("wipe"), WT("next"), WT("press"), WT("face"), WT("remember"))

B1, B2, B3 = guy(3), random_casual("mom", 8, MUM), random_casual("mom", 21, MUM)
SCI1 = dress_as(B1, "scientist", "man"); SCI2 = dress_as(B2, "scientist", "mom")
CLEANER = dress_as(B3, "cleaner", "mom")
BASE = {}
HOLD = dict(L=(20, 10, False), R=(40, 175, True))          # phone held up in front (hand ~ x+159, fy-460)
REACH = dict(L=(20, 10, False), R=(-20, 40, True))
OFFERP = dict(L=(20, 10, False), R=(80, 60, False))
SCRUB = lambda t: dict(L=(20, 10, False), R=(-25 + 12 * math.sin(t * 14), 20 + 15 * math.sin(t * 14), True))
SWAB = lambda t: dict(L=(20, 10, False), R=(10 + 6 * math.sin(t * 9), 40, True))
WASHP = dict(L=(-20, -40, True), R=(-20, -40, True))
def hand(kind, st, pose, fy=1800, sc=1.0, x=540):
    st = {id(SCI1): B1, id(SCI2): B2, id(CLEANER): B3}.get(id(st), st)
    mul = 1.0
    if kind == "man": kind, st, mul = "mom", B2, 1.1
    h = handpos.hands(kind, st, 540, 1800, 1.0, pose)
    sc = sc * mul
    return {k: (x + (v[0] - 540) * sc, fy + (v[1] - 1800) * sc) if v is not None else None for k, v in h.items()}

# ======================================================== props
def phone(c, x, y, s=1.0, rot=0.0, glow=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rrect(q, -55, -100, 55, 100, 18), H_("#2a2d3a"))
    A.shape(lambda q: rrect(q, -44, -84, 44, 84, 10), H_("#6fd3ff"), ol=False)
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(10); c.move_to(-30, -60); c.line_to(10, -80); c.stroke(); c.restore()
GCOL = ("#5fd35f", "#a46bff", "#7fe0c7", "#c5e34a", "#ff7ab8")
def germ(c, x, y, s, t, col, mood="happy", seed=0):
    """a little cartoon germ: wobbly blob, spikes, two eyes, grin"""
    c.save(); c.translate(x, y + 4 * math.sin(t * 7 + seed) * s); c.scale(s, s); A = Art(c, 5, OLC)
    w = 1 + .08 * math.sin(t * 9 + seed)
    for k in range(7):
        a = k / 7 * 6.283 + seed; A.limb([(math.cos(a) * 30, math.sin(a) * 30), (math.cos(a) * 46, math.sin(a) * 46)], 7, H_(col))
    A.ell(0, 0, 36 * w, 34 / w, H_(col))
    for dx in (-12, 12): A.ell(dx, -6, 9, 11, (1, 1, 1)); A.ell(dx + 2, -5, 4.5, 5.5, OLC, ol=False)
    c.set_source_rgb(*OLC); c.set_line_width(4)
    if mood == "happy": c.arc(0, 8, 12, .3, 2.84); c.stroke()
    elif mood == "evil": c.move_to(-14, 8); c.curve_to(-6, 18, 6, 18, 14, 8); c.stroke(); c.move_to(-20, -20); c.line_to(-6, -14); c.move_to(20, -20); c.line_to(6, -14); c.stroke()
    else: c.arc(0, 14, 6, 0, 6.3); c.stroke()
    c.restore()
OFFS = [(random.Random(i).uniform(-75, 75), random.Random(i * 7 + 3).uniform(-115, 115)) for i in range(40)]
def germs_on(c, x, y, s, n, t, mood="happy", spread=1.0, pop=None):
    for i in range(int(n)):
        ox, oy = OFFS[i]; q = 1.0
        if pop is not None: q = back(cl((pop - i * .07) / .25), 1.8) if pop - i * .07 < .25 else 1.0
        if q <= 0: continue
        germ(c, x + ox * s * spread, y + oy * s * spread, .42 * s * q, t, GCOL[i % 5], mood, i)
def toilet(c, x, fy, s=1.0, shine=0.0, lid_up=False):
    A = Art(c, 8, OLC)
    A.shape(lambda q: rrect(q, x - 120 * s, fy - 560 * s, x + 120 * s, fy - 330 * s, 22 * s), (1, 1, 1))                   # tank
    A.shape(lambda q: rrect(q, x - 40 * s, fy - 590 * s, x + 40 * s, fy - 560 * s, 8 * s), H_("#dfe6ef"))                # button
    A.poly([(x - 70 * s, fy - 220 * s), (x + 70 * s, fy - 220 * s), (x + 55 * s, fy), (x - 55 * s, fy)], (1, 1, 1))        # pedestal
    A.shape(lambda q: (q.move_to(x - 190 * s, fy - 330 * s), q.curve_to(x - 190 * s, fy - 150 * s, x + 190 * s, fy - 150 * s, x + 190 * s, fy - 330 * s), q.close_path()), (1, 1, 1))  # bowl
    A.shape(lambda q: rrect(q, x - 205 * s, fy - 352 * s, x + 205 * s, fy - 312 * s, 18 * s), H_("#e9eef5"))             # seat
    if shine > 0:
        c.set_source_rgba(1, 1, 1, .9 * shine); c.set_line_width(10 * s); c.move_to(x - 80 * s, fy - 300 * s); c.line_to(x - 30 * s, fy - 230 * s); c.stroke()
def sink(c, x, fy, s=1.0, water=0.0, t=0):
    A = Art(c, 8, OLC)
    A.poly([(x - 50 * s, fy - 520 * s), (x + 50 * s, fy - 520 * s), (x + 40 * s, fy), (x - 40 * s, fy)], (1, 1, 1))
    A.shape(lambda q: (q.move_to(x - 200 * s, fy - 640 * s), q.line_to(x + 200 * s, fy - 640 * s), q.curve_to(x + 200 * s, fy - 500 * s, x - 200 * s, fy - 500 * s, x - 200 * s, fy - 640 * s), q.close_path()), (1, 1, 1))
    A.limb([(x, fy - 640 * s), (x, fy - 720 * s), (x + 70 * s, fy - 720 * s), (x + 70 * s, fy - 690 * s)], 18 * s, H_("#b9c2cb"))
    if water > 0:
        c.set_source_rgba(.5, .8, 1, .85); c.set_line_width(14 * s); c.move_to(x + 70 * s, fy - 680 * s); c.line_to(x + 70 * s + 3 * math.sin(t * 30), fy - 590 * s); c.stroke()
def bubbles_at(c, x, y, t, n=8):
    for i in range(n):
        r = random.Random(i); a = t * 2 + i; yy = y - ((t * 120 + i * 40) % 220); xx = x + r.uniform(-120, 120) + 10 * math.sin(a)
        c.arc(xx, yy, r.uniform(10, 24), 0, 6.3); c.set_source_rgba(1, 1, 1, .7); c.fill_preserve(); c.set_source_rgba(.4, .6, .9, .8); c.set_line_width(3); c.stroke()
def bench(c, x, y, w, col="#e9eef5"):
    A = Art(c, 8, OLC); A.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 40), (x - w / 2, y + 40)], H_(col), smooth=False)
    A.poly([(x - w / 2 + 20, y + 40), (x + w / 2 - 20, y + 40), (x + w / 2 - 20, FY), (x - w / 2 + 20, FY)], H_("#9fb3c8"), smooth=False)
    for k in range(3): A.poly([(x - w / 2 + 40 + k * (w - 80) / 3, y + 70), (x - w / 2 + 30 + (k + 1) * (w - 80) / 3, y + 70), (x - w / 2 + 30 + (k + 1) * (w - 80) / 3, FY - 30), (x - w / 2 + 40 + k * (w - 80) / 3, FY - 30)], H_("#b7c7d8"), smooth=False)
def flask(c, x, y, s, col):
    A = Art(c, 6, OLC); A.shape(lambda q: (q.move_to(x - 18 * s, y - 120 * s), q.line_to(x + 18 * s, y - 120 * s), q.line_to(x + 18 * s, y - 70 * s), q.line_to(x + 60 * s, y), q.line_to(x - 60 * s, y), q.line_to(x - 18 * s, y - 70 * s), q.close_path()), (.92, .97, 1))
    A.shape(lambda q: (q.move_to(x - 40 * s, y - 30 * s), q.line_to(x + 40 * s, y - 30 * s), q.line_to(x + 60 * s, y), q.line_to(x - 60 * s, y), q.close_path()), H_(col))
def petri(c, x, y, s, n, t, k=1.0):
    if k <= 0: return
    q = back(min(1, k), 1.8) * s; c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 7, OLC)
    A.ell(0, 0, 130, 46, (.92, .97, 1)); A.ell(0, -4, 112, 36, H_("#f6e7a8"), ol=False)
    r = random.Random(4)
    for i in range(n): germ(c, r.uniform(-85, 85), r.uniform(-22, 18), .3, t, GCOL[i % 5], "happy", i)
    c.restore()
def counter_ui(c, v, x, y, k):
    if k <= 0: return
    q = back(min(1, k / .25), 1.6); c.save(); c.translate(x, y); c.scale(q, q)
    rrect(c, -300, -95, 300, 95, 34); c.set_source_rgb(*H_("#10142e")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(9); c.stroke()
    text(c, f"{int(v):,}", 0, 18, 120, H_("#ffd23f")); text(c, "TOUCHES A DAY", 0, 140, 46, (1, 1, 1)) if False else None; c.restore()
def icons_ui(c, k, lit, t):
    """8 out of 10: ten little heads, eight light up with a phone"""
    if k <= 0: return
    q = back(min(1, k / .25), 1.6); c.save(); c.translate(540, 690); c.scale(q, q)
    rrect(c, -470, -170, 470, 170, 40); c.set_source_rgba(*H_("#10142e"), .92); c.fill()
    for i in range(10):
        r_, col = divmod(i, 5); x = -360 + col * 180; y = -70 + r_ * 150; on = i < lit; A = Art(c, 6, OLC)
        A.ell(x, y + 40, 46, 30, H_("#ff7a1a") if on else H_("#555a66")); A.ell(x, y - 10, 36, 36, H_("#f6c9a0") if on else H_("#8a8f99"))
        if on: phone(c, x + 34, y + 20, .3, -.2)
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
def shelf(c, x, y, w=320, seed=1):
    A = Art(c, 7, OLC); A.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 22), (x - w / 2, y + 22)], H_("#b07a45"), smooth=False); r = random.Random(seed); xx = x - w / 2 + 20
    while xx < x + w / 2 - 40:
        bw = r.uniform(24, 40); bh = r.uniform(70, 120); A.poly([(xx, y - bh), (xx + bw, y - bh), (xx + bw, y), (xx, y)], H_(r.choice(("#e23b3b", "#3fa7ff", "#ffd23f", "#35a36a", "#7b5cff"))), smooth=False); xx += bw + 4
# x-ranges
LAB = (-1900, -200); BATH = (-200, 1250); KIT = (1250, 1950); BUS = (1950, 2500); GYM = (2500, 3050); LOO = (3050, 4150); LIV = (4150, 5600)
TOILET1, SINK1, COUNTER, SEAT, MAT, TOILET2, SINK2, SOFA = 260, 980, 1700, 2300, 2810, 3420, 3900, 4800
def world(c, t, v):
    lo, hi = v.x - W / v.z - 100, v.x + W / v.z + 100
    def vis(r): return r[1] > lo and r[0] < hi
    if vis(LAB):
        room(c, *LAB, "#dff3ff", "#bfe3f7", "#c9d3de"); ceiling(c, *LAB, "#24304a"); tiles(c, LAB[0], LAB[1], FY, FY + 600, "#9fb3c8", .5)
        A = Art(c, 8, OLC); A.poly([(-1700, 820), (-1300, 820), (-1300, 1080), (-1700, 1080)], (1, 1, 1), smooth=False); text(c, "LAB", -1500, 985, 96, H_("#2a6fd6"))
        shelf(c, -700, 980, 360, 5); bench(c, -1250, 1430, 640)
        for i, col in enumerate(("#3fa7ff", "#ff5a9f", "#5fd35f")): flask(c, -1060 + i * 70, 1430, .7, col) if False else None
        P.plant(c, -350, FY, 1.2)
    if vis(BATH):
        room(c, *BATH, "#cfeaf5", "#a9d8ea", "#e9e4da"); tiles(c, BATH[0], BATH[1], 1000, FY, "#ffffff", .45); ceiling(c, *BATH, "#2a3a4a")
        P.mirror(c, SINK1, 1000, 1.2); shelf(c, 640, 1040, 260, 3); P.plant(c, 1180, FY, 1.1); divider(c, -200, "#bfe3f7")
        toilet(c, TOILET1, FY, 1.0, 1.0 if (T_CLEANS < t < 15.6 or t < 4.7) else 0); sink(c, SINK1, FY, .72)
    if vis(KIT):
        room(c, *KIT, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, *KIT); P.window(c, 1450, 900, 1.0); P.kitchen_unit(c, COUNTER, FY, 1.6, "#2bb5a5", width=420, hob=False)
        P.wall_clock(c, 1820, 760, 1.0, 8, 5); divider(c, 1250, "#cfeaf5")
    if vis(BUS):
        outside(c, *BUS); A = Art(c, 9, OLC)
        A.shape(lambda q: rrect(q, BUS[0] + 20, 900, BUS[1] - 20, FY - 60, 40), H_("#e23b3b"))
        A.poly([(BUS[0] + 60, 980), (BUS[1] - 60, 980), (BUS[1] - 60, 1260), (BUS[0] + 60, 1260)], H_("#9fd6ff"), smooth=False)
        A.poly([(BUS[0] + 60, 1270), (BUS[1] - 60, 1270), (BUS[1] - 60, FY - 100), (BUS[0] + 60, FY - 100)], H_("#f3e3c8"), smooth=False)
        for sx in (SEAT - 130, SEAT + 120):
            A.shape(lambda q: rrect(q, sx - 70, 1320, sx + 20, 1560, 18), H_("#2a6fd6")); A.shape(lambda q: rrect(q, sx - 80, 1500, sx + 110, 1560, 14), H_("#3a7fe6"))
        A.limb([(BUS[0] + 110, 1270), (BUS[0] + 110, FY - 100)], 12, H_("#ffd23f")); text(c, "BUS", (BUS[0] + BUS[1]) / 2, 960, 60, (1, 1, 1))
        for wx in (BUS[0] + 120, BUS[1] - 120): A.ell(wx, FY - 50, 58, 58, H_("#1d1b33")); A.ell(wx, FY - 50, 24, 24, H_("#b9c2cb"))
    if vis(GYM):
        room(c, *GYM, "#3a3f5a", "#4a4f6a", "#5a4a3a"); ceiling(c, *GYM, "#1c1e2c"); divider(c, GYM[0], "#cfeaf5"); A = Art(c, 8, OLC)
        A.poly([(2620, 900), (2930, 900), (2930, 1040), (2620, 1040)], H_("#ffd23f"), smooth=False); text(c, "GYM", 2775, 1005, 84, H_("#1d1b33"))
        A.poly([(MAT - 230, FY + 10), (MAT + 230, FY + 10), (MAT + 260, FY + 60), (MAT - 260, FY + 60)], H_("#35a36a"), smooth=False)
        for i in range(3): yy = 1300 + i * 140; A.limb([(2560, yy), (2700, yy)], 14, H_("#9aa0aa")); A.ell(2570, yy, 26, 40, H_("#1d1b33")); A.ell(2690, yy, 26, 40, H_("#1d1b33"))
    if vis(LOO):
        room(c, *LOO, "#e3d4f7", "#cdb8f0", "#e9e4da"); tiles(c, LOO[0], LOO[1], 1000, FY, "#ffffff", .45); ceiling(c, *LOO, "#2a2440"); divider(c, LOO[0], "#4a4f6a")
        P.mirror(c, SINK2, 1000, 1.2); P.plant(c, 3150, FY, 1.1); toilet(c, TOILET2, FY, .75); sink(c, SINK2, FY, .6, 1.0 if T_WASH - .1 < t < T_PICK else 0, t)
        if T_WASH - .1 < t < T_PICK + .2: bubbles_at(c, SINK2 - 40, FY - 330, t, 9)
    if vis(LIV):
        room(c, *LIV, "#d9a1a1", "#c98a8a", "#8a5a3a"); ceiling(c, *LIV); divider(c, LIV[0], "#cdb8f0"); shelf(c, 5300, 1000, 320, 11); P.picture(c, 4550, 880, 1.1)
        P.window(c, 5150, 900, 1.0); P.floor_lamp(c, 4300, FY, 1.4); P.sofa(c, SOFA, FY, 2.0, "#3a6fd6"); rug(c, SOFA, FY + 120, 560, 110)
def outside(c, x0, x1):
    c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#dff1fb"))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#bdb7ab")); c.rectangle(x0, FY - 60, x1 - x0, 1000); c.fill(); P.tree(c, x0 + 80, FY - 60, .9); P.tree(c, x1 - 60, FY - 60, .8)

# ======================================================== Jake's path
SIT1, UP1, SIT2 = 22.35, 27.75, 32.9
JX = [(0, 640), (4.7, 640), (6.25, -620), (11.15, -620), (12.9, 720), (15.6, 720), (17.6, 1520), (18.35, 1520), (18.85, 2120), (19.45, 2120), (19.95, 2640), (20.75, 2640),
      (22.2, TOILET2), (UP1, TOILET2), (28.3, SINK2 - 40), (31.4, SINK2 - 40), (32.8, SOFA - 120), (46.5, SOFA - 120), (47.2, SOFA + 40), (END, SOFA + 40)]
def jx(t): return lin_(JX, t)
def jv(t): return (jx(t + .03) - jx(t - .03)) / .06
STOPS = [(17.6, 18.35, COUNTER - 30, FY - 352), (18.85, 19.45, SEAT + 10, 1478), (19.95, 20.75, MAT + 40, FY - 5)]

# ======================================================== camera: slow glides
CX = [(0, 500), (4.6, 500), (5.4, -720), (6.6, -800), (7.0, -820), (7.9, -1500), (8.7, -1450), (9.3, -1150), (9.9, -1180), (11.1, -1150), (12.0, 300), (12.9, 440), (13.4, 560), (13.8, 720), (15.4, 800), (17.7, 1580), (18.5, 1620), (19.1, 2150), (19.6, 2210), (20.1, 2680), (20.8, 2720),
      (22.3, 3400), (23.9, 3420), (27.8, 3480), (28.6, 3880), (31.3, 3900), (33.0, SOFA - 60), (36.8, SOFA - 60), (37.4, SOFA - 20), (40.3, SOFA - 20), (41.0, SOFA - 40), (46.4, SOFA - 40),
      (47.3, SOFA + 120), (49.6, SOFA + 130), (END, SOFA + 120)]
CY = [(0, 1250), (4.6, 1250), (6.8, 1220), (9.0, 1220), (9.9, 1330), (11.1, 1300), (13.6, 1200), (15.4, 1180), (17.7, 1320), (20.8, 1360), (22.3, 1230), (27.8, 1200), (31.3, 1160),
      (33.0, 1280), (36.8, 1300), (37.4, 1320), (40.3, 1320), (41.0, 1300), (46.4, 1300), (47.3, 1180), (49.6, 1110), (END, 1100)]
CZ = [(0, 1.22), (4.6, 1.3), (5.3, 1.05), (6.8, 1.15), (9.0, 1.25), (9.9, 1.45), (11.1, 1.4), (12.0, 1.1), (13.0, 1.2), (13.8, 1.35), (14.4, 2.0), (15.4, 1.9), (16.2, 1.05),
      (17.7, 1.25), (20.8, 1.25), (21.4, 1.05), (22.3, 1.2), (23.0, 1.15), (27.8, 1.3), (28.6, 1.35), (30.2, 1.7), (31.3, 1.6), (32.2, 1.05), (33.0, 1.15), (36.8, 1.3),
      (37.4, 2.3), (40.3, 2.4), (41.0, 1.4), (44.0, 1.45), (45.0, 1.9), (46.4, 1.8), (47.3, 1.35), (49.6, 1.85), (END, 2.1)]
CR = [(0, 0), (END, 0)]
for L_ in (CX, CY, CZ): L_.sort()
class Cam:
    def __call__(s, t): return CC.View(kf(CX, t) + 4 * math.sin(t * .9), kf(CY, t) + 3 * math.sin(t * 1.1), max(1.0, kf(CZ, t)), 0)
CAM = Cam()

# ======================================================== people + the phone
def walker(c, kind, st, x, fy, sc, lt, exp, v, pose=None, seed=0, **kw):
    if abs(v) > 60:
        body = {"kid": "kid", "mom": "woman", "man": "man"}[kind]; mode = "run" if abs(v) > 900 else "walk"
        per, spd = SD.gait(body, st, mode); se = {"smug": "happy", "angry": "idle"}.get(exp, exp)
        c.save(); c.translate(x, fy); c.scale(sc, sc); c.translate(-x, -fy)
        if v < 0: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
        SD.draw(c, body, st, x, abs(x) / spd + seed, mode, se, fy); c.restore(); return False
    A_(c, kind, st, x, fy, sc, lt, exp, pose or P0, seed, **kw); return True
def ndirt(t):
    if t < 15.5: return 18
    if t < 21: return 8 + 3 * sum(1 for a, b, *_ in STOPS if t > a + .2)
    if t < T_WIPE + .3: return 18
    if t < T_PRESS: return 0
    return min(6, int((t - T_PRESS) * 4))
def people(c, t, v):
    fy = FY + 20
    # scientists (lab)
    sw = T_SCI - .2 < t < 11.0
    A_(c, "man", SCI1, -900, fy, 1.0, t, "unsure" if sw else "idle", SWAB(t) if sw else P0, 3)
    A_(c, "mom", SCI2, -1760, fy, .98, t, "shocked" if T_BACT - .3 < t < 11.4 else "idle", SWAB(t + 1) if sw and t < T_TEN2 - .5 else P0, 4)
    if sw:                                                                                  # cotton swabs
        for (sx, sc_, st_, ph) in ((-900, 1.0, SCI1, SWAB(t)), (-1760, .98, SCI2, SWAB(t + 1))):
            h = hand("man" if st_ is SCI1 else "mom", st_, ph, fy, sc_, sx)["R"]; A = Art(c, 5, OLC); A.limb([(h[0], h[1]), (h[0] + 50, h[1] - 40)], 7, (1, 1, 1)); A.ell(h[0] + 54, h[1] - 44, 12, 16, (1, 1, 1))
    toilet_seat_lab = True
    if toilet_seat_lab:                                                                     # toilet seat on the bench
        A = Art(c, 7, OLC); A.ell(-1560, 1405, 110, 30, H_("#e9eef5")); A.ell(-1560, 1405, 64, 14, H_("#dff3ff"), ol=False)
    petri(c, -1380, 1395, .9, 2, t, (t - T_TEN2 + .1) / .3); petri(c, -1140, 1395, .9, 20, t, (t - T_TEN2 - .25) / .3)
    if T_TEN2 + .2 < t < 11.6: tag(c, "10x MORE", -1140, 1270, 60, cl((t - T_TEN2 - .3) / .25), "#ffffff", "#c0392b")
    # cleaner scrubbing the toilet
    if 11.6 < t < 16.0:
        CK = [(11.6, -250), (12.6, TOILET1 - 170), (16.0, TOILET1 - 170)]; cx_ = lin_(CK, t); cv = (lin_(CK, t + .03) - cx_) / .03 if t < 12.6 else 0
        still = walker(c, "mom", CLEANER, cx_, fy - 40, .95, t, "happy", cv, SCRUB(t) if t > 12.6 else P0, 6)
        if still and t > 12.6:
            h = hand("mom", CLEANER, SCRUB(t), fy - 40, .95, cx_)["R"]; A = Art(c, 6, OLC); A.shape(lambda q: rrect(q, h[0] - 40, h[1] - 22, h[0] + 40, h[1] + 22, 10), H_("#ffd23f"))
            sparkles(c, TOILET1, FY - 360, t, 6, 200, 1.0, 3)
    # --- Jake
    x = jx(t); vel = jv(t); sit = SIT1 <= t < UP1 or t >= SIT2 and t < 46.5
    exp = "idle"; pose = HOLD; held = True
    if t < 4.7: exp = "shocked" if t < 2.3 else "unsure"
    elif t < 11.15: exp, pose = ("unsure", REACH) if 6.7 < t < T_TEN2 else ("shocked" if t > T_TEN2 else "unsure", HOLD)
    elif t < 15.6: exp = "happy" if t < T_NOBODY else "unsure"
    elif t < 21.0: exp = "happy"
    elif t < UP1: exp = "unsure" if t < T_EIGHT else "happy"
    elif t < 31.4: exp, pose = ("happy", WASHP) if T_WASH - .2 < t < T_PICK + .2 else ("idle", HOLD)
    elif t < T_EVERY: exp = "unsure"
    elif t < T_GOOD - .1: exp = "scared"
    elif t < T_NEXT: exp = "happy"
    else: exp = "unsure" if t < T_FACE else "shocked"
    stop = [s for s in STOPS if s[0] - .05 < t < s[1] + .05]
    if stop: pose = REACH
    if T_WASH - .2 < t < T_PICK + .2: held = False
    if sit:
        fy = FY - 90 if t < UP1 else FY - 40
        A_(c, "kid", ME, x, fy, 1.0, t, exp, dict(pose, legs="sit"), 1); jfy = fy + 125
    else:
        still = walker(c, "kid", ME, x, fy, 1.0, t, exp, vel, pose, 1); jfy = fy
        if not still: held = "walk"
    # where the phone is
    hp = hand("kid", ME, dict(pose, legs="sit") if sit else pose, fy, 1.0, x)["R"]
    if held == "walk": d_ = 1 if vel > 0 else -1; px, py, rot = x + 88 * d_, fy - 330, 0.1 * d_
    else: px, py, rot = hp[0], hp[1] - 55, 0.0
    if stop:                                                                                 # put it down, pick it back up
        a, b, sx, sy = stop[0]; k = min(cl((t - a) / .18), cl((b - t) / .18)); px, py = px + (sx - px) * ease(k), py + (sy - py) * ease(k); rot = 1.57 * ease(k)
    if T_WASH - .2 < t < T_PICK + .25:                                                       # on the edge of the sink while he washes
        k = min(cl((t - T_WASH + .2) / .2), cl((T_PICK + .25 - t) / .25)); px, py = px + (SINK2 + 105 - px) * ease(k), py + (FY - 412 - py) * ease(k); rot = 1.57 * ease(k)
    call = t >= T_PRESS - .1
    if call:                                                                                 # pressed against his face
        k = ease(cl((t - T_PRESS + .1) / .35)); px, py, rot = px + (x + 112 - px) * k, py + (fy - 560 - py) * k, -.35 * k
    big = 1.35 if t < 4.5 else 1.35 - .35 * ease(cl((t - 4.5) / .4)) if t < 4.9 else 1.0
    if t < 4.9: py -= 40 * (big - 1)
    phone(c, px, py, .62 * big, rot)
    if not (stop and min(t - stop[0][0], stop[0][1] - t) > .1) and held is True and not call and not (T_WASH - .2 < t < T_PICK + .2):
        A = Art(c, 6, OLC); A.ell(hp[0], hp[1] - 8, 21, 24, ME["skin"])                         # thumb over the phone
    if call: A = Art(c, 6, OLC); A.ell(x + 150, fy - 470, 21, 24, ME["skin"])
    if held == "walk": A = Art(c, 6, OLC); A.ell(px - 8 * d_, py + 30, 21, 24, ME["skin"])
    mood = "evil" if t < 40.4 or t > T_PRESS else "happy"
    n = ndirt(t)
    if T_WIPE - .2 < t < T_WIPE + .9:                                                        # the wipe
        k = cl((t - T_WIPE + .2) / .9); n = int(18 * (1 - k))
        A = Art(c, 6, OLC); wx = px + 40 * math.cos(t * 18); wy = py + 50 * math.sin(t * 18); A.shape(lambda q: rrect(q, wx - 55, wy - 40, wx + 55, wy + 40, 14), H_("#ff9fd0"))
        sparkles(c, px, py, t, 7, 140, .9, 8)
    if T_GOOD - .2 < t < T_WIPE - .2: mood = "happy"
    pop = None
    for a, b, *_ in STOPS:
        if a < t < a + .6: pop = (t - a) * 3
    germs_on(c, px, py, .62 * big, n, t, mood, 1.0, pop)
    if t < 4.7: sparkles(c, TOILET1, FY - 420, t, 7, 230, 1.1, 2)
    if t > T_FACE + .1:
        for i in range(3):
            u = ease(cl((t - T_FACE - .1 - i * .35) / .7)); gx = px - 30 + (x + 30 - i * 30 - px + 30) * u; gy = py + 20 + (fy - 560 + i * 40 - py - 20) * u
            germ(c, gx, gy, .3, t, GCOL[i], "evil", 30 + i)
    if T_EVERY - .1 < t < 40.4:                                                              # germs hopping between finger and phone
        for i in range(3):
            q = ((t - T_EVERY) * 1.3 + i / 3) % 1; up = q < .5; u = q * 2 if up else (q - .5) * 2
            ax, ay = px - 10, py - 30; bx, by = px + 170 + 40 * i, FY - 230
            gx = ax + (bx - ax) * (u if up else 1 - u); gy = ay + (by - ay) * (u if up else 1 - u) - 90 * math.sin(math.pi * u)
            germ(c, gx, gy, .3, t, GCOL[(i + 1) % 5], "evil", i + 20)
        A = Art(c, 6, OLC); A.ell(hp[0] - 4, hp[1] - 40 - 25 * abs(math.sin(t * 9)), 20, 22, ME["skin"])  # thumb tapping
    # tags in the scene
    if t < 4.7:
        tag(c, "10x DIRTIER", 560, 1010, 62, cl((t - 2.6) / .25), "#ffffff", "#c0392b")
    if T_SURVEY < t < UP1 + .2: pass
    return x, jfy

def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt):
    icons_ui(c, (lt - T_EIGHT + .15), 8 if lt > T_EIGHT + .6 else int(cl((lt - T_EIGHT) / .6) * 8), lt) if T_EIGHT - .15 < lt < 27.6 else None
    if T_TWO - .4 < lt < T_EVERY - .1: counter_ui(c, 2600 * ease(cl((lt - T_TWO + .4) / 2.2)), 540, 780, lt - T_TWO + .4)
def title(c): outline_text(c, "YOUR PHONE IS", 540, 560, 112, "#ffffff", 24); outline_text(c, "DIRTIER THAN A TOILET", 540, 700, 86, "#ffd23f", 20)
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
CAP = R.caps(WORDS, 0); N.WORDS, N.CAP, N.SKIP, N.END = WORDS, CAP, set(), END
frame = CC.make_frame(SH, CAM, END, N.caption, title, "world", 2.2)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": CC.stills(frame, a[2:], "/tmp/ph.png")
    elif a[1] == "match": CC.word_match(SH, CAP, WORDS)
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "phone", "/home/claude/phone_v.mp4", only)
