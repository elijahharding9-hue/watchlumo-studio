"""Say YES v3 (all fixes: side-view walking/running, real bike riding, doorways, party kids, hairdresser, busier rooms, more camera):
Say YES v2: ONE continuous world (bedroom > kitchen > hall > street > aunt's > party > bike track > salon > living room).
The camera follows him the whole way, people move and act, the only cut is the loop back to frame 1.
python3 sayyes2.py still t.. | render [ONLY=a,b]"""
import sys, os, math, random
sys.path.insert(0, "/home/claude/kit")
import sayyes as S
from sayyes import *
import ctcam as CC
import side as SD
from locations import rug, fairy_lights
FY = 1800                                    # floor line everywhere
def kf(keys, t):
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1: return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]
def kfl(keys, t):                            # linear (constant speed while travelling)
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1:
            u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u) if (t1 - t0) > 1.4 else (u * u * 2 if u < .5 else 1 - (1 - u) ** 2 * 2) * .3 + u * .7
            return v0 + (v1 - v0) * u
    return keys[-1][1]
# ---------------- where Jake is
JX = [(0, 420), (.7, 420), (2.3, 600), (4.25, 600), (5.55, 2150), (8.3, 2150), (9.2, 3330), (15.1, 3330), (16.3, 4600), (18.75, 4600), (19.9, 6000),
      (24.6, 6000), (26.6, 7900), (27.3, 8300), (28.25, 10450), (28.55, 10840), (28.85, 11400), (30.45, 11400), (31.5, 12450), (END, 12450)]
def jx(t): return kfl(JX, t)
def jv(t): return (jx(t + .03) - jx(t - .03)) / .06
BIKE0, BIKE1 = 27.3, 28.55
# ---------------- camera: follows him, framing the other person when there is one
CX = [(0, 425), (.7, 470), (2.0, 600), (2.6, 610), (4.2, 620), (5.6, 2330), (8.2, 2330), (9.25, 3500), (10.9, 3480), (11.6, 3200), (14.6, 3300), (15.0, 3340), (15.6, 3700),
      (16.4, 4780), (17.7, 4700), (18.1, 4610), (18.8, 4800), (20.0, 6330), (21.3, 6400), (22.5, 6080), (24.6, 6100), (26.6, 7950), (27.3, 8450), (28.25, 10750),
      (28.7, 11420), (30.5, 11440), (31.5, 12600), (33.3, 12500), (END, 12450)]
CY = [(0, 1200), (.7, 1200), (2.0, 1200), (14.6, 1260), (15.0, 1080), (15.4, 1250), (17.8, 1260), (18.1, 1020), (18.6, 1250), (2.6, 1110), (4.2, 1150), (5.0, 1260), (6.8, 1230), (7.4, 1000), (8.2, 1150), (9.0, 1260), (22.3, 1260), (22.8, 1080), (24.4, 1180),
      (25.2, 1260), (28.8, 1180), (29.6, 1060), (30.4, 1200), (31.5, 1300), (33.3, 1280), (33.7, 1120), (END, 1110)]
CZ = [(0, 1.45), (.8, 1.25), (2.2, 1.2), (2.6, 1.65), (4.0, 1.5), (4.6, 1.1), (5.8, 1.25), (6.9, 1.4), (7.5, 1.2), (8.4, 1.1), (9.3, 1.25), (11.2, 1.2), (12.5, 1.35), (14.5, 1.4), (14.9, 1.85), (15.3, 1.3),
      (15.5, 1.05), (16.5, 1.25), (17.7, 1.35), (18.0, 1.85), (18.5, 1.5), (18.8, 1.05), (20.1, 1.1), (21.0, .95), (22.4, 1.05), (22.9, 1.55), (24.4, 1.35), (25.0, 1.05), (27.4, 1.0),
      (28.3, 1.15), (29.0, 1.6), (30.3, 1.5), (30.8, 1.1), (33.3, 1.2), (33.7, 2.2), (END, 2.3)]
