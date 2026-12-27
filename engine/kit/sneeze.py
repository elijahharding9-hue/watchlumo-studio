"""Every time you sneeze, you teleport somewhere random (owner-approved script, 27 Dec 2026). Rule 74: NO HARD CUTS.
Every place change is a SNEEZE PUFF (a white cloud fills the screen and clears in the new place) or a glide between
rooms laid side by side. Places: KITCHEN | PENGUINS | ROOF | CLASS | STAGE | CRUSH KITCHEN | BEDROOM+LAB | FRONT DOOR.
python3 sneeze.py sheet t.. | board | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import bodyswap as B
from bodyswap import (T, H_, Art, OLC, cairo, act, POSE, held_phone, HOLD, P, R, RR, grad, font, ltxt, ctxt, bubble, sact,
                      tag, outline_text, glow, punch, karaoke, cl, kf, FY, CC, np, cv2, ease, back, rr, win, lerp, AMBER, dress_as, blush)
import acting

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/sneeze/words.json"))]
END = 40.0
PJ = dict(T.HERO, moutfit="tee", top=H_("#7fa3cf"), top2=H_("#e9eef5"), pants=H_("#7fa3cf"))      # you, in pajamas all day
MOM = dict(T.MOM, hair=H_("#4a2e1e"), skin=H_("#d9a07a"))
CRUSH = T.STU2; TEACH = T.TEACH; ST1, ST2, ST3 = T.STU, T.S3, T.S4
SCI1 = T.SCI; SCI2 = T.M(dress_as(dict(T.MUMK, whair="bun", hair=H_("#3a2a20"), skin=H_("#e8b893")), "scientist", "woman"), eye=.14, hsq=1.1)
WALK = [T.PW, T.PM, T.PJ, T.W2]
POSE["SNEEZE"] = dict(L=(40, 150, True), R=(40, 150, True))          # hands up toward the face, about to sneeze
POSE["PINCH"] = dict(L=(20, 10, False), R=(30, 160, True))           # one hand pinching the nose

KI0, KI1 = 0, 1400; PG0, PG1 = 1400, 3200; RF0, RF1 = 3200, 4400; CL0, CL1 = 4400, 5800
STG0, STG1 = 5800, 7400; CK0, CK1 = 7400, 8600; BD0, BD1 = 8600, 9700; LB0, LB1 = 9700, 10800; DR0, DR1 = 10800, 12200
CEIL = 250
F1 = (640, 1290, 2.05)
POSE["ACHOO_ARMS"] = dict(L=(60, 50, False), R=(60, 50, False))
# sneeze puffs: (time the cloud is fullest) -> the camera jumps while it hides the screen
PUFFS = [5.55, 9.65, 15.85, 19.85, 39.6]
CAMK = [(0, *F1), (1.6, 645, 1285, 2.12), (3.0, 650, 1280, 2.18), (3.35, 600, 1300, 1.05), (4.7, 610, 1280, 1.15), (5.2, 640, 1180, 1.7), (5.55, 640, 1175, 1.75),
        (5.56, 2300, 1250, 1.5), (6.4, 2300, 1260, .85), (7.8, 2310, 1260, .88), (8.1, 2320, 1220, 1.45), (9.65, 2330, 1215, 1.6),
        (9.66, 3800, 1150, .9), (10.9, 3810, 1100, .92), (11.4, 3900, 560, 1.25), (11.85, 3905, 555, 1.3),
        (12.2, 5100, 1250, .9), (13.9, 5120, 1250, .95), (14.3, 5180, 1150, 2.0), (15.85, 5185, 1145, 2.2),
        (15.86, 6600, 960, 1.35), (17.2, 6600, 970, 1.28), (18.2, 6600, 1150, .78), (19.4, 6600, 1140, .74), (19.85, 6600, 900, 1.45),
        (19.86, 8000, 1250, 1.2), (21.5, 8010, 1245, 1.25), (22.0, 9150, 1260, 1.05), (23.1, 9160, 1255, 1.1),
        (23.6, 10250, 1260, 1.05), (25.6, 10260, 1255, 1.12), (26.1, 9150, 1300, 1.1), (28.2, 9160, 1300, 1.18),
        (28.7, 11700, 1250, .8), (31.9, 11710, 1250, .83), (32.3, 11300, 1220, 1.25), (34.8, 11310, 1215, 1.32),
        (35.2, 11270, 1080, 2.0), (36.6, 11275, 1075, 2.1), (36.9, 11250, 1200, 1.4), (37.35, 11252, 1198, 1.45), (37.6, 11250, 1100, 2.0), (39.6, 11252, 1095, 2.2), (39.61, *F1), (END, *F1)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 7 * math.sin(t * 1.7), y + 6 * math.sin(t * 2.3), max(.45, z), 0)
CAM = Cam()

# ------------------------------------------------ props
def cloud(c, x, y, r, col=(1, 1, 1), a=1.0):
    c.set_source_rgba(*col, a)
    for dx, dy, rr_ in ((0, 0, 1), (-.7, .15, .75), (.7, .15, .75), (-.35, -.45, .7), (.4, -.4, .65), (0, .4, .8)): c.new_path(); c.arc(x + dx * r, y + dy * r, rr_ * r, 0, 6.3); c.fill()
def penguin(c, x, fy, s=1.0, t=0.0, look=0, flap=False):
    A = Art(c, 6, OLC); b = 4 * math.sin(t * 6 + x)
    A.ell(x, fy - 230 * s + b, 90 * s, 150 * s, H_("#2a2d36")); A.ell(x + look * 10 * s, fy - 205 * s + b, 62 * s, 115 * s, H_("#f4f1ea"))
    A.ell(x, fy - 380 * s + b, 62 * s, 58 * s, H_("#2a2d36"))
    for dx in (-22, 22): A.ell(x + (dx + look * 14) * s, fy - 388 * s + b, 13 * s, 15 * s, (1, 1, 1)); c.set_source_rgb(.05, .05, .08); c.arc(x + (dx + look * 18) * s, fy - 386 * s + b, 6 * s, 0, 6.3); c.fill()
    A.poly([(x + (look * 30 - 18) * s, fy - 362 * s + b), (x + (look * 30 + 18) * s, fy - 362 * s + b), (x + look * 60 * s, fy - 335 * s + b)], H_("#f0a030"), smooth=False)
    for sd in (-1, 1):
        ang = .9 if flap and int(t * 8) % 2 else .25
        c.save(); c.translate(x + sd * 82 * s, fy - 300 * s + b); c.rotate(-sd * ang); A.ell(0, 70 * s, 22 * s, 80 * s, H_("#2a2d36")); c.restore()
    for dx in (-35, 35): A.ell(x + dx * s, fy - 8 * s, 32 * s, 12 * s, H_("#f0a030"))
def achoo(c, x, y, k, size=110):
    if k <= 0: return
    q = back(min(1, k / .3)); c.save(); c.translate(x, y); c.scale(q, q); c.rotate(-.08)
    for j in range(10):
        a = j * .628; c.set_source_rgba(1, 1, 1, .9); c.set_line_width(14); c.move_to(math.cos(a) * 200, math.sin(a) * 120); c.line_to(math.cos(a) * 280, math.sin(a) * 170); c.stroke()
    outline_text(c, "ACHOO!", 0, size * .35, size, AMBER, 14); c.restore()
def tickle(c, x, y, t):
    c.set_source_rgba(.17, .14, .19, .8); c.set_line_width(5)
    for j in range(3):
        a = -.6 + j * .6 + .15 * math.sin(t * 20 + j); c.new_path(); c.move_to(x + 40 * math.cos(a), y + 40 * math.sin(a)); c.line_to(x + 70 * math.cos(a), y + 70 * math.sin(a)); c.stroke()
def snow(c, v, t, n=70):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z; top = v.y - 1100 / v.z
    for i in range(n):
        x = lo + ((i * 613 + t * 40 * (1 + i % 3)) % 1000) / 1000 * (hi - lo); y = top + ((i * 271 + t * 160 * (1 + i % 2)) % 1000) / 1000 * 2400 / v.z
        c.set_source_rgba(1, 1, 1, .85); c.arc(x, y, 6 + (i % 3) * 3, 0, 6.3); c.fill()

# ------------------------------------------------ sets
def sky(c, v, t):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z; top = v.y - 1100 / v.z
    if PG0 - 300 < v.x < PG1 + 300: grad(c, lo, min(top, -3000), hi, FY + 50, "#a9c4dc", "#e8f1f7")
    elif v.x > DR0 - 300: grad(c, lo, min(top, -3000), hi, FY + 50, "#4fa6e6", "#cfe9f7")
    else: grad(c, lo, min(top, -3000), hi, FY + 50, "#8fb6d6", "#f3dcc0")
    c.set_source_rgb(*H_("#6f6a60")); c.rectangle(lo, FY, hi - lo, 4000); c.fill()
def kitchen(c, x0, x1, wall="#ead9bd", floor="#8a6a4a", unit="#6f8a86"):
    B.room2(c, x0, x1, wall, "#d9c3a0", floor)
    glow(c, x0 + 420, 980, 420, "#fff0c8", .5); P.window(c, x0 + 420, 990, 1.2, "day", "#7a8a8a")
    P.fridge(c, x1 - 180, FY, 1.55, "#dfe5e8"); P.kitchen_unit(c, x0 + 900, FY, 1.55, col=unit, top="#e9e4da", width=480, hob=True, sink=False)
    R(c, x0 + 640, 760, x0 + 1100, 800, "#8a6a4a")
    for i, col in enumerate(("#c96a4a", "#e0c070", "#6a8aa0", "#9a7a5a")): R(c, x0 + 660 + i * 100, 690, x0 + 730 + i * 100, 760, col) if x0 > 0 else None
def penguins_set(c, t):
    R(c, PG0, 1350, PG1, FY, "#dfeaf2", ol=False)
    A = Art(c, 6, OLC)
    for i, (mx, mh) in enumerate(((1550, 650), (2000, 900), (2550, 720), (3050, 980))): A.poly([(mx - 420, 1360), (mx, 1360 - mh), (mx + 420, 1360)], H_("#c9d9e6" if i % 2 else "#b9cddd"), smooth=False)
    c.set_source_rgb(*H_("#eef5fa")); c.rectangle(PG0, 1350, PG1 - PG0, 4000); c.fill()
    for j in range(5): c.set_source_rgba(.75, .85, .92, .6); c.rectangle(PG0, 1500 + j * 90, PG1 - PG0, 6); c.fill()
def roof_set(c, t):
    P.house(c, 3800, FY, 2.4, "#b98a6e", "#5a4036", "#3f5d7a", storeys=2, width=420)
    P.tree(c, 3350, FY, 2.0, "round", "#5f8a5a"); P.tree(c, 4250, FY, 1.8, "round", "#5f8a5a"); P.road(c, RF0, RF1, FY, 1.0)
def classroom(c, t):
    B.room2(c, CL0, CL1, "#d7dbd3", "#c3c8bf", "#7a6f62")
    R(c, 4460, 720, 4960, 1100, "#f4f4f0"); ctxt(c, "MATH TEST", 4710, 830, 56, "#2a3a6a"); ctxt(c, "NO TALKING", 4710, 960, 44, "#a03a3a")
    c.new_path(); P.wall_clock(c, 5250, 760, 1.0, 10, 15); c.new_path(); glow(c, 5550, 950, 380, "#fff2cc", .45); P.window(c, 5560, 960, 1.05, "day", "#7a8a8a")
def class_desks(c, t):
    for dx in (4750, 5180, 5520): P.desk(c, dx, FY, 1.35, "#c9a77a", drawers=False, laptop=False)
    R(c, 5110, 1450, 5250, 1470, "#f4f4ee"); ltxt(c, "TEST", 5120, 1466, 14, "#2a3a6a")
def stage_set(c, t):
    R(c, STG0 - 900, -1500, STG1 + 900, 1500, "#1a1626", ol=False)
    for i in range(16):                                                                                   # the crowd: rows of heads (10,000)
        y = 1560 + i * 62
        for j in range(62):
            x = STG0 - 880 + j * 54 + (i % 2) * 27; c.set_source_rgb(.12 + .02 * (i % 3), .1, .16); c.arc(x, y, 30, 0, 6.3); c.fill()
            if (i + j) % 3 == 0: c.set_source_rgb(1, 1, 1); c.arc(x - 8, y - 4, 5, 0, 6.3); c.arc(x + 8, y - 4, 5, 0, 6.3); c.fill()
    R(c, 6100, 1300, 7100, 1500, "#4a3a2e")                                                               # the stage
    for x0, sd in ((STG0, 1), (STG1, -1)):
        A = Art(c, 6, OLC); A.poly([(x0, -800), (x0 + sd * 360, -800), (x0 + sd * 260, 1500), (x0, 1500)], H_("#8a2a2a"), smooth=False)
    glow(c, 6600, 1000, 520, "#fff6d0", .55)
    c.set_source_rgba(1, .97, .85, .18); c.move_to(6500, -800); c.line_to(6700, -800); c.line_to(6900, 1320); c.line_to(6300, 1320); c.fill()
    R(c, 6655, 1060, 6665, 1300, "#2a2a30"); RR(c, 6640, 1020, 6680, 1080, 18, "#3a3a44", ol=OLC, lw=4)    # mic stand
def crush_kitchen(c, t):
    B.room2(c, CK0, CK1, "#f0d9e2", "#e2c3d0", "#7a6a7a")
    P.fridge(c, CK1 - 200, FY, 1.6, "#f4f4f6"); P.kitchen_unit(c, CK0 + 520, FY, 1.55, col="#8a7aa0", top="#f2ece6", width=460, hob=False, sink=True)
    for i, col in enumerate(("#ffd6a0", "#a0d8ff", "#ffb0c8")): R(c, CK1 - 280 + (i % 2) * 70, 1050 + i * 90, CK1 - 220 + (i % 2) * 70, 1120 + i * 90, col)   # photos on the fridge
    c.set_source_rgb(*H_("#e0405a")); c.arc(CK1 - 140, 1010, 18, 0, 6.3); c.arc(CK1 - 116, 1010, 18, 0, 6.3); c.fill(); c.move_to(CK1 - 158, 1016); c.line_to(CK1 - 128, 1050); c.line_to(CK1 - 98, 1016); c.fill()
    for i in range(9): c.set_source_rgb(*H_(("#ffd36a", "#ff9ec0", "#9ad8ff")[i % 3])); c.arc(CK0 + 120 + i * 110, 640 + 30 * math.sin(i), 12, 0, 6.3); c.fill()       # fairy lights
    P.picture(c, CK0 + 300, 900, 1.0, "abstract", "#8a6a8a"); P.plant(c, CK0 + 120, FY, 1.1, "#8a6a8a")
def bedroom(c, t):
    B.room2(c, BD0, BD1, "#c9d3e6", "#b3bfd6", "#6a6a7a")
    P.window(c, 8850, 990, 1.1, "day", "#5a6a8a"); P.picture(c, 9350, 850, .9, "landscape", "#4a4a5a")
    c.save(); c.translate(9150 - 640, 0); P.bed(c, 640, FY + 20, 1.9, "#4a5872", "#e6e2da", "#6a8fbf", "#5a4030", made=False); c.restore()
def lab(c, t):
    B.room2(c, LB0, LB1, "#e3ecec", "#cfdcdc", "#7a8a8a")
    R(c, 10050, 820, 10550, 1180, "#1f2a33"); ctxt(c, "SLEEP LAB", 10300, 900, 46, "#7fe0c0")
    for i in range(30):
        x = 10080 + i * 15; y = 1060 + 30 * math.sin(i * .9 + t * 4) * (.3 if i % 7 else 1); c.set_source_rgb(.5, .95, .75); c.rectangle(x, y, 6, 6); c.fill()
    ltxt(c, "SNEEZES: 0", 10090, 1150, 40, "#ffcf6a")
    R(c, 9800, 1520, 10700, 1560, "#d9dde0"); R(c, 9830, 1560, 10670, FY, "#a9b4b8")
def door_set(c, t):
    R(c, DR0, CEIL - 60, 11150, FY, "#c9b08a"); P.door(c, 11050, FY, 2.0, "#6a4a36", "open" if t > 32.5 else "closed", inside="#f6e7b0")
    P.road(c, 11150, DR1, FY, 1.0); P.tree(c, 11800, FY, 2.2, "round", "#6fa35a")
    c.set_source_rgba(1, .93, .5, .35); c.move_to(11300, FY - 40); c.line_to(12300, FY - 40); c.line_to(12300, FY + 60); c.line_to(11300, FY + 60); c.fill()
    if 34.9 < t < 37.3:                                                                                   # the sunbeam (behind you)
        c.set_source_rgba(1, .95, .6, .3); c.move_to(12300, -400); c.line_to(12600, -200); c.line_to(11420, 1300); c.line_to(11300, 1180); c.fill()
    glow(c, 12000, 400, 700, "#fff6c0", .7); c.set_source_rgb(1, .93, .55); c.arc(12000, 400, 120, 0, 6.3); c.fill()
def world(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    def vis(a, b): return hi > a - 200 and lo < b + 200
    sky(c, v, t)
    if vis(KI0, KI1): kitchen(c, KI0, KI1)
    if vis(PG0, PG1): penguins_set(c, t)
    if vis(RF0, RF1): roof_set(c, t)
    if vis(CL0, CL1): classroom(c, t)
    if vis(CK0, CK1): crush_kitchen(c, t)
    if vis(BD0, BD1): bedroom(c, t)
    if vis(LB0, LB1): lab(c, t)
    if vis(DR0, DR1): door_set(c, t)
    outdoor = (PG0 - 300 < v.x < RF1 + 100) or (STG0 - 200 < v.x < STG1 + 200) or v.x > DR0 - 100
    if not outdoor:
        for xw in (KI1, CL0, CL1, CK0, CK1, BD1, LB1):
            if vis(xw, xw): R(c, xw - 28, CEIL - 60, xw + 28, FY + 20, "#e9e1d3")
    if STG0 - 200 < v.x < STG1 + 200: stage_set(c, t)

# ------------------------------------------------ people
def LIGHT_(v): return dict(x=v.x - 300, shade=.2, rim=(1, .9, .72), rim_a=.38, rim_w=4)
def you_fx(c, x, fy, sc, t, ts, kind="man"):
    """nose tickle before a sneeze at ts, ACHOO burst at ts."""
    hx, hy = T.head_top(kind, x, fy, sc)
    if ts - 1.0 < t < ts: tickle(c, x + 30 * sc, hy + 260 * sc, t)
    if ts <= t < ts + .5: achoo(c, x + 40, hy + 120 * sc, cl((t - ts) / .2) * (1 - cl((t - ts - .35) / .15)), 100)
def people(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    acting.LIGHT = LIGHT_(v)
    def vis(a, b): return hi > a - 300 and lo < b + 300
    if vis(KI0, KI1) and (t < 5.6 or t > 39.55):
        hook = t < 3.0 or t > 39.55
        if not hook: act(c, "mom", MOM, 950, 1800, 1.0, t, "shocked" if t > 5.2 else "happy", POSE["CHEEKS"] if t > 5.2 else HOLD, 2, face="left")
        pose = POSE["ACHOO_ARMS"] if hook else (POSE["SNEEZE"] if 4.6 < t else HOLD)
        sh = 4 * math.sin(t * 36) if hook else 0
        sact(c, "man", PJ, 640 + sh, 1800, 1.0, t, "shocked" if hook else ("unsure" if t < 5.2 else "tired"), pose, 1, drop=210, clip=1530)
        R(c, 300, 1520, 1000, 1560, "#9a6a45"); R(c, 340, 1560, 960, 1610, "#7a4e34"); R(c, 360, 1610, 390, FY, "#7a4e34"); R(c, 910, 1610, 940, FY, "#7a4e34")
        A = Art(c, 5, OLC); A.shape(lambda q: (q.move_to(560, 1460), q.curve_to(570, 1530, 710, 1530, 720, 1460), q.close_path()), H_("#f2f2ee"))   # cereal bowl
        for i in range(6): c.set_source_rgb(*H_("#e0a040")); c.arc(590 + i * 22, 1466 - (i % 2) * 6, 9, 0, 6.3); c.fill()
        if not hook: you_fx(c, 640, 2010, 1.0, t, 5.2)
        if 5.2 < t < 5.6:
            for i in range(8): u = (t - 5.2) / .4; c.set_source_rgb(*H_("#e0a040")); c.arc(640 + (i - 4) * 50 * u * 3, 1460 - 300 * u + 400 * u * u + i * 6, 10, 0, 6.3); c.fill()
        if hook: hook_right(c, t, lambda: act(c, "man", PJ, 640 + sh, 2010, 1.0, t, "shocked", POSE["ACHOO_ARMS"], 1, shadow_w=False))
    if vis(PG0, PG1) and 5.5 < t < 9.7:
        for i, (px, s_, lk) in enumerate(((1750, .9, 1), (1980, 1.0, 1), (2620, 1.0, -1), (2860, .9, -1), (2140, .8, 1), (3080, .85, -1))):
            penguin(c, px, 1800 + (i % 2) * 40, s_, t, lk if t > 6.3 else 0, flap=9.5 < t)
        ex = "shocked" if t < 7.85 else ("scared" if t < 9.0 else "tired")
        act(c, "man", PJ, 2320, 1840, 1.0, t, ex, POSE["CROSS_LOW"] if 7.85 < t < 9.1 else (POSE["SNEEZE"] if t > 9.1 else HOLD), 1, bounce=8 if 7.85 < t < 9.1 else 0)
        if t < 7.85: R(c, 2380, 1440, 2460, 1480, "#f2f2ee")                                              # the cereal bowl, still in hand
        you_fx(c, 2320, 1840, 1.0, t, 9.3)
        if 8.2 < t < 9.2: tag(c, 2320, 1250, "PAJAMAS", cl((t - 8.2) / .25), 46, "#ffffff")
    if vis(RF0, RF1) and 9.6 < t < 12.3:
        act(c, "man", PJ, 3950, 820, .8, t, "scared", POSE["HANDS_UP"] if t > 11.3 else POSE["NERVOUS"], 1, bounce=6)
    if vis(CL0, CL1) and 11.8 < t < 16.0:
        act(c, "mom", TEACH, 4650, 1800, 1.0, t, "unsure" if t < 15.5 else "shocked", POSE["HIPS"], 21, face="right")
        sact(c, "man", ST1, 4750, 1800, 1.0, t, "idle" if t < 15.5 else "shocked", POSE["IDLE"], 22, drop=260)
        pose = POSE["PINCH"] if 14.4 < t < 15.5 else (POSE["SNEEZE"] if t >= 15.5 else HOLD)
        sact(c, "man", PJ, 5180, 1800, 1.0, t, ("unsure" if t < 14.4 else "tired") if t < 15.5 else "shocked", pose, 1)
        sact(c, "mom", ST3, 5520, 1800, 1.0, t, "idle" if t < 15.5 else "shocked", POSE["IDLE"], 23, drop=260)
        class_desks(c, t); you_fx(c, 5180, 2010, 1.0, t, 15.55)
        if 14.2 < t < 15.6:
            c.set_source_rgba(.55, .8, 1, .9); hx, hy = T.head_top("man", 5180, 2010, 1.0); c.arc(5240, hy + 200 + 20 * ((t * 2) % 1), 12, 0, 6.3); c.fill()
    if vis(STG0, STG1) and 15.8 < t < 20.0:
        act(c, "man", PJ, 6560, 1300, 1.0, t, "shocked" if t < 19.4 else "tired", POSE["CHEEKS"] if t < 19.3 else POSE["SNEEZE"], 1)
        you_fx(c, 6560, 1300, 1.0, t, 19.55)

    if vis(CK0, CK1) and 19.8 < t < 22.1:
        act(c, "mom", CRUSH, 8250, 1800, 1.0, t, "shocked", POSE["CHEEKS"] if t > 20.6 else HOLD, 24, face="left")
        if t < 20.6: R(c, 8290, 1380, 8360, 1500, "#f2f2ee")                                                 # milk
        act(c, "man", PJ, 7820, 1800, 1.0, t, "shocked" if t < 20.9 else "unsure", POSE["CHEEKS"] if t > 20.6 else POSE["IDLE"], 1, face="right")
        if t > 20.7: blush(c, 7820, T.head_top("man", 7820, 1800, 1.0)[1] + 125, cl((t - 20.7) / .3))
    if vis(BD0, BD1) and 21.9 < t < 28.6:
        if t < 26.0:
            act(c, "man", PJ, 9150, 1800, 1.0, t, "shocked" if t > 22.6 else "unsure", HOLD if t < 22.6 else POSE["ONE_UP"], 1); held_phone(c, t, "man", PJ, 9150, 1800, HOLD) if t < 22.6 else None
            if t > 22.5: glow(c, 9230, 1000, 90, "#fff2a0", .8 * cl((t - 22.5) / .2)); c.set_source_rgb(1, .9, .4); c.arc(9230, 1000, 34, 0, 6.3); c.fill()
        else:
            sact(c, "man", PJ, 9150, 1800, 1.0, t, "happy", POSE["CHEER"] if t > 27.2 else POSE["IDLE"], 1, drop=300, clip=1600, jump=(26.0, 60) if t < 26.6 else None)
            A = Art(c, 6, OLC); A.shape(lambda q: (q.move_to(8650, 1580), q.curve_to(8900, 1540, 9400, 1540, 9640, 1580), q.line_to(9660, 1700), q.line_to(8630, 1700), q.close_path()), H_("#6a8fbf"))
            k = cl((t - 26.8) / .4)
            if k > 0: glow(c, 9150, 1450, 520, "#a8e6ff", .45 * k); tag(c, 9150, 980, "SAFE ZONE", k, 56, "#7fe0c0")
    if vis(LB0, LB1) and 22.9 < t < 26.4:
        act(c, "man", SCI1, 9830, 1800, 1.0, t, "smug", POSE["POINT_R"], 31, face="right")
        act(c, "mom", SCI2, 10770, 1800, 1.0, t, "happy", HOLD, 32, face="left")
        R(c, 9960, 1470, 10640, 1520, "#e9eef2")
        c.save(); c.translate(9900, 1480); c.rotate(math.pi / 2); B.person(c, "man", ST2, 0, 0, .78, "sleep", "front", None); c.restore()
        c.set_source_rgb(*H_("#5a6a8a")); c.set_line_width(4)
        for j in range(3): c.new_path(); c.move_to(10470, 1400 + j * 20); c.curve_to(10480, 1250, 10420, 1200, 10380 + j * 30, 1180); c.stroke()
        for j in range(3): ltxt(c, "z", 10480 + 30 * j, 1290 - 40 * j - 20 * ((t + j * .3) % 1), 40 + 8 * j, "#5a6a8a")
    if vis(DR0, DR1) and 28.3 < t < 39.7:
        if t < 32.1:
            for i, st in enumerate(WALK):
                u = cl((t - 28.5 - .45 * i) / 1.4); x = lerp(11000, 11320 + i * 270, ease(u))
                if u <= 0: continue
                snz = i == 2 and t > 30.6
                act(c, "mom" if i in (0, 3) else "man", st, x, 1800, .85, t, "tired" if snz else "happy", (POSE["WALK_A"] if int(t * 4 + i) % 2 else POSE["WALK_B"]) if u < 1 else (POSE["SHRUG"] if snz else POSE["IDLE"]), 50 + i, bounce=12 if u < 1 else 0, face="right" if u < 1 else None, jump=(30.7, 50) if snz and t < 31.3 else None)
                if snz: achoo(c, x, 820, cl((t - 30.7) / .2) * (1 - cl((t - 31.4) / .2)), 92); glow(c, x, 1300, 260, "#fff2a0", .35)
            if t > 29.6 and not (30.6 < t < 31.4): tag(c, 11705, 860, "1 IN 4", cl((t - 29.7) / .3), 80, AMBER)
        else:
            ex = "unsure" if t < 33.3 else ("sad" if t < 34.9 else ("tired" if t < 37.3 else "scared"))
            pose = POSE["NERVOUS"] if t < 34.9 else (POSE["SHRUG"] if t < 37.3 else POSE["IDLE"])
            sh = 3 * math.sin(t * 40) if t > 37.4 else 0
            act(c, "man", PJ, 11250 + sh, 1800, 1.0, t, ex, pose, 1, jump=(33.2, 40) if 33.2 < t < 33.8 else None)
            if 32.1 < t < 33.3: tickle(c, 11290, 1180, t)
            hx, hy = T.head_top("man", 11250, 1800, 1.0)
            if 34.9 < t < 37.3: tickle(c, 11290, hy + 140, t)
            if t > 37.4:
                k = cl((t - 37.4) / 1.2); blush(c, 11250, hy + 125, k)
                A = Art(c, 6, OLC); sk = PJ["skin"]; A.limb([(11330, hy + 420), (11300, hy + 260), (11262, hy + 128)], 34, PJ["top"])
                A.ell(11262, hy + 122, 30, 26, sk)
            if 33.4 < t < 34.9: B_stamp(c, 11420, 860, "NEVER", t - 33.5)
            if t >= 39.15: achoo(c, 11300, 820, cl((t - 39.15) / .2), 100)
def B_stamp(c, x, y, txt, u): T.stamp(c, x, y, txt, u)
SPLIT = 640
def hook_right(c, t, hero_fn):
    """Right half: a deep-blue ice colony with big penguins; the right half of you is already standing in it."""
    c.save(); c.rectangle(SPLIT, -3000, 3000, 7000); c.clip()
    grad(c, SPLIT, 700, 1400, 1500, "#2f5f9a", "#8fbde4")
    A = Art(c, 6, OLC); A.poly([(SPLIT - 50, 1500), (820, 1050), (1050, 1500)], H_("#d6e6f3"), smooth=False); A.poly([(760, 1180), (820, 1050), (880, 1180)], (1, 1, 1), smooth=False)
    c.set_source_rgb(*H_("#e6f1fa")); c.rectangle(SPLIT, 1500, 900, 3000); c.fill()
    for i, (px, s_) in enumerate(((735, .85), (870, .95))): penguin(c, px + 8 * math.sin(t * 3 + i), 1990 + i * 40, s_, t, -1, flap=True)
    for i in range(36): c.set_source_rgba(1, 1, 1, .95); c.arc(SPLIT + (i * 37 + t * 20) % 300, 780 + (i * 53 + t * 140) % 1000, 5 + (i % 2) * 2, 0, 6.3); c.fill()
    hero_fn(); c.restore()
    c.set_source_rgb(1, 1, 1); c.rectangle(SPLIT - 3, 600, 6, 1400); c.fill()                            # hard seam
    for i in range(22): c.set_source_rgba(1, 1, .75, .55 + .45 * math.sin(t * 9 + i)); c.arc(SPLIT + 10 * math.sin(i * 2.1), 760 + i * 46, 6 + (i % 3) * 3, 0, 6.3); c.fill()
    c.save(); c.translate(745, 1600); c.rotate(-.1); outline_text(c, "ACHOO!", 0, 0, 46, AMBER, 8); c.restore()
def S_world(c, lt):
    v = CAM(lt); world(c, lt, v); people(c, lt, v)
    if PG0 - 300 < v.x < PG1 + 300: snow(c, v, lt)

# ------------------------------------------------ UI: sneeze puffs, comment card
def puffs(c, t):
    for tp in PUFFS:
        u = (t - (tp - .35)) / .75
        if 0 < u < 1:
            k = math.sin(u * math.pi); r = 1400 * k
            cloud(c, 540, 980, r * .6, (1, 1, 1), min(1, k * 1.6))
            for j in range(8):
                a = j * .785 + u * 3; cloud(c, 540 + r * .7 * math.cos(a), 980 + r * .9 * math.sin(a), r * .35, (.96, .97, 1), min(1, k * 1.5))
def comment_card(c, t):
    k = cl((t - 36.7) / .3) * (1 - cl((t - 37.35) / .1))
    if k <= 0: return
    q = back(min(1, k / .4)) * .92; c.save(); c.translate(540, 520); c.scale(q, q)
    rr(c, -430, -90, 430, 90, 50); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    c.translate(-50, 0); c.set_source_rgb(*H_("#4f8ef7")); rr(c, -340, -50, -240, 40, 22); c.fill(); c.move_to(-320, 40); c.line_to(-320, 70); c.line_to(-290, 40); c.fill()
    for dx in (-315, -290, -265): c.set_source_rgb(1, 1, 1); c.arc(dx, -5, 8, 0, 6.3); c.fill()
    ltxt(c, "SUN SNEEZER? YES / NO", -215, 22, 48, "#1e2430"); c.restore()
def U_world(c, t):
    if 17.6 < t < 19.45: tag(c, 540, 330, "10,000 PEOPLE", cl((t - 17.65) / .3), 80, AMBER)
    puffs(c, t)
def title(c):
    rr(c, 30, 200, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, "EVERY TIME YOU SNEEZE,", 540, 312, 70, "#ffffff", 12); outline_text(c, "YOU TELEPORT", 540, 420, 84, AMBER, 14)

PHRASES = ["Every time you sneeze,", "you teleport", "somewhere random.", "The first one happens", "at breakfast.", "One sneeze...", "and you're standing", "in a penguin colony.",
           "In your pajamas.", "Another sneeze...", "and you're back home.", "On the roof.", "Then, in the middle", "of a math test,", "your nose starts to tickle.", "Sneeze.",
           "You're on a stage,", "with ten thousand", "people staring.", "Sneeze.", "Your crush's kitchen.", "Then you learn", "something weird.", "Scientists think", "you can't sneeze",
           "in your sleep.", "So your bed...", "is the only safe place.", "And about one in four", "people sneeze", "when they step", "into bright sunlight.", "If that's you...",
           "you can never", "go outside again.", "So, do you sneeze", "in sunlight?", "Comment it.", "And whatever you do,", "hold it in...", "because"]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = T._n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t): return karaoke(c, t, WORDS, CAP, END, y=1420, maxw=720)

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); jump = any(abs(t - tp) < .05 for tp in PUFFS)
        sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z; dz = abs(b.z - a.z) / max(.4, b.z)
        if not jump:
            if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
            if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
            if dz > .03: k = int(min(31, dz * 160)) | 1; img = cv2.GaussianBlur(img, (k, k), 0)
    img = T.cinematic(np.ascontiguousarray(img), .2)
    if t < END - .35:
        for TT in (5.2, 9.3, 15.55, 19.55, 39.15): img = punch(img, t, TT)
    img = np.ascontiguousarray(img)
    if t < END - .35 and t >= TITLE_UNTIL:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s); comment_card(c, t); caption(c, t); s.flush()
    return img

BOARD = [(0.6, "Every time you sneeze, you teleport somewhere random."), (4.0, "The first one happens at breakfast."), (5.3, "One sneeze..."), (5.55, "(sneeze cloud)"),
         (6.8, "and you're standing in a penguin colony."), (8.5, "In your pajamas."), (9.4, "Another sneeze..."), (10.4, "and you're back home."), (11.6, "On the roof."),
         (13.0, "Then, in the middle of a math test,"), (14.8, "your nose starts to tickle."), (15.6, "Sneeze."), (16.8, "You're on a stage,"), (18.8, "with ten thousand people staring."),
         (19.6, "Sneeze."), (20.9, "Your crush's kitchen."), (22.6, "Then you learn something weird."), (24.4, "Scientists think you can't sneeze in your sleep."),
         (27.2, "So your bed... is the only safe place."), (29.2, "And about one in four people..."), (31.0, "...sneeze when they step into bright sunlight."),
         (33.8, "If that's you... you can never go outside again."), (36.0, "So, do you sneeze in sunlight?"), (37.0, "Comment it."), (38.4, "And whatever you do, hold it in..."),
         (39.3, "because..."), (39.9, "(loop = frame 1)")]

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/sz.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board": B.make_board(BOARD, frame, os.environ.get("OUT", "/tmp/sboard.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "sneeze", "/home/claude/sneeze_v.mp4", only)