CR = [(0, 0), (2.5, -2), (4.1, 0), (5.0, 2), (5.6, 0), (16.0, -2), (17.0, 1), (22.7, 3), (24.0, 0), (27.6, -3), (28.2, 3), (29.6, -2), (30.6, 0), (END, 0)]
CX.sort(); CY.sort(); CZ.sort(); CR.sort()
HAIRDR = random_casual("mom", 77, MUM)
class Cam:
    def __call__(s, t): return CC.View(kf(CX, t) + 6 * math.sin(t * 1.3), kf(CY, t) + 5 * math.sin(t * 1.7), max(1.0, kf(CZ, t)), kf(CR, t))
CAM = Cam()

# ---------------- the world, piece by piece (only what's on screen gets drawn)
def room(c, x0, x1, top, bot, floor):
    c.set_source(lin(300, FY, (0, top), (1, bot))); c.rectangle(x0, -400, x1 - x0, FY + 400); c.fill()
    c.set_source_rgb(*H_(floor)); c.rectangle(x0, FY, x1 - x0, 900); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(x0, FY - 14, x1 - x0, 18); c.fill()
    c.set_source_rgba(0, 0, 0, .07); c.set_line_width(5)
    for x in range(int(x0) // 160 * 160, int(x1), 160): c.move_to(x, FY + 4); c.line_to(x + (x - 540) * .2, 2800); c.stroke()
def outside(c, x0, x1, ground="#d6d0c4"):
    c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#dff1fb"))); c.rectangle(x0, -400, x1 - x0, FY + 400); c.fill()
    c.set_source_rgb(*H_(ground)); c.rectangle(x0, FY - 60, x1 - x0, 1000); c.fill()
def divider(c, x, door=True, col="#e9e4da"):
    """a wall with a doorway in it: lintel above, frame posts each side (you run THROUGH the doorway)"""
    A = Art(c, 9, OLC); A.poly([(x - 140, -400), (x + 140, -400), (x + 140, 880), (x - 140, 880)], H_(col), smooth=False)
    for sg in (-1, 1): A.poly([(x + sg * 140 - 18, 860), (x + sg * 140 + 18, 860), (x + sg * 140 + 18, FY), (x + sg * 140 - 18, FY)], (1, 1, 1), smooth=False)
    A.poly([(x - 158, 860), (x + 158, 860), (x + 158, 892), (x - 158, 892)], (1, 1, 1), smooth=False)
def ceiling(c, x0, x1, col="#2a2440"):
    c.set_source_rgb(*H_(col)); c.rectangle(x0, -400, x1 - x0, 760); c.fill(); A = Art(c, 7, OLC)
    for x in range(int(x0) + 300, int(x1), 650):
        A.limb([(x, 360), (x, 430)], 6, H_("#555a66")); A.shape(lambda q: (q.move_to(x - 70, 500), q.line_to(x + 70, 500), q.line_to(x + 40, 430), q.line_to(x - 40, 430), q.close_path()), H_("#ffd23f"))
        g = cairo.RadialGradient(x, 520, 10, x, 520, 420); g.add_color_stop_rgba(0, 1, .95, .7, .25); g.add_color_stop_rgba(1, 1, .95, .7, 0); c.set_source(g); c.rectangle(x - 420, 500, 840, 900); c.fill()
def shelf(c, x, y, w=320, seed=1):
    A = Art(c, 7, OLC); A.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 22), (x - w / 2, y + 22)], H_("#b07a45"), smooth=False); r = random.Random(seed)
    xx = x - w / 2 + 20
    while xx < x + w / 2 - 40:
        bw = r.uniform(24, 40); bh = r.uniform(70, 120); A.poly([(xx, y - bh), (xx + bw, y - bh), (xx + bw, y), (xx, y)], H_(r.choice(("#e23b3b", "#3fa7ff", "#ffd23f", "#35a36a", "#7b5cff"))), smooth=False); xx += bw + 4
def rooms(c, t, v):
    lo, hi = v.x - W / v.z, v.x + W / v.z
    def vis(a, b): return b > lo - 50 and a < hi + 50
    if vis(0 - 600, 1350):                                                       # BEDROOM
        room(c, -800, 1350, "#7f95e6", "#a5b6f3", "#b98a5e"); c.save(); P.window(c, 760, 1000, 1.2); c.restore()
        A = Art(c, 8, OLC); A.poly([(-80, 880), (140, 880), (140, 1150), (-80, 1150)], H_("#ffd23f"), smooth=False); outline_text(c, "2026", 30, 985, 66, "#ffffff", 12)
        ceiling(c, -800, 1350); shelf(c, 330, 980, 340, 2); P.picture(c, 1120, 900, 1.0)
        P.bed(c, -260, FY, 1.55, "#7b5cff", "#ffffff", "#3fa7ff"); P.desk(c, 1100, FY, 1.0, drawers=True, laptop=True); rug(c, 600, FY + 120, 520, 110)
    if vis(1300, 3000):                                                          # KITCHEN
        room(c, 1350, 2950, "#ffe7c2", "#ffd59a", "#c98f5e"); P.window(c, 1800, 950, 1.1); P.kitchen_unit(c, 2550, FY, 1.6, "#2bb5a5", width=700); P.fridge(c, 1550, FY, 1.6); P.wall_clock(c, 2300, 760, 1.2, 8, 5)
        ceiling(c, 1350, 2950); shelf(c, 2650, 980, 360, 4); P.picture(c, 2050, 820, .9, kind="fruit") if False else None
        divider(c, 1350)
    if vis(2900, 3900):                                                          # HALL + FRONT DOOR
        room(c, 2950, 3850, "#b7d3ff", "#9cc0f2", "#a0784f"); ceiling(c, 2950, 3850); P.picture(c, 3150, 900, 1.3); P.mirror(c, 3420, 1000, 1.2); P.plant(c, 3020, FY, 1.3); divider(c, 2950)
        op = 1 if 8.35 < t else 0
        c.save(); c.rectangle(3610, 940, 230, 860); c.clip(); c.set_source(lin(900, FY, (0, "#8fd0ff"), (1, "#dff1fb"))); c.paint(); P.tree(c, 3760, FY, .7); c.restore()
        A = Art(c, 10, OLC); A.poly([(3600, 930), (3850, 930), (3850, FY), (3600, FY)], (1, 1, 1), smooth=False) if False else None
        c.set_source_rgb(*OLC); c.set_line_width(16); c.rectangle(3610, 940, 230, 860); c.stroke()
        if not op: A.poly([(3610, 940), (3840, 940), (3840, FY), (3610, FY)], H_("#c0392b"), smooth=False); A.ell(3810, 1380, 14, 14, H_("#ffd23f"))
        else: A.poly([(3610, 940), (3540, 980), (3540, FY - 40), (3610, FY)], H_("#a93226"), smooth=False)
    if vis(3850, 5450):                                                          # STREET
        outside(c, 3850, 5450); P.shop_front(c, 4300, FY - 60, 1.5, "PETS", "#2bb5a5"); P.shop_front(c, 5050, FY - 60, 1.5, "CAFE", "#e2734a"); P.street_light(c, 4650, FY - 40, 1.3)
        P.tree(c, 3950, FY - 50, 1.2)
        A = Art(c, 10, OLC); A.poly([(3800, -400), (3880, -400), (3880, FY), (3800, FY)], H_("#9cc0f2"), smooth=False)
    if vis(5400, 6850):                                                          # AUNT'S DINING ROOM
        room(c, 5450, 6850, "#c8e6c9", "#a5d6a7", "#8a5a3a"); ceiling(c, 5450, 6850); shelf(c, 6050, 1000, 300, 7); P.window(c, 5750, 900, 1.1); P.picture(c, 6500, 820, 1.2); fairy_lights(c, 5450, 6850, 560, t)
        P.table(c, 6350, FY - 120, 2.0, "#b07a45", cloth="#d8232f"); divider(c, 5450, col="#a5d6a7")
    if vis(6800, 8150):                                                          # PARTY HALL
        room(c, 6850, 8150, "#ffe082", "#ffd54f", "#b98a5e"); ceiling(c, 6850, 8150, "#5a3a6a"); fairy_lights(c, 6850, 8150, 520, t); divider(c, 6850, col="#ffd54f")
        for bx, col in ((7000, "#e23b3b"), (7300, "#3fa7ff"), (7650, "#35a36a"), (8000, "#ff5a9f")):
            yb = 700 + 20 * math.sin(t * 2 + bx); A = Art(c, 6, OLC); c.set_source_rgb(*OLC); c.set_line_width(3); c.move_to(bx, yb + 90); c.line_to(bx + 10, yb + 330); c.stroke(); A.ell(bx, yb, 70, 90, H_(col))
        for px_ in (7100, 7500, 7900): P.table(c, px_, FY, 1.0, "#b07a45", cloth="#ffffff"); S.party(c, px_, FY - 360, .55, 1.0, "#e23b3b")
    if vis(8100, 11050):                                                         # BIKE TRACK
        outside(c, 8150, 11050, "#8acb6a"); c.set_source_rgb(*H_("#c9744a")); c.rectangle(8150, FY - 40, 2900, 220); c.fill(); c.set_source_rgb(1, 1, 1)
        for x in range(8160, 11050, 160): c.rectangle(x, FY + 60, 80, 14); c.fill()
        for x in range(8300, 11000, 520): P.tree(c, x, FY - 60, 1.0 + .2 * math.sin(x))
        A = Art(c, 8, OLC)
        for bx, txt in ((8450, "BIKE RACE"), (10500, "FINISH")):
            A.limb([(bx - 380, FY), (bx - 380, 950)], 18, (1, 1, 1)); A.limb([(bx + 380, FY), (bx + 380, 950)], 18, (1, 1, 1)); A.poly([(bx - 380, 960), (bx + 380, 960), (bx + 380, 1080), (bx - 380, 1080)], H_("#e23b3b"), smooth=False); text(c, txt, bx, 1045, 80, (1, 1, 1))
        divider(c, 8150, col="#ffd54f")
    if vis(11000, 12000):                                                        # SALON
        room(c, 11050, 12000, "#ffd6e7", "#ffc2d9", "#e9e2da"); ceiling(c, 11050, 12000); shelf(c, 11800, 1050, 260, 9); P.mirror(c, 11400, 920, 2.4, w=170, h=170); P.plant(c, 11900, FY, 1.2); divider(c, 11050, col="#ffc2d9")
        A = Art(c, 8, OLC); A.poly([(11250, 1420), (11550, 1420), (11550, 1560), (11250, 1560)], H_("#3a3456"), smooth=True); A.limb([(11400, 1560), (11400, FY)], 26, H_("#9aa0aa")); A.ell(11400, FY, 120, 22, H_("#9aa0aa"))
    if vis(11950, 13600):                                                        # LIVING ROOM
        room(c, 12000, 13600, "#d9a1a1", "#c98a8a", "#8a5a3a"); ceiling(c, 12000, 13600); shelf(c, 13300, 1000, 300, 11); P.picture(c, 12550, 880, 1.1); P.window(c, 12900, 900, 1.1); P.floor_lamp(c, 12100, FY, 1.4); P.sofa(c, 12500, FY, 2.0, "#3a6fd6")
        fairy_lights(c, 12000, 13600, 560, t); divider(c, 12000, col="#d9a1a1")

# ---------------- people
def walker(c, kind, st, x, fy, sc, lt, exp, v, pose=None, seed=0, run=False, **kw):
    """moving: real side-view walk/run (feet planted, turned the way he's going). still: front view."""
    if abs(v) > 60:
        body = {"kid": "kid", "mom": "woman", "man": "man"}[kind]; mode = "run" if (run or abs(v) > 700) else "walk"
        per, spd = SD.gait(body, st, mode); se = {"idle": "idle", "happy": "happy", "scared": "scared", "shocked": "shocked", "tired": "tired", "sad": "sad", "unsure": "unsure", "smug": "happy"}.get(exp, "idle")
        c.save(); c.translate(x, fy); c.scale(sc, sc); c.translate(-x, -fy)
        if v < 0: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
        SD.draw(c, body, st, x, abs(x) / spd * (1 if v > 0 else 1) + seed, mode, se, fy); c.restore()
    else: A_(c, kind, st, x, fy, sc, lt, exp, pose or P0, seed, **kw)
def rider(c, x, t, exp):
    """on the bike, side view, pedalling"""
    bx = x + 60; S.bike(c, bx, FY - 142, 1.5)
    per, spd = SD.gait("kid", ME, "walk"); c.save(); c.translate(x, 0); c.rotate(0); c.restore()
    c.save(); c.translate(x, FY - 81); c.rotate(math.radians(12)); c.translate(-x, -(FY - 81))
    SD.draw(c, "kid", ME, x, t * 2.2, "walk", exp, FY - 81); c.restore()
    A = Art(c, 7, OLC); A.limb([(x + 40, FY - 500), (bx + 150, FY - 440)], 34, ME["top"]); A.ell(bx + 158, FY - 440, 22, 24, ME["skin"])   # arm on the handlebars
def head_top(x, fy, sc): return x, fy - 684 * sc
def sidehead(x, fy, sc): return x + 12 * sc, fy - 690 * sc
def hat(c, x, fy, sc, k=1.0):
    if k <= 0: return
    hx, hy = head_top(x, fy, sc); q = back(min(1, k), 1.8); A = Art(c, 7, OLC)
    A.poly([(hx - 62 * sc * q, hy + 64 * sc), (hx + 62 * sc * q, hy + 64 * sc), (hx, hy - 140 * sc * q)], H_("#ff5a9f"), smooth=False); A.ell(hx, hy - 146 * sc * q, 18 * sc, 18 * sc, H_("#ffd23f"))
def people(c, t, v):
    x = jx(t); vel = jv(t); sc = 1.0; fy = FY + 20
    # --- extras first (behind Jake)
    if t < 8.4: walker(c, "mom", MUM, 2520, fy, 1.02, t, "happy", 0, dict(L=(20, 10, False), R=(80, 60, False)), 2)                  # mom at the stove
    else: walker(c, "mom", MUM, 2520, fy, 1.02, t, "happy", 0, WAVE, 2)
    if t < 8.4:                                                                   # pancakes flipping onto the plate
        S.pancakes(c, 2330, 1400, .8, 2 + int(cl((t - T_PAN + .3) / 1.6) * 8), t)
        q = ((t - 5.6) * 1.6) % 1
        if t > 5.6: A = Art(c, 6, OLC); px, py = 2600 + (2330 - 2600) * q, 1400 - 230 * math.sin(math.pi * q); c.save(); c.translate(px, py); c.rotate(q * 6.28); A.ell(0, 0, 90, 20, H_("#e9a95a")); c.restore()
    else: S.pancakes(c, 2330, 1400, .8, 10, t)
    if 8.35 < t < 11.4:                                                           # friend at the front door
        fxp = 3730 if t < 10.9 else 3730 + 900 * (t - 10.9)
        walker(c, "kid", FRIEND, fxp, fy, .95, t, "happy", 0 if t < 10.9 else 900, WAVE, 4, wave=12 if t < T_Y3 else 0)
    if 11.0 < t < 16.0:                                                           # little brother runs in, begs, runs off cheering
        bx = kfl([(11.0, 2500), (11.9, 3020), (14.8, 3020), (15.8, 1900)], t); bv = (kfl([(11.0, 2500), (11.9, 3020), (14.8, 3020), (15.8, 1900)], t + .03) - bx) / .03
        y4 = t - T_Y4
        walker(c, "kid", BRO, bx, fy, .8, t, "sad" if y4 < .2 else "happy", bv, PLEAD if y4 < .2 else dict(CHEER, _arms=True), 7, run=True, hop=60 if 11.9 < t < T_Y4 else 0)
    if t < 19.5:                                                                  # the stranger with his parrot
        walker(c, "man", STRANGER, 4950, fy - 50, .93, t, "smug", 0, OFFER, 5)
    y5 = t - T_Y5; f = ease(cl(y5 / .4))
    if t < 18.6:
        jhx, jhy = head_top(jx(t), fy, sc)
        px, py = 5080 + (jhx - 5080) * f, 1230 + (jhy - 45 - 1230) * f - 300 * math.sin(math.pi * f)
        if f < 1: S.parrot(c, px, py, .8 - .3 * f, t, 1.0 if 0 < y5 < .45 else .2, -1 if f > 0 else 1)
    n = 6 + int(34 * ease(cl((t - T_EVERY + .2) / 1.4)))                         # the dish tower
    S.dish_tower(c, 6350, FY - 330, 1.1, n if t > 18.5 else 6, t, 1.0 if t < 24.8 else .3)
    walker(c, "mom", AUNT, 6700, fy - 50, .93, t, "smug", 0, dict(L=(88, 90, False), R=(20, 10, False)) if 18.7 < t < 24.5 else P0, 9)
    for i, px_ in enumerate((7100, 7500, 7900)):                                  # PARTY! signs as he runs past
        k = t - (T_THREE + i * .25)
        if k > 0: S.party(c, px_, 1050, .7, k, ("#e23b3b", "#3fa7ff", "#35a36a")[i])
    if t >= BIKE1: S.bike(c, 10900, FY - 142, 1.5)                                  # parked bike
    for i, px_ in enumerate((7100, 7500, 7900)):                                  # kids at each party, hopping + party hats
        for j, (dx, sd) in enumerate(((-150, 50 + i * 2), (150, 51 + i * 2))):
            kx = px_ + dx; k_st = random_casual("kid", sd, ME); A_(c, "kid", k_st, kx, fy - 40, .78, t + i + j, "happy", CHEER if (t * 2 + i + j) % 2 < 1 else P0, sd, hop=50)
            hat(c, kx, fy - 40 - 50 * abs(math.sin(((t + i + j) * 3.2 % 1) * math.pi)) * 0, .78, 1.0)
    hk = 28.6 < t < 29.5                                                          # hairdresser with the clippers
    if 27.0 < t < 31.0: walker(c, "mom", HAIRDR, 11640, fy - 30, .95, t, "smug" if hk else "happy", 0, dict(L=(20, 10, False), R=(130, 120, False)) if hk else P0, 12)
    if t > 30.6:                                                                  # mom pops in: "again tomorrow?"
        mx = kf([(30.6, 13500), (31.3, 13050)], t); walker(c, "mom", MUM, mx, fy, 1.02, t, "happy", -400 if t < 31.3 else 0, dict(L=(20, 10, False), R=(60, 40, False)), 2)
    # --- Jake
    exp = "idle"; pose = None
    if t < 2.4: exp = "shocked" if t < .7 else "unsure"
    elif t < 4.25: exp, pose = "shocked", SHR
    elif t < 5.6: exp = "happy"
    elif t < 8.3: exp, pose = ("happy", CHEER) if t > T_Y2 - .1 else ("idle", P0)
    elif t < 11.0: exp, pose = ("happy", CHEER) if t > T_Y3 - .1 else ("happy", P0)
    elif t < 15.1: exp, pose = ("sad", P0) if t > T_Y4 else ("unsure", SHR)
    elif t < 18.75: exp, pose = ("shocked", P0) if t > T_Y5 + .2 else ("unsure", P0)
    elif t < 24.6: up = t > T_HAND - .15; exp, pose = ("scared", HANDUP) if up else ("unsure", P0)
    elif t < BIKE0: exp = "happy" if t < 25.6 else "tired"
    elif t < 30.45: exp = "scared" if t < 29.4 else "shocked"
    elif t < 31.5: exp = "tired"
    else: exp = "tired" if t < T_SAY - .35 else "shocked"
    sit = t >= 31.5
    yank = 40 * ease(cl((t - T_HAND + .15) / .2)) if 22.4 < t < 24.6 else 0
    if BIKE0 <= t < BIKE1:                                                        # riding: sitting on it, pedalling, hands on the bars
        brk = cl((t - 28.25) / .35); rider(c, x, t * (1 - .9 * brk) + brk * 28.25, "scared" if t < 28.2 else "shocked")
        if brk < 1:
            c.set_source_rgba(1, 1, 1, .7); c.set_line_width(10); c.set_line_cap(1)
            for i in range(6): yy = 1150 + i * 110; c.move_to(x - 300 - 200 * ((t * 5 + i * .3) % 1), yy); c.line_to(x - 520 - 200 * ((t * 5 + i * .3) % 1), yy); c.stroke()
        jfy, jsc = FY - 81 - 60, 1.0
    elif sit:
        A_(c, "kid", ME, x, FY - 40, 1.0, t, exp, P0 if t < T_SAY else dict(L=(40, 90, False), R=(40, 90, False)), 1, legs="sit") if False else A_(c, "kid", ME, x, FY - 40, 1.0, t, exp, dict(P0, legs="sit") if t < T_SAY - .35 else dict(L=(15, 60, True), R=(15, 60, True), legs="sit"), 1)
        jfy, jsc = FY - 40 + 125, 1.0                                         # (sitting: the head is 125 lower)
    else:
        walker(c, "kid", ME, x, fy - yank, sc, t, exp, vel, pose, 1, run=abs(vel) > 900, shake=1.5 if (1.6 < t < 2.4 or 22.6 < t < 24.6) else 0)
        jfy, jsc = fy - yank, sc
    hx, hy = head_top(x, jfy, jsc)
    if BIKE0 <= t < BIKE1: hx, hy = x + 139, FY - 81 - 690 + 13 - 20
    if t < 4.3: S.yes_stamp(c, x + 6, jfy - 640 * jsc, .62, 1.0)
    if 22.6 < t < 24.6:                                                           # the invisible string yanking his arm up
        k = cl((t - T_HAND + .15) / .2); A = Art(c, 8, OLC); cy_ = hy - 420; A.limb([(x + 60, cy_), (x + 300, cy_)], 22, H_("#b07a45")); A.limb([(x + 180, cy_ - 50), (x + 180, cy_ + 60)], 22, H_("#b07a45"))   # puppet cross
        c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.move_to(x + 180, cy_ + 20); c.line_to(x + 178, hy - 150 + 300 * (1 - k)); c.stroke()
    if 25.4 < t < 29.4: hat(c, hx, hy + 684 * jsc, jsc, (t - 25.4) / .25)
    if 28.6 < t < 29.45:                                                          # clippers buzzing round his head + hair falling
        A = Art(c, 6, OLC); a = t * 18; cx_, cy_ = hx + 170 * math.cos(a), hy + 60 + 80 * math.sin(a)
        A.poly([(cx_ - 30, cy_ - 50), (cx_ + 30, cy_ - 50), (cx_ + 30, cy_ + 50), (cx_ - 30, cy_ + 50)], H_("#3a3456"), smooth=True)
        rr = random.Random(int(t * 30))
        for i in range(8): A.ell(hx + rr.uniform(-160, 160), hy + rr.uniform(0, 500) + (t * 900) % 200, 12, 5, H_("#6b3e22"), ol=False)
    if t >= 29.35: S.bowlcut(c, x, jfy, jsc, cl((t - 29.35) / .15))
    if t >= T_Y5 + .4: S.parrot(c, hx + 10, hy - 45 + (0 if t < 29.35 else -30), .5, t, .1)   # the parrot never leaves
    # speech bubbles above heads
    bubble2(c, x + 40, jfy - 860, "YES!", (t - T_Y2 + .05) / .25, 80, (0, 1)) if T_Y2 - .05 < t < 8.3 else None
    bubble2(c, x + 40, jfy - 860, "YES!", (t - T_Y3 + .05) / .25, 80, (0, 1)) if T_Y3 - .05 < t < 11.0 else None
    bubble2(c, x - 60, jfy - 850, "...yes", (t - T_Y4 + .05) / .25, 72, (.2, 1)) if T_Y4 - .05 < t < 15.3 else None
    bubble2(c, x - 120, jfy - 880, "...yes?", (t - T_Y5 + .05) / .25, 66, (.4, 1)) if T_Y5 - .05 < t < 18.7 else None
    if T_SOME + .5 < t < T_SAY - .4: bubble2(c, kf([(30.6, 13500), (31.3, 13050)], t) - 470, FY - 820, "AGAIN TOMORROW?", (t - T_SOME - .5) / .25, 56, (.6, 1))

def S_world(c, lt): v = CAM(lt); rooms(c, lt, v); people(c, lt, v)
def U_hook(c, lt):
    if lt < 4.3: S.clock24(c, 540, 330, .9, 24 * 3600 - max(0, lt - .7))
SH = [(0.0, "world", S_world, U_hook), (END - .35, "loop", None, None)]
frame = CC.make_frame(SH, CAM, END, N.caption, S.title, "world", 1.7)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": CC.stills(frame, a[2:], "/tmp/sy2.png")
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "sayyes3", "/home/claude/sayyes3_v.mp4", only)
