"""'You Wake Up 1,000,000 Years From Now' (humans changed). Grown-up look, one continuous world, the camera flies between sets.
python3 mil.py beats | sheet t1 t2 ... | render   (ONLY=a,b to re-render a range)"""
import sys, os, math, json, colorsys
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import styles, acting
import pieces as P
from readaloud import cl, kf, MUMK
from bro import guy, text
from wardrobe import random_casual
import ctcam as CC
import side as SD
from acting import act, POSE, shadow
from depth import glow, punch
from capk import karaoke
from earth import tag
from fx import outline_text
import numpy as np, cv2

# ------------------------------------------------ grown-up switches
_AI = styles.Art.__init__
def _init(s, ctx, ol, olc): _AI(s, ctx, ol * .45, (.17, .14, .19))
styles.Art.__init__ = _init; styles.NOSE = True

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/million/words.json"))]
END = 62.6
GY = 1800

BEATS = [(0.0, "PLAZA frame 1: you, just out of a pod, future people (taller, longer limbs) staring at you; title"),
         (2.86, "PLAZA: crane up into the sky, the year counter rewinds +1,000,000 -> -1,000,000"),
         (4.0, "SAVANNA a million years ago: early humans at a fire, NO HOMO SAPIENS YET"),
         (8.38, "SAVANNA: pan right to the first Homo sapiens; timeline bar fills the last 300,000"),
         (11.6, "PLAZA: future people walking; you next to a tall future man, SAME SPECIES?"),
         (16.05, "STREET 2026: fly right over a normal street, STILL CHANGING"),
         (19.22, "1880s (sepia): ten people in a row, one forearm glows, 1 IN 10, artery x-ray"),
         (24.27, "BUS STOP today: three people, one forearm glows, TODAY: 1 IN 3"),
         (26.49, "SEA VILLAGE: Bajau stilt houses, a diver jumps in"),
         (29.61, "UNDERWATER: the diver glides down past coral; spleen x-ray +50%"),
         (35.37, "crane up out of the sea into space: Earth, +1,000,000 YEARS, on to Mars and a ship"),
         (38.6, "SHIP CABIN: astronaut floating; bone x-ray, density falls -1.5% a month"),
         (45.45, "SPACE: Mars close, gravity gauge EARTH 100% / MARS 38%"),
         (48.12, "LAB: a scientist points at a Mars-born skeleton on the screen"),
         (49.13, "MARS DOME: Mars-born people, THICKER BONES; radiation streaks, NEW SKIN?"),
         (54.89, "MARS DOME: lineup across generations, A NEW TYPE OF HUMAN"),
         (58.56, "PLAZA: the pod opens, you step out; future people stare; CAVEMAN (loop)")]

# ------------------------------------------------ helpers
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u, s=1.7): u = max(0.0, min(1.0, u)) - 1; return 1 + u * u * ((s + 1) * u + s)
def win(t, a, b, f=.25): return ease((t - a) / f) * (1 - ease((t - b) / f))
def rr(c, x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
def col(x): return H_(x) if isinstance(x, str) else x
def mix(a, b, k): a, b = col(a), col(b); return tuple(p + (q - p) * k for p, q in zip(a, b))
def fill(c, x, a=1.0): c.set_source_rgba(*col(x)[:3], a)
def poly(c, pts, cc, ol=6):
    A = Art(c, ol, OLC); A.poly(pts, col(cc), smooth=False)
def vgrad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, cc in stops: g.add_color_stop_rgb(p, *col(cc)[:3])
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
def _mute(cc, s=.6, v=.93):
    h, sa, va = colorsys.rgb_to_hsv(*col(cc)[:3]); return colorsys.hsv_to_rgb(h, sa * s, va * v)
OL_ = (.17, .14, .19)

# ------------------------------------------------ cast
def seams(ctx, A, st, cx, bt, tb, hip_y, g):          # future clothes: thin glowing seams
    ctx.set_line_width(4)
    for dx in (-30, 30):
        ctx.set_source_rgba(.55, .95, .95, .85); ctx.move_to(cx + dx, bt + 20); ctx.line_to(cx + dx * 1.25, hip_y - 6); ctx.stroke()
    ctx.set_source_rgba(.55, .95, .95, .9); ctx.arc(cx, bt + 60, 9, 0, 6.3); ctx.fill(); ctx.new_path()
def hide(ctx, A, st, cx, bt, tb, hip_y, g):           # animal-hide wrap
    pts = [(cx - 70, bt + 10), (cx + 40, bt - 4), (cx + 72, hip_y + 30), (cx + 40, hip_y + 52), (cx + 10, hip_y + 34), (cx - 20, hip_y + 56), (cx - 50, hip_y + 36), (cx - 76, hip_y + 50)]
    A.poly(pts, H_("#8a6240"), smooth=False)
    ctx.set_source_rgba(.35, .22, .12, .5)
    for (ox, oy) in ((-30, 60), (20, 120), (-10, 190), (35, 40)): ctx.arc(cx + ox, bt + oy, 9, 0, 6.3); ctx.fill()
    ctx.new_path()
def brow(ctx, A, st, hx, hy, hr):                     # heavier brow ridge (early humans)
    ctx.set_source_rgba(*mix(st["skin"], (0, 0, 0), .35)[:3], .8); ctx.set_line_width(hr * .16); ctx.set_line_cap(1)
    ctx.move_to(hx - hr * .55, hy - hr * .18); ctx.curve_to(hx - hr * .2, hy - hr * .34, hx + hr * .2, hy - hr * .34, hx + hr * .55, hy - hr * .18); ctx.stroke(); ctx.new_path()
def bowler(ctx, A, st, hx, hy, hr):
    A.ell(hx, hy - hr * .72, hr * 1.05, hr * .2, H_("#2a2522")); A.poly([(hx - hr * .62, hy - hr * .74), (hx - hr * .55, hy - hr * 1.25), (hx, hy - hr * 1.42), (hx + hr * .55, hy - hr * 1.25), (hx + hr * .62, hy - hr * .74)], H_("#2a2522"), smooth=True)
def suit(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 22, bt + 2), (cx + 22, bt + 2), (cx + 6, bt + tb * .55), (cx - 6, bt + tb * .55)], H_("#ece4d4"))
    A.poly([(cx - 6, bt + 16), (cx + 6, bt + 16), (cx + 8, bt + tb * .48), (cx, bt + tb * .55), (cx - 8, bt + tb * .48)], H_("#4a3a3a"))

def base(d, **k): d = dict(d); d.update(k); return d
YOU = guy(3, moutfit="hoodie", top=H_("#9c4a3c"), top2=H_("#e9dccb"), hair=H_("#2e2018"), hstyle="short", beard=None, stubble=False, glasses=False,
          pants=H_("#2f3b52"), shoe=H_("#e8e6e1"), skin=H_("#d9a07c"), eye=.13, hsq=1.1, arm_u=150, arm_f=128)
def future(d, a, b, **k): return base(fut(d, a, b), over_torso=seams, eye=.22, hsq=1.3, head=100, leg=530, torso=300, limb=33, arm_u=200, arm_f=184, **k)
FUTH = 530 + 300 + 2 * 100 * 1.3                     # a future adult's height at sc 1 (you are 852)
FM = future(guy(62, moutfit="jumper", hstyle="buzz", beard=None, stubble=False, glasses=False), "#d4dae6", "#5fd0c4", skin=H_("#b98060"), hair=H_("#2a211c"))
FW = future(base(MUMK, whair="pixie", woutfit="jumper", necklace=False, glasses=False), "#e2dcec", "#9f8be0", skin=H_("#e0b090"), hair=H_("#c9b8a8"))
FW.update(head=94, leg=520, torso=280, limb=29, arm_u=188, arm_f=172, hsq=1.28, eye=.22)
FW2.update(head=94, leg=520, torso=280, limb=29, arm_u=188, arm_f=172) if "FW2" in dir() else None
FK = base(fut(random_casual("kid", 41, V_K), "#cfe3e8", "#5fd0c4"), over_torso=seams, skin=H_("#8d5a3e"), hair=H_("#1c1410"), eye=.21)
def FUTL(x): return dict(x=x, shade=.14, rim=(.6, 1, .97), rim_a=.55, rim_w=6)
FM2 = future(guy(77, moutfit="jumper", hstyle="slick", beard=None, stubble=False, glasses=False), "#c9d0de", "#e0a96a", skin=H_("#7a5038"), hair=H_("#151010"))
FW2 = future(base(MUMK, whair="long", woutfit="jumper", necklace=False, glasses=False), "#d8e0ea", "#5fd0c4", skin=H_("#a8714f"), hair=H_("#3a2418"))
FW2.update(head=94, leg=520, torso=280, limb=29, arm_u=188, arm_f=172, hsq=1.28, eye=.22)
def early(seed, skin, hair, ridge=True, beard="full", **k):
    d = guy(seed, moutfit="tee", top=H_("#7a5236"), top2=H_("#7a5236"), pants=H_("#5e4029"), shoe=H_(skin), sole=mix(skin, (0, 0, 0), .3), skin=H_(skin), hair=H_(hair),
            hstyle="short", beard=beard, stubble=False, glasses=False, over_torso=hide, eye=.13, hsq=1.08, arm_u=152, arm_f=134, **k)
    if ridge: d["over_head"] = brow
    return d
ER1, ER2, ER3 = early(81, "#5e3d28", "#1e1612"), early(82, "#6e4a32", "#2a1c14", beard="short"), early(83, "#4e3322", "#181010")
SAP1, SAP2 = early(91, "#7a4e32", "#1a1210", ridge=False, beard="short"), early(92, "#8a5a3a", "#221812", ridge=False, beard=None)
SAPW = base(MUMK, woutfit="dress", top=H_("#8a6240"), top2=H_("#8a6240"), whair="long", hair=H_("#1a1210"), skin=H_("#6a442c"), shoe=H_("#6a442c"), sole=H_("#4a2e1e"), necklace=False, glasses=False, eye=.14, hsq=1.08)
def old_m(seed, skin, hat=True):
    d = guy(seed, moutfit="jacket", top=H_("#3a332e"), top2=H_("#ece4d4"), pants=H_("#2e2a28"), shoe=H_("#1e1a18"), sole=H_("#141210"), skin=H_(skin), hstyle="slick",
            beard=["tache", "full", None][seed % 3], stubble=False, glasses=False, over_torso=suit, eye=.13, hsq=1.08, arm_u=150, arm_f=130)
    if hat: d["over_head"] = bowler
    return d
def old_w(seed, skin, top):
    return base(random_casual("mom", seed, MUMK), woutfit="dress", top=H_(top), top2=H_("#ece4d4"), whair="bun", skin=H_(skin), necklace=True, glasses=False, eye=.14, hsq=1.08)
OLD = [old_m(1, "#e2b08e"), old_w(2, "#d9a07c", "#5a3f4a"), old_m(3, "#c99a78", False), old_w(4, "#e8bc98", "#3e4a5a"), old_m(5, "#b98060"),
       old_m(6, "#e2b08e", False), old_w(7, "#d9a07c", "#6a5040"), old_m(8, "#cfa080"), old_w(9, "#e0b090", "#4a3a4e"), old_m(10, "#d8a888")]
GLOW_I = 6                                                             # the one with the extra artery (1 in 10)
NOW3 = [guy(23, moutfit="tee", top=H_("#5a7a4a"), skin=H_("#e2b08e"), beard=None, stubble=True, glasses=True, arm_u=150, arm_f=130),
        guy(21, moutfit="jacket", top=H_("#3e5a7a"), skin=H_("#c68863"), beard=None, stubble=False, glasses=False),
        base(random_casual("mom", 22, MUMK), woutfit="jacket", top=H_("#c9784a"), skin=H_("#8d5a3e"), glasses=False)]
BAJAU = guy(31, moutfit="tee", top=H_("#c9b07a"), top2=H_("#c9b07a"), pants=H_("#2c3440"), skin=H_("#9a6a48"), hair=H_("#141010"), hstyle="short", beard=None, stubble=False,
            glasses=False, shoe=H_("#9a6a48"), sole=H_("#7a5038"), eye=.13, hsq=1.08, arm_u=150, arm_f=130)
BAJAU2 = base(random_casual("mom", 33, MUMK), woutfit="tee", top=H_("#c45a4a"), skin=H_("#a8714f"), hair=H_("#141010"), whair="bun", glasses=False, necklace=False)
ASTRO = guy(40, moutfit="tee", top=H_("#22305a"), top2=H_("#22305a"), pants=H_("#3a4048"), shoe=H_("#e8e8ec"), sole=H_("#9a9aa2"), skin=H_("#e6b894"), hair=H_("#4a3424"),
            hstyle="short", beard=None, stubble=True, glasses=False, eye=.13, hsq=1.08, arm_u=150, arm_f=130)
from wardrobe import dress_as
SCI = dress_as(guy(44, skin=H_("#c68863"), hair=H_("#2a2422"), hstyle="short", beard="tache", glasses=True), "doctor", "man"); SCI.update(eye=.13, hsq=1.08, arm_u=150, arm_f=130)
SCI2 = dress_as(base(random_casual("mom", 45, MUMK), skin=H_("#e2b08e"), whair="ponytail", glasses=False), "doctor", "mom")
def colony(ctx, A, st, cx, bt, tb, hip_y, g):
    ctx.set_source_rgba(.2, .14, .12, .6); ctx.set_line_width(4); ctx.move_to(cx, bt + 10); ctx.line_to(cx, hip_y - 10); ctx.stroke()
    A.poly([(cx + 22, bt + 50), (cx + 66, bt + 50), (cx + 66, bt + 86), (cx + 22, bt + 86)], H_("#e9dccb"))
    ctx.set_source_rgb(.75, .3, .18); ctx.arc(cx + 44, bt + 68, 10, 0, 6.3); ctx.fill()
    A.poly([(cx - 70, hip_y - 30), (cx + 70, hip_y - 30), (cx + 72, hip_y - 6), (cx - 72, hip_y - 6)], H_("#3a3236")); ctx.new_path()
def marsish(seed, skin, top, kind="man"):
    d = (guy(seed, moutfit="jumper", hstyle="short", beard=None, stubble=False, glasses=False) if kind == "man" else base(random_casual("mom", seed, MUMK), woutfit="jumper", whair="bun", glasses=False, necklace=False))
    return base(d, top=H_(top), top2=H_(top), pants=H_("#4a4a52"), shoe=H_("#3a2a24"), sole=H_("#1a1410"), skin=H_(skin), eye=.14, hsq=1.1, arm_u=150, arm_f=132, over_torso=colony)
MA = [marsish(51, "#b98060", "#c4622e"), marsish(52, "#8d5a3e", "#b0563a", "mom"), marsish(53, "#d9a07c", "#a8482e"), marsish(54, "#6e4a32", "#c4703a", "mom")]
POSE["STIFF"] = dict(L=(6, 3, False), R=(6, 3, False))
POSE["POCKET"] = dict(L=(10, -80, True), R=(10, -80, True))
POSE["POINT_R2"] = dict(L=(20, 10, False), R=(70, 100, False))
POSE["CROSS_LOW"] = dict(L=(5, -120, True), R=(5, -120, True))
POSE["FLOAT"] = dict(L=(60, 40, False), R=(70, 55, False))
POSE["FLOAT2"] = dict(L=(95, 120, False), R=(40, 20, False))
POSE["FLOAT3"] = dict(L=(30, 60, True), R=(100, 140, False))
POSE["POINT_UP"] = dict(L=(20, 10, False), R=(140, 172, False))
POSE["DIVE"] = dict(L=(168, 176, False), R=(168, 176, False))
POSE["STROKE"] = dict(L=(115, 150, False), R=(115, 150, False))

# ------------------------------------------------ world layout
YX, YFY = 1040, 1800                 # you, in front of the pod
PX = 22000                           # the POV set reuses the plaza's background, moved here
F1 = (23040, 1150, 1.0)
SAV0, SAV1 = -5400, -900             # savanna (1,000,000 years ago)
ST0, ST1 = 2700, 4800                # street 2026
OLD0, OLD1 = 5000, 7000              # 1880s street
BUS0, BUS1 = 7200, 8100              # bus stop today
SEA0, SEA1 = 8400, 11200; SEAY = 1560; BED = 3300
EARTH = (10450, -5200, 760); MARS = (12900, -6450, 430); SHIP = (12520, -6260)
CAB0, CAB1 = 15000, 16500            # ship cabin
LAB0, LAB1 = 17000, 18500            # lab
DOM0, DOM1 = 19000, 22000            # Mars dome

def diver_pose(t):
    if t < 29.2: u = (t - 28.4) / .8; return 8960 + 460 * u, 1110 - 300 * u + 1190 * u * u, 2.02 * ease(u * 1.15)
    u = (t - 29.2) / 6.2; return 9420 + 900 * u, 2000 + 750 * ease(u) + 40 * math.sin(t * 1.5), math.pi / 2 + .45 - .3 * ease(u)
def divercam(t):
    x, y, a = diver_pose(t); hx, hy = x + 190 * math.sin(a), y - 190 * math.cos(a)
    cu = win(t, 29.75, 31.35, .3)                                                                    # close on his face, then pull back for the card
    z = 1.05 + .65 * cu + .05 * ease((t - 33.6) / .4); off = 170 if 31.3 < t < 33.8 else 40
    return x + (hx - x) * cu, (y - off / z) + (hy - (y - off / z)) * cu, z
CAMK = [(0, *F1), (2.75, 23050, 1085, 1.16),
        (3.0, 23040, 880, 1.0), (3.98, 23040, -700, .9),                                        # look up into the sky (counter rewinds)
        (4.0, -3750, -500, .9), (5.05, -3800, 1180, 1.02), (8.25, -3780, 1215, 1.14),           # CUT: savanna sky, crane down to the fire
        (8.45, -3700, 1200, 1.06), (10.0, -2150, 1180, 1.02), (11.5, -2130, 1210, 1.14),         # pan to the first Homo sapiens
        (11.6, 1520, 1200, .86), (13.6, 1360, 1200, .92),                                       # CUT: plaza, future people walking
        (13.9, 1215, 1090, 1.08), (15.9, 1225, 1080, 1.16),                                     # you vs a future man
        (16.05, 1350, 1150, 1.06), (17.3, 3680, 1240, 1.0), (18.95, 3720, 1240, 1.04),          # fly right over today's street
        (19.85, 6036, 1250, .87), (21.75, 6036, 1260, .875), (24.15, 6036, 1170, .9),              # 1880s group photo
        (24.95, 7750, 1250, 1.0), (26.3, 7752, 1240, 1.02),                                      # bus stop today
        (27.1, 8950, 1180, .86), (28.3, 9000, 1180, .94), (28.65, 9150, 1360, 1.0),             # sea village, the jump
        (29.6, *divercam(29.6)), (35.3, *divercam(35.3)),                                        # underwater (the camera follows the diver)
        (36.05, 10300, -300, .8), (36.6, EARTH[0], EARTH[1] + 40, .86), (37.35, EARTH[0] + 100, EARTH[1], .92),       # crane up to space: Earth
        (37.9, 12550, -6200, 1.0), (38.55, SHIP[0] + 40, SHIP[1] - 10, 2.6),                   # on to Mars, push into the ship window
        (38.6, 15700, 1060, 1.0), (40.45, 15700, 1070, 1.1), (45.4, 15720, 1060, 1.22),         # CUT: cabin
        (45.45, 12700, -6420, .8), (47.95, 12760, -6450, .97),                                 # CUT: space by Mars, gravity gauge
        (48.12, 17760, 1260, 1.0), (48.75, 17800, 1235, 1.07), (49.08, 17960, 1120, 1.8),         # CUT: lab, push into the screen
        (49.13, 20120, 1000, .82), (50.0, 20120, 1060, 1.0), (52.35, 20120, 1060, 1.04), (54.8, 20140, 1100, 1.06),   # CUT: Mars dome
        (55.2, 20975, 1120, .77), (58.4, 20978, 1110, .79),                                     # the lineup
        (58.56, 23050, 1130, 1.03), (61.9, *F1), (END, *F1)]                                    # CUT: inside the pod again
JUMPS = (4.0, 11.6, 38.6, 45.45, 48.12, 49.13, 58.56)
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        if 29.6 < t < 35.3:
            b = ease((t - 29.6) / .35); dx, dy, dz = divercam(t); x, y, z = x + (dx - x) * b, y + (dy - y) * b, z + (dz - z) * b
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.55, z), 0)
CAM = Cam()
def vbox(v): return v.x - 560 / v.z, v.x + 560 / v.z, v.y - 990 / v.z, v.y + 990 / v.z

# ------------------------------------------------ PLAZA (the future)
rng = np.random.default_rng(7)
TOWERS = [(x, rng.uniform(200, 900), rng.uniform(90, 200), rng.integers(0, 3)) for x in range(-700, 3200, 150)]
def plaza(c, t, v, x0, x1):
    vgrad(c, x0, -2600, x1, GY, [(0, "#3d6fa8"), (.6, "#8fc4d8"), (1, "#e4efe8")])
    glow(c, 1700, 300, 900, "#fff4d6", .35)
    for i, (x, top, w, k) in enumerate(TOWERS):                                              # far towers: tall, slim, with green terraces
        if x + w < x0 or x - w > x1: continue
        cc = mix(["#9fb8c8", "#b7c9d4", "#8aa6b8"][k], "#dfeaf0", .35)
        c.set_source_rgb(*cc); rr(c, x - w / 2, top, x + w / 2, GY, 40); c.fill()
        for yy in np.arange(top + 120, GY - 200, 170):
            c.set_source_rgba(.42, .62, .45, .55); rr(c, x - w / 2 - 10, yy, x + w / 2 + 10, yy + 22, 10); c.fill()
        c.set_source_rgba(1, 1, 1, .25); c.rectangle(x - w / 2 + 12, top + 40, 10, GY - top - 80); c.fill()
    c.set_source_rgba(.95, .98, 1, .5); c.set_line_width(14); c.new_path(); c.arc(1050, 1500, 1300, math.pi * 1.06, math.pi * 1.94); c.stroke()   # skybridge arc
    vgrad(c, x0, GY - 20, x1, 2900, [(0, "#dfe4e8"), (1, "#b8c0c8")])                            # plaza floor
    c.set_source_rgba(.6, .66, .72, .5); c.set_line_width(3)
    for k in range(-30, 60):
        X = k * 120.0
        if X < x0 - 800 or X > x1 + 800: continue
        c.move_to(X, GY - 20); c.line_to(1040 + (X - 1040) * 2.4, 2900); c.stroke()
    for yy in (1880, 1990, 2140, 2350, 2650): c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
    c.set_source_rgba(.45, .95, .95, .55 + .2 * math.sin(t * 2)); c.rectangle(x0, GY - 24, x1 - x0, 8); c.fill()
    bg_life(c, t)
    for px in (180, 2050):                                                                       # planters with trees
        if px < x0 - 400 or px > x1 + 400: continue
        rr(c, px - 170, GY - 130, px + 170, GY, 20); fill(c, "#e9eef2"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(4); c.stroke()
        P.tree(c, px, GY - 120, 1.15, "round", "#4f9a6a")
def bg_life(c, t):
    for i in range(3):                                                                             # a train gliding along the skybridge
        a = math.pi * 1.06 + ((t * .045 + i * .025) % 1) * math.pi * .88
        cx, cy = 1050 + 1300 * math.cos(a), 1500 + 1300 * math.sin(a)
        c.save(); c.translate(cx, cy); c.rotate(a + math.pi / 2); rr(c, -60, -22, 60, 22, 20); c.set_source_rgb(.97, .98, 1); c.fill_preserve(); c.set_source_rgba(.3, .5, .6, .8); c.set_line_width(3); c.stroke()
        c.set_source_rgba(.3, .7, .8, .9); c.rectangle(-44, -8, 88, 10); c.fill(); c.restore()
    for (x0_, sp, st, ph, kind) in ((-200, 260, FM2, 0.0, "man"), (2500, -240, FW2, .5, "woman"), (900, 200, FW, .2, "woman"), (2900, -280, FM, .7, "man")):
        x = x0_ + sp * (t % 14); fy = 1660
        c.save(); c.translate(x, fy); c.scale(.46 * (-1 if sp < 0 else 1), .46); c.translate(-x, -fy); SD.draw(c, kind, st, x, t * 1.3 + ph, "walk", "idle", fy); c.restore()
def pod(c, t, open_k=1.0, part="all"):
    x, fy = YX, YFY
    if part == "door": _door(c, t, x, fy, open_k); return
    c.set_source_rgba(0, 0, 0, .18); c.save(); c.translate(x, fy + 6); c.scale(330, 40); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    rr(c, x - 250, fy - 1180, x + 250, fy, 200); fill(c, "#eef2f6"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()
    rr(c, x - 200, fy - 1120, x + 200, fy - 40, 170); g = cairo.LinearGradient(0, fy - 1120, 0, fy); g.add_color_stop_rgb(0, .55, .82, .95); g.add_color_stop_rgb(1, .78, .92, .98); c.set_source(g); c.fill()
    c.set_source_rgba(1, 1, 1, .35)
    for k in range(9): c.arc(x - 150 + (k * 47) % 300, fy - 1000 + (k * 131) % 900, 14 + 6 * (k % 3), 0, 6.3); c.fill()       # frost
    for k, yy in enumerate((fy - 900, fy - 760, fy - 620)):
        c.set_source_rgba(.4, .95, .9, .5 + .5 * (math.sin(t * 5 + k) > 0)); c.arc(x + 225, yy, 9, 0, 6.3); c.fill()   # status lights
    if part == "back": return
    _door(c, t, x, fy, open_k)
def _door(c, t, x, fy, open_k):
    dx = 440 * open_k                                                                             # glass door slides right
    c.save(); rr(c, x - 200 + dx, fy - 1120, x + 200 + dx, fy - 40, 170); c.set_source_rgba(.85, .95, 1, .55); c.fill_preserve(); c.set_source_rgba(*OL_, .9); c.set_line_width(4); c.stroke()
    c.set_source_rgba(1, 1, 1, .55); c.set_line_width(10); c.move_to(x - 130 + dx, fy - 980); c.line_to(x - 60 + dx, fy - 1060); c.stroke(); c.restore()
def steam(c, t, x, fy, k=1.0):
    for i in range(14):
        p = ((t * .35 + i / 14) % 1); sx = x - 260 + (i * 97) % 520 + 30 * math.sin(t + i); sy = fy - 40 - 700 * p
        c.set_source_rgba(1, 1, 1, .32 * (1 - p) * k); c.arc(sx, sy, 60 + 120 * p, 0, 6.3); c.fill()
def plaza_people(c, t, v):
    acting.LIGHT = dict(x=1700, shade=.18, rim=(1, .96, .86), rim_a=.35, rim_w=5)
    walking = 11.6 <= t < 13.85
    if walking:                                                                                     # future people crossing the plaza behind
        for (x0_, sp, st, sc_, ph) in ((2350, -230, FM2, .82, 0.0), (300, 210, FW2, .8, .4), (1900, -180, FW, .78, .7)):
            x = x0_ + sp * (t - 11.6); c.save(); c.translate(x, 1720); c.scale(sc_ * (-1 if sp < 0 else 1), sc_); c.translate(-x, -1720)
            SD.draw(c, "man" if st is FM2 else "woman", st, x, (t - 11.6) * 1.2 + ph, "walk", "idle", 1720); c.restore()
    close = 13.85 <= t < 16.1
    fwx = 640; fmx = 1420 if not close else 1395
    if not walking or True:
        if False: act(c, "mom", FW, fwx, 1800, 1.0, t, "shocked" if t < 3 or t > 58 else "unsure", POSE["CHEEKS"] if 59.7 < t < 61.5 else POSE["NERVOUS"], 12, face="right", look_at=(YX, 1000))
    if not close: act(c, "mom", FW2, 1790, 1800, 1.0, t, "unsure", POSE["NERVOUS"], 14, face="left", look_at=(YX, 1050))
    if not (58.56 <= t < 59.45): you(c, t)
    acting.LIGHT = FUTL(1700)
    act(c, "man", FM, fmx, 1800, 1.0, t, "smug" if (t < 3 or t > 61.3 or close) else "unsure", POSE["CROSS_LOW"], 13, face="left", look_at=(YX, 1000))
    if close:                                                                                       # height lines
        k = ease((t - 14.0) / .4)
        for (yy, cc) in ((YFY - 852 - 18, "#ffcf6a"), (YFY - FUTH - 18, "#7ff0e8")):
            c.set_source_rgba(*col(cc)[:3], .9 * k); c.set_line_width(6); c.set_dash([22, 14]); c.move_to(900, yy); c.line_to(1560, yy); c.stroke(); c.set_dash([])
    acting.LIGHT = None
def pov(c, t, v, x0, x1):
    c.save(); c.translate(PX, 0); plaza(c, t, v, x0 - PX, x1 - PX); c.restore()
    g = cairo.LinearGradient(0, v.y - 1000, 0, v.y + 1000); g.add_color_stop_rgba(0, .02, .04, .14, .62); g.add_color_stop_rgba(1, .02, .04, .14, .3)
    c.set_source(g); c.rectangle(x0, v.y - 1100, x1 - x0, 2300); c.fill()                         # blue hour behind them: contrast
    glow(c, 23040, 1500, 900, "#ffd9a0", .16)
    acting.LIGHT = dict(x=22300, shade=.22, rim=(1, .8, .55), rim_a=.7, rim_w=7)
    act(c, "mom", FW, 22730, 2080, 1.22, t, "shocked", POSE["CHEEKS"] if (59.7 < t < 61.5 or 1.1 < t < 4) else POSE["NERVOUS"], 12, face="right", look_at=(23040, 1180), shadow_w=False)
    ang = -.1 - .08 * ease(t / 2.6) * (t < 4) - .05 * win(t, 59.6, 61.9, .5) - .015 * math.sin(t * 1.3)                            # bending down to look at you
    c.save(); c.translate(23230, 2520); c.rotate(ang); c.translate(-23230, -2520)
    act(c, "man", FM, 23230, 2520, 1.42, t, "smug" if (t < 3 or t > 61.3) else "unsure", POSE["CROSS_LOW"], 13, face="left", look_at=(23040, 1260), shadow_w=False)
    c.restore()
    act(c, "mom", FW2, 23390, 2430, 1.2, t, "unsure" if not (61.4 < t < 62.1) else "smug", POSE["NERVOUS"] if not (59.3 < t < 61.3 or 1.7 < t < 4) else POSE["CHEEKS"], 14, face="left", look_at=(23040, 1180), shadow_w=False)
    acting.LIGHT = None
FROST = [(rng.uniform(0, 1), rng.uniform(8, 30), rng.uniform(.15, .4)) for _ in range(40)]
def pod_rim(c, t, fog=0.0, door=1.0):
    """Screen space: you're inside the pod, looking out through its open front."""
    c.save(); c.identity_matrix()
    X0, Y0, X1, Y1, RD = 60, 120, 1020, 1800, 300
    if door < 1:                                                                                   # the frosted glass door, sliding open
        dx = 1100 * door; c.set_source_rgba(.86, .94, 1, .86); rr(c, X0 + dx, Y0, X1 + dx, Y1, RD); c.fill()
        c.set_source_rgba(1, 1, 1, .5)
        for i, (u, r, a) in enumerate(FROST[:40]): c.new_path(); c.arc(X0 + dx + 80 + (i * 97) % 800, Y0 + 100 + (i * 173) % 1500, r * 1.4, 0, 6.3); c.fill()
    if fog > 0: c.set_source_rgba(.95, .98, 1, .9 * fog); c.paint()
    for i in range(10):                                                                            # cold air spilling out of the pod
        p = ((t * .3 + i / 10) % 1); sx = 120 + (i * 113) % 840 + 40 * math.sin(t + i); sy = 1820 - 900 * p
        c.set_source_rgba(1, 1, 1, .13 * (1 - p)); c.new_path(); c.arc(sx, sy, 70 + 140 * p, 0, 6.3); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rr(c, X0, Y0, X1, Y1, RD); c.rectangle(0, 0, W, H)
    g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgb(0, .82, .86, .9); g.add_color_stop_rgb(.5, .97, .98, 1); g.add_color_stop_rgb(1, .8, .84, .88); c.set_source(g); c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.set_source_rgba(.4, .9, .95, .9); c.set_line_width(8); rr(c, X0, Y0, X1, Y1, RD); c.stroke()
    c.set_source_rgba(*OL_, 1); c.set_line_width(4); rr(c, X0 - 8, Y0 - 8, X1 + 8, Y1 + 8, RD + 8); c.stroke()
    for (u, r, a) in FROST:                                                                        # frost round the edge of the opening
        per = 2 * (X1 - X0) + 2 * (Y1 - Y0); d = u * per
        if d < X1 - X0: px, py = X0 + d, Y0
        elif d < (X1 - X0) + (Y1 - Y0): px, py = X1, Y0 + d - (X1 - X0)
        elif d < 2 * (X1 - X0) + (Y1 - Y0): px, py = X1 - (d - (X1 - X0) - (Y1 - Y0)), Y1
        else: px, py = X0, Y1 - (d - 2 * (X1 - X0) - (Y1 - Y0))
        c.set_source_rgba(1, 1, 1, a); c.new_path(); c.arc(px, py, r, 0, 6.3); c.fill()
    for k, yy in enumerate((700, 820, 940)):
        c.set_source_rgba(.4, .95, .9, .5 + .5 * (math.sin(t * 5 + k) > 0)); c.new_path(); c.arc(32, yy, 9, 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, .07); c.move_to(200, Y0); c.line_to(330, Y0); c.line_to(60, 900); c.line_to(60, 600); c.close_path(); c.fill()
    c.restore()
def you(c, t):
    if 58.56 <= t < 59.75:
        k = ease((t - 59.0) / .7); x = YX; fy = YFY - 30 * (1 - k)
        act(c, "man", YOU, x, fy, 1.0, t, "sleep" if t < 59.0 else "shocked", POSE["STIFF"], 2, look_at=(YX + 300, 900))
        return
    ex = "shocked"; po = POSE["CHEEKS"] if (t < 2.85 or t > 60.2) else (POSE["SHRUG"] if 13.85 < t < 16.1 else POSE["IDLE"])
    if 59.75 <= t < 60.2: po = POSE["IDLE"]
    lk = (1700, 950) if (t < 2.85 or t > 61.0) else (1330, 960)
    act(c, "man", YOU, YX, YFY, 1.0, t, ex, po, 2, look_at=lk)

# ------------------------------------------------ SAVANNA (a million years ago)
ACACIA = [(-5000, 1.3), (-4500, .9), (-3350, 1.1), (-2700, .8), (-1500, 1.25), (-1100, .95)]
def acacia(c, x, s):
    c.set_source_rgb(.24, .17, .14); c.set_line_width(26 * s); c.set_line_cap(1)
    c.move_to(x, GY - 30); c.curve_to(x + 10 * s, GY - 260 * s, x - 40 * s, GY - 420 * s, x - 20 * s, GY - 560 * s); c.stroke()
    c.set_line_width(14 * s); c.move_to(x - 5 * s, GY - 300 * s); c.line_to(x + 130 * s, GY - 520 * s); c.stroke()
    for (ox, oy, rx, ry) in ((-120, -600, 260, 60), (110, -560, 220, 52), (0, -650, 200, 50)):
        c.set_source_rgb(.27, .32, .2); c.save(); c.translate(x + ox * s, GY + oy * s); c.scale(rx * s, ry * s); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
def fire(c, t, x, fy, s=1.0):
    glow(c, x, fy - 80, 520 * s, "#ffb15a", .45 + .05 * math.sin(t * 13))
    for k in range(5):
        c.set_source_rgb(.3, .2, .14); c.set_line_width(18 * s); c.set_line_cap(1); a = -.5 + k * .25; c.move_to(x - 80 * s * math.cos(a), fy - 5); c.line_to(x + 80 * s * math.cos(a), fy - 30 * s); c.stroke()
    for k, (cc, h, w) in enumerate((("#e8562e", 190, 70), ("#f39a3a", 140, 52), ("#ffd76a", 85, 32))):
        f = 1 + .12 * math.sin(t * 17 + k * 2); c.set_source_rgb(*col(cc)); c.move_to(x - w * s, fy - 20); c.curve_to(x - w * s, fy - h * .6 * s * f, x - 8, fy - h * s * f, x + 4 * math.sin(t * 9), fy - h * 1.08 * s * f)
        c.curve_to(x + 8, fy - h * s * f, x + w * s, fy - h * .6 * s * f, x + w * s, fy - 20); c.close_path(); c.fill()
    for i in range(6):
        p = ((t * .4 + i / 6) % 1); c.set_source_rgba(.35, .3, .3, .25 * (1 - p)); c.arc(x + 30 * math.sin(t + i), fy - 220 - 520 * p, 40 + 90 * p, 0, 6.3); c.fill()
def savanna(c, t, v, x0, x1):
    vgrad(c, x0, -2600, x1, GY, [(0, "#3a2c4e"), (.45, "#a04e3e"), (.8, "#e89a52"), (1, "#f2c27a")])
    glow(c, -2900, 1500, 900, "#ffd27a", .55); c.set_source_rgb(1, .86, .55); c.arc(-2900, 1520, 120, 0, 6.3); c.fill()
    c.set_source_rgb(.42, .24, .22); c.move_to(x0, 1640)
    for X in np.arange(x0, x1 + 200, 200): c.line_to(X, 1600 + 60 * math.sin(X * .002) + 30 * math.sin(X * .007))
    c.line_to(x1, GY); c.line_to(x0, GY); c.close_path(); c.fill()
    for (x, s) in ACACIA:
        if x0 - 400 < x < x1 + 400: acacia(c, x, s)
    vgrad(c, x0, GY - 10, x1, 2900, [(0, "#8a6a3a"), (1, "#5a4428")])
    c.set_source_rgba(.62, .52, .28, .9); c.set_line_width(5)
    for X in np.arange(x0 - x0 % 37, x1, 37): h = 20 + (X * 7 % 30); c.move_to(X, GY + 6); c.line_to(X + 8, GY - h); c.stroke()
    fire(c, t, -3800, 1840, 1.0); fire(c, t, -2150, 1840, .9)
    for (x, sc_) in ((-4180, .95), (-3470, .97), (-4520, .9), (-2470, 1.0), (-1830, .98), (-1530, .95)): shadow(c, x, 1830, 120 * sc_, .3)
    def arch(c_, st, x, pose, seed, face, look, sc_=.95, lean=.13):
        c_.save(); c_.translate(x, 1830); c_.rotate(lean if face == "right" else -lean); c_.scale(1.12, .9); c_.translate(-x, -1830)
        act(c_, "man", st, x, 1830, sc_, t, "idle", pose, seed, face=face, look_at=look, shadow_w=False); c_.restore()
        sx_ = x + (70 if face == "right" else -70); c_.set_source_rgb(0, 0, 0); c_.set_line_width(14); c_.set_line_cap(1); c_.move_to(sx_, 1832); c_.line_to(sx_ + 18, 1832 - 760 * sc_); c_.stroke()   # a wooden spear
    def sil(fn, rim_dx, rim=(1, .62, .3)):
        c.push_group(); fn(c); pat = c.pop_group()
        c.save(); c.translate(rim_dx, 0); c.set_source_rgba(*rim, .95); c.mask(pat); c.restore()
        c.set_source_rgb(.13, .08, .1); c.mask(pat)
    sil(lambda c_: arch(c_, ER2, -4180, POSE["CROSS_LOW"] if t < 6.4 else POSE["NERVOUS"], 21, "right", (-3800, 1700)), 6)
    sil(lambda c_: arch(c_, ER3, -4520, POSE["STIFF"] if t < 7.4 else POSE["SHRUG"], 23, "right", (-3800, 1700), .9), 5)
    sil(lambda c_: arch(c_, ER1, -3470, POSE["SHRUG"] if t < 6.9 else POSE["POINT_L"], 22, "left", (-3800, 1700), .97), -6)
    acting.LIGHT = dict(x=-2150, shade=.32, rim=(1, .7, .4), rim_a=.6, rim_w=6)
    act(c, "man", SAP1, -2470, 1830, 1.0, t, "idle" if t < 9.6 else "happy", POSE["SHRUG"] if t > 9.4 else POSE["IDLE"], 24, face="right", look_at=(-2150, 1700), shadow_w=False)
    act(c, "mom", SAPW, -1830, 1830, .98, t, "idle", POSE["NERVOUS"] if t < 10.4 else POSE["HEART"], 25, face="left", look_at=(-2150, 1700) if t < 10.0 else (-2470, 1050), shadow_w=False)
    act(c, "man", SAP2, -1530, 1830, .95, t, "idle", POSE["CROSS_LOW"] if t < 10.2 else POSE["HIPS"], 26, face="left", look_at=(-2150, 1700), shadow_w=False)
    acting.LIGHT = None

# ------------------------------------------------ STREET 2026, 1880s, BUS STOP
def day_sky(c, x0, x1, top="#5f95cc", bot="#d8e8f0"):
    vgrad(c, x0, -2600, x1, GY, [(0, top), (.75, bot), (1, bot)])
def street(c, t, x0, x1):
    day_sky(c, x0, x1)
    for (x, kind) in ((2520, "tree"), (2650, "tree")):
        if x0 - 400 < x < x1 + 400: P.tree(c, x, GY - 20, 1.2, "round", "#3f8a5a")
    for i, x in enumerate(range(2700, 4800, 300)):                                                 # flats behind the shops
        if x + 300 < x0 or x > x1: continue
        h = 1150 + 160 * (i % 3); c.set_source_rgb(*mix(["#d8cfc0", "#c9d2d8", "#e0d4c4"][i % 3], "#ffffff", .1)); c.rectangle(x, GY - h, 300, h); c.fill()
        for wy in range(int(GY - h + 80), GY - 520, 150):
            for wx in (x + 50, x + 170): c.set_source_rgb(.55, .68, .78); c.rectangle(wx, wy, 80, 100); c.fill()
    for i, (x, nm, cc) in enumerate(((2950, "CAFE", "#3e7a6e"), (3420, "PHARMACY", "#c0504a"), (3890, "BOOKS", "#4a5a8a"), (4360, "BAKERY", "#b0783a"))):
        if x0 - 500 < x < x1 + 500: P.shop_front(c, x, GY - 20, 1.0, nm, cc)
    vgrad(c, x0, GY - 20, x1, 2900, [(0, "#c9c3b8"), (1, "#a8a298")])
    c.set_source_rgba(.5, .48, .44, .5); c.set_line_width(3)
    for X in np.arange(x0 - x0 % 160, x1, 160): c.move_to(X, GY - 20); c.line_to(X - 60, 2900); c.stroke()
    for x in (2800, 3650, 4500):
        if x0 - 200 < x < x1 + 200: P.street_light(c, x, GY - 20, 1.1)
    acting.LIGHT = dict(x=4000, shade=.16, rim=(1, .96, .86), rim_a=.3, rim_w=5)
    act(c, "man", dict(OLD[0], over_head=None, over_torso=None, top=H_("#5a5a6a"), pants=H_("#2e3440")), 4090, GY, .9, t, "idle", POSE["POCKET"] if "POCKET" in POSE else POSE["IDLE"], 27, look_at=(3700, 1300))
    for (sx, sp, st, kind, ph) in ((3105, 150, NOW3[0], "man", 0), (3605, 120, NOW3[2], "man", .6), (2700, 160, NOW3[1], "woman", .3)):
        x = sx + sp * (t - 16); c.save(); c.translate(x, GY); c.scale(.9 * (-1 if sp < 0 else 1), .9); c.translate(-x, -GY)
        SD.draw(c, kind, dict(st), x, t * 1.15 + ph, "walk", "idle", GY); c.restore()
    acting.LIGHT = None
def oldstreet(c, t, x0, x1):
    day_sky(c, x0, x1, "#8aa4b8", "#e0e2dc")
    for i, x in enumerate(range(OLD0 - 100, OLD1 + 200, 420)):                                    # brick terraces
        if x + 420 < x0 or x > x1: continue
        h = 980 + 120 * (i % 3); c.set_source_rgb(*mix("#8a5a44", "#6e4a3a", (i % 2) * .5)); c.rectangle(x, GY - h, 420, h); c.fill()
        c.set_source_rgba(.25, .16, .12, .35); c.set_line_width(2)
        for yy in range(int(GY - h), GY, 36): c.move_to(x, yy); c.line_to(x + 420, yy); c.stroke()
        for wx in (x + 70, x + 250):
            for wy in (GY - h + 140, GY - h + 470):
                c.set_source_rgb(.88, .84, .74); c.rectangle(wx - 8, wy - 8, 116, 196); c.fill(); c.set_source_rgb(.2, .22, .26); c.rectangle(wx, wy, 100, 180); c.fill()
                c.set_source_rgb(.88, .84, .74); c.rectangle(wx + 47, wy, 6, 180); c.rectangle(wx, wy + 86, 100, 6); c.fill()
        c.set_source_rgb(.3, .22, .18); c.rectangle(x + 160, GY - 330, 100, 310); c.fill()
    vgrad(c, x0, GY - 20, x1, 2900, [(0, "#8a8478"), (1, "#6a6458")])
    c.set_source_rgba(.4, .38, .34, .6)
    for yy in range(GY, 2900, 40):
        for X in np.arange(x0 - x0 % 70 + (35 if (yy // 40) % 2 else 0), x1, 70): c.arc(X, yy, 15, 0, 6.3); c.fill()
    for x in (5150, 6900):
        if x0 - 200 < x < x1 + 200:
            c.set_source_rgb(.15, .14, .14); c.rectangle(x - 10, GY - 760, 20, 740); c.fill(); rr(c, x - 45, GY - 880, x + 45, GY - 760, 10); c.fill()
            c.set_source_rgba(1, .9, .6, .8); c.rectangle(x - 32, GY - 860, 64, 86); c.fill()
    acting.LIGHT = dict(x=6500, shade=.16, rim=(1, .95, .85), rim_a=.25, rim_w=4)
    rows = [(5530 + i * 220, GY - 70, .84, OLD[5 + i], 45 + i) for i in range(5)] + [(5640 + i * 220, GY + 40, .95, OLD[i], 40 + i) for i in range(5)]
    for j, (x, fy, sc_, st, seed) in enumerate(rows):
        kind = "man" if "moutfit" in st else "mom"; me = (j == 7)
        late = t > 21.2 + (j % 4) * .3; po = (POSE["STIFF"] if j % 3 else POSE["IDLE"]) if not late else (POSE["NERVOUS"] if j % 2 else POSE["STIFF"])
        lk = (x - 118 * sc_, fy - 430 * sc_) if (me and t > 20.6) else ((GX, 1350) if late else (6036, 1500))
        act(c, kind, st, x, fy, sc_, t, ("unsure" if late else "idle") if not me else ("shocked" if 20.6 < t < 22.6 else ("unsure" if t >= 22.6 else "idle")), (POSE["ARM_OUT"] if t > 20.45 else POSE["IDLE"]) if me else po, seed,
            look_at=((x - 190 * sc_, fy - 460 * sc_) if me and t < 22.6 else ((6036, 1200) if me else lk)))
    acting.LIGHT = None
    if t > 20.45: artery_glow(c, t, GX, GY + 40, .95, 20.45, skin=col(OLD[2]["skin"])[:3])
GX = 5640 + 2 * 220                                                                                # the one in ten (front row, middle)
def artery_glow(c, t, x, fy, sc, t0, skin=(.82, .62, .48), sleeve=True):
    k = ease((t - t0) / .3); p = .5 + .5 * math.sin((t - t0) * 7)
    ex, ey = x - 142 * sc, fy - 468 * sc; wx, wy = x - 236 * sc, fy - 455 * sc
    if sleeve:                                                                                    # rolled-up sleeve: bare forearm
        c.set_line_cap(1); c.set_source_rgba(*OL_, 1); c.set_line_width(44 * sc); c.move_to(ex, ey); c.line_to(wx, wy); c.stroke()
        c.set_source_rgb(*skin); c.set_line_width(36 * sc); c.move_to(ex, ey); c.line_to(wx, wy); c.stroke()
    glow(c, (ex + wx) / 2, (ey + wy) / 2, 150 * sc, "#ff4a3a", .75 * k * (.7 + .3 * p))
    c.set_source_rgba(1, .25, .2, k); c.set_line_width(9 * sc); c.set_line_cap(1); c.move_to(ex + 6 * sc, ey + 3 * sc); c.curve_to(ex - 30 * sc, ey + 8 * sc, wx + 30 * sc, wy - 6 * sc, wx + 8 * sc, wy); c.stroke()
    ax, ay = x, fy - 852 * sc - 70 - 18 * p                                                         # arrow above their head
    c.set_source_rgba(1, .3, .25, k); c.move_to(ax - 34, ay - 60); c.line_to(ax + 34, ay - 60); c.line_to(ax + 34, ay - 20); c.line_to(ax + 60, ay - 20); c.line_to(ax, ay + 30); c.line_to(ax - 60, ay - 20); c.line_to(ax - 34, ay - 20); c.close_path(); c.fill()
POSE["ARM_OUT"] = dict(L=(15, 80, True), R=(20, 10, False))
def busstop(c, t, x0, x1):
    day_sky(c, x0, x1)
    P.tree(c, 7250, GY - 20, 1.1, "round", "#3f8a5a"); P.tree(c, 8050, GY - 20, 1.25, "round", "#4a9a62")
    vgrad(c, x0, GY - 20, x1, 2900, [(0, "#c9c3b8"), (1, "#a8a298")])
    c.set_source_rgba(.85, .92, .98, .45); c.rectangle(7330, GY - 760, 640, 740); c.fill(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.rectangle(7330, GY - 760, 640, 740); c.stroke()
    fill(c, "#3a4a5a"); c.rectangle(7300, GY - 800, 700, 50); c.fill(); fill(c, "#3a4048"); c.rectangle(8080, GY - 900, 16, 880); c.fill(); fill(c, "#2a6fd0"); c.new_path(); c.arc(8088, GY - 930, 70, 0, 6.3); c.fill(); text(c, "BUS", 8088, GY - 915, 40, (1, 1, 1))
    acting.LIGHT = dict(x=8000, shade=.16, rim=(1, .96, .86), rim_a=.3, rim_w=5)
    for i, st in enumerate(NOW3):
        x = 7560 + i * 300; kind = "man" if "moutfit" in st else "mom"
        me = i == 0; late = t > 25.1 and not me
        po = (POSE["ARM_OUT"] if t > 24.55 else POSE["IDLE"]) if me else POSE["POCKET"]
        act(c, kind, st, x, GY, .9, t, ("shocked" if me and t > 24.6 else ("unsure" if late else "idle")), po, 60 + i,
            look_at=(x - 190 * .9, GY - 460 * .9) if (me and t > 24.6) else ((7560, 1300) if late else (7750, 1500)))
    acting.LIGHT = None
    if t > 24.55: artery_glow(c, t, 7560, GY, .9, 24.55, sleeve=False)

# ------------------------------------------------ SEA VILLAGE + UNDERWATER
FISH = [(rng.uniform(SEA0, SEA1), rng.uniform(1800, 3100), rng.uniform(.6, 1.3), rng.uniform(0, 6)) for _ in range(46)]
CORAL = [(x, rng.uniform(.7, 1.4), rng.integers(0, 4)) for x in range(SEA0, SEA1, 130)]
def sea(c, t, v, x0, x1, y0, y1):
    if y0 < SEAY:
        vgrad(c, x0, -2600, x1, SEAY, [(0, "#2f78c0"), (.8, "#9fd4ea"), (1, "#d8f0f4")])
        c.set_source_rgb(.36, .56, .36); c.move_to(x0, 1380)
        for X in np.arange(x0, x1 + 200, 200): c.line_to(X, 1420 - 50 * math.sin(X * .0015))
        c.line_to(x1, SEAY); c.line_to(x0, SEAY); c.close_path(); c.fill()
    if y1 > SEAY:
        vgrad(c, x0, SEAY, x1, BED + 400, [(0, "#2aa0b8"), (.5, "#13688e"), (1, "#0a3a5a")])
        for k in range(7):                                                                         # light rays
            X = SEA0 + 400 + k * 420 + 60 * math.sin(t * .5 + k); g = cairo.LinearGradient(0, SEAY, 0, SEAY + 1500); g.add_color_stop_rgba(0, 1, 1, 1, .16); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.move_to(X - 40, SEAY); c.line_to(X + 60, SEAY); c.line_to(X + 300, SEAY + 1500); c.line_to(X + 60, SEAY + 1500); c.close_path(); c.fill()
        vgrad(c, x0, BED, x1, BED + 400, [(0, "#c8b48a"), (1, "#8a7a5a")])
        for (x, s, k) in CORAL:
            if x0 - 200 < x < x1 + 200: coral(c, x, BED + 10, s, k, t)
        for (fx, fy, s, ph) in FISH:
            X = fx + 60 * math.sin(t * .6 + ph) + 40 * t * (1 if ph > 3 else -1)
            if x0 < X < x1 and y0 < fy < y1:
                c.save(); c.translate(X, fy); c.scale(s * (1 if ph > 3 else -1), s); c.set_source_rgb(*col(["#ffcf6a", "#ff8a5a", "#9fe0ff"][int(ph) % 3])); c.save(); c.scale(34, 16); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
                c.move_to(-28, 0); c.line_to(-50, -16); c.line_to(-50, 16); c.close_path(); c.fill(); c.restore()
    if y0 < SEAY + 60:
        c.set_source_rgba(.85, .95, 1, .9); c.set_line_width(6); c.move_to(x0, SEAY)
        for X in np.arange(x0, x1 + 40, 40): c.line_to(X, SEAY + 6 * math.sin(X * .02 + t * 3))
        c.stroke()
        c.set_source_rgba(.2, .55, .75, .55); c.rectangle(x0, SEAY, x1 - x0, 8); c.fill()
def coral(c, x, y, s, k, t):
    cc = ["#e86a5a", "#f0a04a", "#c46ab0", "#5ab0a0"][k]; c.set_source_rgb(*col(cc)); c.set_line_cap(1)
    if k % 2 == 0:
        c.set_line_width(18 * s)
        for a in (-.6, -.2, .25, .6): c.move_to(x, y); c.curve_to(x + 60 * s * a, y - 80 * s, x + 140 * s * a, y - 150 * s, x + 160 * s * a + 6 * math.sin(t + x), y - 230 * s); c.stroke()
    else:
        c.save(); c.translate(x, y - 50 * s); c.scale(90 * s, 60 * s); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.fill()
def stilts(c, t, x0, x1):
    for i, hx in enumerate((8650, 9250, 9950, 10600)):
        if hx + 400 < x0 or hx - 400 > x1: continue
        c.set_source_rgb(.36, .26, .18); c.set_line_width(16)
        for px in range(hx - 260, hx + 280, 90): c.move_to(px, 1300); c.line_to(px + 6, SEAY + 300); c.stroke()
        c.set_source_rgb(.56, .42, .28); c.rectangle(hx - 300, 1280, 600, 30); c.fill()
        c.set_source_rgb(*mix("#8a6a48", "#a07a50", i % 2)); c.rectangle(hx - 220, 1000, 440, 280); c.fill()
        c.set_source_rgb(.25, .18, .14); c.rectangle(hx - 50, 1100, 100, 180); c.fill(); c.set_source_rgb(.85, .8, .6); c.rectangle(hx + 90, 1080, 80, 70); c.fill()
        poly(c, [(hx - 280, 1010), (hx, 840), (hx + 280, 1010)], mix("#6a5a48", "#8a7a5a", i % 2), 5)
    bx = 9700 + 20 * math.sin(t * .8); by = SEAY - 10 + 6 * math.sin(t * 1.3)                       # lepa boat
    if x0 - 500 < bx < x1 + 500:
        c.set_source_rgb(.62, .36, .2); c.move_to(bx - 300, by - 50); c.curve_to(bx - 150, by + 40, bx + 150, by + 40, bx + 320, by - 70); c.line_to(bx - 300, by - 50); c.fill()
        c.set_source_rgb(.9, .8, .3); c.rectangle(bx - 220, by - 40, 420, 10); c.fill()
def bajau_people(c, t):
    acting.LIGHT = dict(x=9800, shade=.18, rim=(1, .95, .8), rim_a=.35, rim_w=5)
    if t < 29.45: act(c, "mom", BAJAU2, 8760, 1290, .62, t, "idle" if t < 28.3 else "happy", POSE["IDLE"] if t < 28.3 else POSE["CHEER"], 31, face="right", look_at=(9300, 1600))
    if t < 28.4:
        act(c, "man", BAJAU, 8960, 1290, .64, t, "idle", POSE["IDLE"] if t < 27.3 else (POSE["POINT_R"] if t < 27.9 else POSE["DIVE"]), 30, face="right", look_at=(9400, 1700), jump=(28.0, 40) if t > 27.9 else None)
    acting.LIGHT = None
def diver(c, t):
    if t < 28.4 or t > 35.45: return
    x, y, ang = diver_pose(t)
    c.save(); c.translate(x, y); c.rotate(ang + .05 * math.sin(t * 3))
    po = POSE["DIVE"] if (t < 29.7 or (t * 1.3) % 1 < .55) else POSE["STROKE"]                       # breaststroke
    act(c, "man", BAJAU, 0, 426 * .6, .6, t, "idle", po, 30, shadow_w=False); c.restore()
    if t > 29.2:
        hx, hy = x + 190 * math.sin(ang), y - 190 * math.cos(ang)
        for i in range(6):
            p = ((t * .8 + i / 6) % 1); c.set_source_rgba(1, 1, 1, .6 * (1 - p)); c.set_line_width(3); c.new_path(); c.arc(hx + 60 + 14 * math.sin(i + t * 3), hy - 60 - 420 * p, 7 + 5 * (i % 3), 0, 6.3); c.stroke()

# ------------------------------------------------ SPACE, SHIP CABIN
STARS = np.column_stack([rng.uniform(8000, 15000, 2600), rng.uniform(-9000, -1500, 2600), rng.uniform(1.2, 3.6, 2600), rng.uniform(0, 6.3, 2600)])
def space(c, t, v, x0, x1, y0, y1):
    vgrad(c, x0, y0 - 10, x1, min(y1, -1200), [(0, "#03040a"), (1, "#060a1a")])
    if y1 > -2600: vgrad(c, x0, -2600, x1, 400, [(0, "#060a1a"), (.6, "#1d3f7a"), (1, "#5f95cc")])
    m = (STARS[:, 0] > x0) & (STARS[:, 0] < x1) & (STARS[:, 1] > y0) & (STARS[:, 1] < y1)
    for x, y, r, ph in STARS[m]: c.set_source_rgba(1, 1, .95, .55 + .45 * math.sin(t * 2 + ph)); c.arc(x, y, r, 0, 6.3); c.fill()
    ex, ey, er = EARTH
    if x0 - er * 2 < ex < x1 + er * 2 and y0 - er * 2 < ey < y1 + er * 2: planet(c, ex, ey, er, t, "earth")
    mx, my, mr = MARS
    if x0 - mr * 3 < mx < x1 + mr * 3: planet(c, mx, my, mr, t, "mars")
    if x0 - 600 < SHIP[0] < x1 + 600 and y0 - 600 < SHIP[1] < y1 + 600: ship(c, t)
def planet(c, x, y, r, t, kind):
    glow(c, x, y, r * 1.35, "#7fb8ff" if kind == "earth" else "#ff9a6a", .35)
    c.save(); c.new_path(); c.arc(x, y, r, 0, 6.3); c.clip()
    if kind == "earth":
        g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, .25, .55, .95); g.add_color_stop_rgb(1, .08, .22, .5); c.set_source(g); c.paint()
        c.set_source_rgb(.3, .55, .3)
        c.save(); c.translate(x + 20 * (t - 36), y); c.scale(r, r)
        for pts, cc in (([(-.15, -.62), (.12, -.66), (.3, -.5), (.22, -.36), (.38, -.2), (.42, .08), (.3, .3), (.18, .58), (.05, .62), (-.02, .4), (-.12, .1), (-.3, -.05), (-.36, -.3), (-.25, -.5)], (.42, .55, .3)),
                        ([(-.95, -.4), (-.7, -.55), (-.5, -.45), (-.55, -.2), (-.68, 0), (-.62, .25), (-.75, .45), (-.9, .3)], (.36, .5, .28)),
                        ([(.55, -.55), (.8, -.6), (.95, -.4), (.85, -.2), (.65, -.25)], (.5, .5, .32))):
            c.set_source_rgb(*cc); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.fill()
        c.set_source_rgb(.72, .62, .4); c.move_to(-.12, -.3); c.line_to(.25, -.32); c.line_to(.3, -.1); c.line_to(-.05, -.05); c.close_path(); c.fill()
        c.restore()
        c.set_source_rgba(1, 1, 1, .7)
        for (ox, oy, rx) in ((-.2, -.5, .3), (.3, .2, .22), (-.5, .2, .18)):
            c.save(); c.translate(x + ox * r + 45 * t, y + oy * r); c.scale(rx * r, .05 * r); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    else:
        g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, .92, .5, .3); g.add_color_stop_rgb(1, .55, .22, .12); c.set_source(g); c.paint()
        c.set_source_rgba(.45, .18, .1, .55)
        for (ox, oy, rx, ry) in ((-.3, .0, .3, .12), (.2, .3, .25, .1), (.1, -.3, .2, .08)): c.save(); c.translate(x + ox * r, y + oy * r); c.scale(rx * r, ry * r); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(1, .97, .95, .9); c.save(); c.translate(x, y - r * .93); c.scale(r * .35, r * .1); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    g = cairo.LinearGradient(x - r, y - r * .3, x + r, y + r * .3); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .02, .75); c.set_source(g); c.paint()
    c.restore()
def ship(c, t):
    x, y = SHIP; c.save(); c.translate(x, y); c.rotate(-.12)
    fill(c, "#2a4a7a"); c.rectangle(-360, -150, 220, 300); c.fill(); c.rectangle(150, -150, 220, 300); c.fill()                 # solar panels
    c.set_source_rgba(.6, .75, 1, .5); c.set_line_width(2)
    for k in range(-140, 150, 50): c.move_to(-360, k); c.line_to(-140, k); c.move_to(150, k); c.line_to(370, k)
    c.stroke()
    rr(c, -150, -70, 160, 70, 60); fill(c, "#e8ecf0"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(4); c.stroke()
    c.set_source_rgb(.3, .32, .36); c.move_to(160, -40); c.line_to(220, -60); c.line_to(220, 60); c.line_to(160, 40); c.close_path(); c.fill()
    glow(c, 40, 0, 40, "#ffe9a0", .8); c.set_source_rgb(1, .92, .65); c.arc(40, 0, 22, 0, 6.3); c.fill()                       # lit window
    c.restore()
def cabin(c, t):
    vgrad(c, CAB0, -400, CAB1, 2700, [(0, "#b9bec6"), (.35, "#c9ced6"), (1, "#a9b0ba")])
    c.set_source_rgba(.4, .44, .5, .5); c.set_line_width(4)
    for X in range(CAB0, CAB1, 260): c.move_to(X, -400); c.line_to(X, 2700)
    c.stroke()
    for (X, Y) in ((15200, 900), (16250, 1000), (15250, 2350), (16200, 2300)):
        rr(c, X - 110, Y - 90, X + 110, Y + 90, 14); fill(c, "#e6e9ee"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(3); c.stroke()
        for k in range(4): c.set_source_rgb(*col(["#4ad07a", "#ffcf6a", "#e05a4a", "#6ab0ff"][k])); c.arc(X - 60 + k * 40, Y - 40, 9, 0, 6.3); c.fill()
    fill(c, "#ffcf3a"); c.set_line_width(14); c.set_source_rgb(1, .8, .25)
    for Y in (1180, 2120): c.move_to(15080, Y); c.line_to(16420, Y); c.stroke()
    wx, wy = 16180, 1520                                                                          # round window: Mars outside
    c.set_source_rgb(.25, .28, .32); c.arc(wx, wy, 200, 0, 6.3); c.fill(); c.set_source_rgb(.02, .02, .06); c.arc(wx, wy, 170, 0, 6.3); c.fill()
    c.save(); c.arc(wx, wy, 170, 0, 6.3); c.clip(); planet(c, wx - 40, wy + 60, 120, t, "mars")
    for k in range(12): c.set_source_rgba(1, 1, 1, .8); c.arc(wx - 150 + (k * 71) % 300, wy - 150 + (k * 53) % 200, 2.5, 0, 6.3); c.fill()
    c.restore()
    c.set_source_rgb(.2, .22, .25); c.set_line_width(8)
    for k in range(3): c.move_to(15100, 700 + k * 30); c.curve_to(15500, 820 + k * 40, 15900, 760, 16400, 720 + k * 25); c.stroke()
    acting.LIGHT = dict(x=16180, shade=.18, rim=(1, .75, .55), rim_a=.4, rim_w=5)
    by = 1690 + 30 * math.sin(t * 1.3); c.save(); c.translate(15680, by - 420); c.rotate(.22 + .05 * math.sin(t * .8)); c.translate(-15680, -(by - 420))
    act(c, "man", ASTRO, 15680, by, 1.0, t, "unsure" if t < 42.6 else "shocked", POSE["FLOAT"] if t < 41.4 else (POSE["FLOAT2"] if t < 43.6 else POSE["FLOAT3"]), 41, shadow_w=False, look_at=(15900, 1100))
    c.restore(); acting.LIGHT = None

# ------------------------------------------------ LAB, MARS DOME
def lab(c, t):
    vgrad(c, LAB0, -200, LAB1, GY, [(0, "#dfe4e8"), (.4, "#e8ecef"), (1, "#d6dce0")])
    vgrad(c, LAB0, GY, LAB1, 2800, [(0, "#b8c0c8"), (1, "#9aa2aa")])
    sx, sy = 17960, 1120                                                                          # the big screen
    rr(c, sx - 380, sy - 260, sx + 380, sy + 260, 20); fill(c, "#1e2430"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()
    c.save(); rr(c, sx - 360, sy - 240, sx + 360, sy + 240, 12); c.clip(); vgrad(c, sx - 360, sy - 240, sx + 360, sy + 240, [(0, "#d88a5a"), (1, "#a04e2e")])
    planet(c, sx + 200, sy - 60, 120, t, "mars"); skeleton(c, sx - 170, sy + 215, .42, 1.0 + .5 * ease((t - 48.4) / .5)); text(c, "MARS-BORN?", sx - 170, sy - 200, 40, (1, .95, .85)); c.restore()
    for (dx, dy) in ((17360, 1150), (18500, 1150)):
        rr(c, dx - 140, dy - 90, dx + 140, dy + 90, 10); fill(c, "#2a3240"); c.fill()
        c.set_source_rgba(.4, .9, .8, .7); c.set_line_width(3); c.move_to(dx - 110, dy + 40)
        for k in range(12): c.line_to(dx - 110 + k * 20, dy + 40 - 60 * abs(math.sin(k * .9 + t * 2)))
        c.stroke()
    fill(c, "#f0f2f4"); c.rectangle(LAB0, GY - 330, LAB1 - LAB0, 40); c.fill(); fill(c, "#c8ccd2"); c.rectangle(LAB0, GY - 290, LAB1 - LAB0, 290); c.fill()
    acting.LIGHT = dict(x=17960, shade=.16, rim=(.8, .9, 1), rim_a=.3, rim_w=4)
    act(c, "mom", SCI2, 17450, 1800, .95, t, "unsure", POSE["NERVOUS"], 46, face="left", look_at=(17960, 1120))
    act(c, "man", SCI, 17640, 1800, 1.0, t, "smug", POSE["POINT_R2"], 45, face="right", look_at=(17960, 1120))
    acting.LIGHT = None
def skeleton(c, x, fy, s, thick=1.0):
    c.set_source_rgba(1, 1, 1, .92); c.set_line_cap(1)
    c.new_path(); c.arc(x, fy - 800 * s, 70 * s, 0, 6.3); c.fill()
    c.set_line_width(22 * s * thick)
    for (a, b) in (((0, -730), (0, -380)), ((0, -380), (-60, -20)), ((0, -380), (60, -20)), ((0, -660), (-110, -420)), ((0, -660), (110, -420)), ((-110, -420), (-130, -220)), ((110, -420), (130, -220))):
        c.move_to(x + a[0] * s, fy + a[1] * s); c.line_to(x + b[0] * s, fy + b[1] * s); c.stroke()
    c.set_line_width(8 * s)
    for k in range(5): c.move_to(x - 70 * s, fy - (660 - k * 50) * s); c.line_to(x + 70 * s, fy - (660 - k * 50) * s); c.stroke()
def dome(c, t, x0, x1):
    vgrad(c, x0, -2600, x1, 1500, [(0, "#b0704a"), (.7, "#e0a878"), (1, "#f0c89a")])
    c.set_source_rgb(.66, .34, .2); c.move_to(x0, 1520)
    for X in np.arange(x0, x1 + 200, 200): c.line_to(X, 1470 - 140 * max(0, math.sin(X * .0021)) - 40 * math.sin(X * .007))
    c.line_to(x1, GY); c.line_to(x0, GY); c.close_path(); c.fill()
    vgrad(c, x0, 1500, x1, GY, [(0, "#b05a34"), (1, "#8a4428")])
    for (cx_, R_) in ((20120, 1450), (21050, 1300)):                                                # big glass domes overhead
        c.save(); c.new_path(); c.translate(cx_, GY); c.scale(1, .95); c.arc(0, 0, R_, math.pi, 2 * math.pi); c.restore(); c.set_source_rgba(.75, .9, 1, .14); c.fill()
        c.set_source_rgba(.92, .95, 1, .6); c.set_line_width(5)
        for f in (.25, .55, .82): c.new_path(); c.save(); c.translate(cx_, GY); c.scale(f, .95); c.arc(0, 0, R_, math.pi, 2 * math.pi); c.restore(); c.stroke()
        for hf in (.35, .65): yy = GY - R_ * .95 * hf; w_ = R_ * math.sqrt(1 - hf * hf); c.move_to(cx_ - w_, yy); c.line_to(cx_ + w_, yy); c.stroke()
        c.set_source_rgba(.45, .48, .52, 1); c.set_line_width(16); c.new_path(); c.save(); c.translate(cx_, GY); c.scale(1, .95); c.arc(0, 0, R_, math.pi, 2 * math.pi); c.restore(); c.stroke()
        c.set_source_rgba(1, 1, 1, .18); c.set_line_width(40); c.new_path(); c.save(); c.translate(cx_, GY); c.scale(1, .95); c.arc(0, 0, R_ * .9, math.pi * 1.15, math.pi * 1.35); c.restore(); c.stroke()
    vgrad(c, x0, GY - 10, x1, 2900, [(0, "#d8d2c8"), (1, "#b0a898")])
    for px in (19350, 20650, 21900):
        if x0 - 300 < px < x1 + 300:
            rr(c, px - 200, GY - 110, px + 200, GY, 16); fill(c, "#e9e4da"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(4); c.stroke()
            for k in range(6): c.set_source_rgb(.3, .6, .32); c.save(); c.translate(px - 160 + k * 64, GY - 130); c.scale(36, 60); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    if 52.45 < t < 54.95: radiation(c, t)
    sh = win(t, 52.6, 54.9, .2)
    acting.LIGHT = dict(x=20800, shade=.2, rim=mix((1, .8, .6), (.45, 1, .95), sh), rim_a=.4 + .5 * sh, rim_w=5 + 6 * sh)
    if t < 54.95:
        for i, (x, st, kind) in enumerate(((19800, MA[0], "man"), (20120, MA[1], "mom"), (20440, MA[2], "man"))):
            wide(c, x, GY, 1.16, lambda c_, x=x, st=st, kind=kind, i=i: act(c_, kind, st, x, GY, 1.04, t, "idle" if t < 52.4 else "shocked", ([POSE["IDLE"], POSE["HIPS"], POSE["CROSS_LOW"]] if t < 52.5 else [POSE["STIFF"], POSE["POCKET"], POSE["IDLE"]])[i], 50 + i, face=["right", "left", "left"][i], look_at=(20100, 1000) if t < 52.5 else (20000, 300)))
        if 49.9 < t < 52.45: bone_marks(c, t)
        skin_shield(c, t)
    else:
        gens = [(20440, 1.0, 1.0, dict(MA[0], top=H_("#3e5a7a"), top2=H_("#e9dccb"), pants=H_("#2f3b52"), over_torso=None), "1", POSE["IDLE"]),
                (20760, 1.2, 1.05, MA[0], "100", POSE["STIFF"]), (21080, 1.4, 1.1, MA[0], "200", POSE["POCKET"]), (21400, 1.6, 1.15, MA[0], "300", POSE["CROSS_LOW"])]
        for i, (x, wdx, hh, st, g, po) in enumerate(gens):
            k = ease((t - 55.0 - i * .35) / .3)
            if k <= 0: continue
            wide(c, x, GY, wdx, lambda c_, x=x, st=st, i=i, hh=hh, po=po: act(c_, "man", st, x, GY, .9 * hh, t, "smug" if (i == 3 and t > 56.8) else "idle", po, 70 + i, look_at=(x - 260, 1000), jump=(55.0 + i * .35, 40)))
    acting.LIGHT = None
def wide(c, x, fy, w, draw):
    c.save(); c.translate(x, fy); c.scale(w, 1); c.translate(-x, -fy); draw(c); c.restore()
def bone_marks(c, t):
    k = ease((t - 49.95) / .3)
    for x in (19800, 20440):
        for (ox, oy) in ((-40, -300), (40, -300)):
            c.set_source_rgba(1, .95, .8, .55 * k); c.set_line_width(26); c.set_line_cap(1); c.move_to(x + ox, GY + oy); c.line_to(x + ox * 1.1, GY - 60); c.stroke()
def radiation(c, t):
    k = win(t, 52.5, 54.9, .2)
    for i in range(22):
        p = ((t * 1.3 + i / 22) % 1); x = 19450 + (i * 167) % 1350; y = -300 + 1500 * p
        tx = x - 200 * p; c.set_source_rgba(1, .88, .3, .95 * k * (1 - p * .4)); c.set_line_width(9); c.set_dash([36, 20]); c.move_to(tx + 70, y - 330); c.line_to(tx, y); c.stroke(); c.set_dash([])
def skin_shield(c, t):
    k = win(t, 52.6, 54.9, .2)
    if k <= 0: return
    for i, x in enumerate((19800, 20120, 20440)):
        for j in range(4):                                                                         # radiation bouncing off their skin
            q = ((t * 1.6 + j / 4 + i * .23) % 1); a = -2.5 + j * .55; bx, by = x + 130 * math.cos(a), GY - 760 + 120 * math.sin(a)
            glow(c, bx, by, 70 * (1 - q) + 20, "#fff2a0", .6 * k * (1 - q))
            c.set_source_rgba(1, .95, .55, k * (1 - q)); c.set_line_width(5)
            for d in (-.5, 0, .5): c.move_to(bx + 20 * math.cos(a + d), by + 20 * math.sin(a + d)); c.line_to(bx + (30 + 90 * q) * math.cos(a + d), by + (30 + 90 * q) * math.sin(a + d)); c.stroke()

# ------------------------------------------------ world router
def world(c, t, v):
    x0, x1, y0, y1 = vbox(v)
    if 38.6 <= t < 45.45: cabin(c, t); return
    if 48.12 <= t < 49.13: lab(c, t); return
    if 49.13 <= t < 58.56: dome(c, t, x0, x1); return
    if 4.0 <= t < 11.6: savanna(c, t, v, x0, x1); return
    if 35.3 <= t < 38.6 or 45.45 <= t < 48.12:
        if y0 < -1200 or v.x > 11300: space(c, t, v, x0, x1, y0, y1)
        if y1 > -2600 and v.x < 11300: sea(c, t, v, x0, x1, max(y0, -2600), y1)
        if y1 > -1200 and v.x < 11300: stilts(c, t, x0, x1)
        return
    if 26.3 <= t < 35.3:
        sea(c, t, v, x0, x1, y0, y1); stilts(c, t, x0, x1); bajau_people(c, t); diver(c, t)
        if x0 < BUS1: busstop(c, t, x0, min(x1, BUS1 + 300))
        return
    if t < 4.0 or t >= 58.56:
        pov(c, t, v, x0, x1)
        pod_rim(c, t, fog=(.75 * (1 - ease((t - 58.56) / .55))) if t >= 58.56 else 0.0, door=ease((t - 58.7) / .45) if t >= 58.56 else 1.0); return
    if 11.6 <= t < 16.05:
        plaza(c, t, v, x0, x1); pod(c, t, 1.0); plaza_people(c, t, v); return
    # 16.05 .. 26.3: fly right: street 2026 -> 1880s -> bus stop
    if x0 < ST1 + 300: plaza(c, t, v, x0, min(x1, 2600)) if x0 < 2600 else None
    if x1 > 2400 and x0 < ST1 + 200: street(c, t, max(x0, 2400), min(x1, ST1 + 200))
    if x1 > OLD0 - 200 and x0 < OLD1 + 100: oldstreet(c, t, max(x0, OLD0 - 200), min(x1, OLD1 + 100))
    if x1 > BUS0 - 100: busstop(c, t, max(x0, BUS0 - 100), x1)
    if x1 > ST1 + 200 and x0 < OLD0 - 200: day_sky(c, max(x0, ST1 + 200), min(x1, OLD0 - 200)); vgrad(c, max(x0, ST1 + 200), GY - 20, min(x1, OLD0 - 200), 2900, [(0, "#b8b2a6"), (1, "#a09a8e")])
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI (screen space)
def counter(c, t):
    if not 2.9 < t < 5.45: return
    k = ease((t - 2.95) / .2) * (1 - ease((t - 5.25) / .2)); u = ease((t - 3.05) / 2.0); val = int(round(1_000_000 * (1 - 2 * u), -3))
    s = ("+" if val > 0 else ("−" if val < 0 else "")) + f"{abs(val):,}"
    c.save(); c.translate(540, 330); c.scale(.85 + .15 * k, .85 + .15 * k); c.select_font_face("Poppins", 0, 1); c.set_font_size(96); e = c.text_extents(s + " YEARS")
    c.set_source_rgba(.04, .06, .15, .9 * k); rr(c, -e[2] / 2 - 36, -96, e[2] / 2 + 36, 40, 30); c.fill()
    c.set_source_rgba(*((1, .82, .4) if val >= 0 else (.55, .9, 1)), k); c.move_to(-e[2] / 2 - e[0], 0); c.show_text(s + " YEARS"); c.restore()
def timeline(c, t):
    k = win(t, 8.45, 11.5, .25)
    if k <= 0: return
    X0, X1, Y = 110, 970, 470; f = ease((t - 8.7) / .7)
    c.set_source_rgba(.04, .06, .15, .88 * k); rr(c, X0 - 40, Y - 150, X1 + 40, Y + 110, 30); c.fill()
    c.set_source_rgba(1, 1, 1, .25 * k); rr(c, X0, Y - 20, X1, Y + 20, 20); c.fill()
    xs = X1 - (X1 - X0) * .3; c.set_source_rgba(1, .82, .3, k); rr(c, X1 - (X1 - xs) * f, Y - 20, X1, Y + 20, 20); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(34); c.set_source_rgba(.8, .85, .95, k)
    c.move_to(X0, Y + 72); c.show_text("1,000,000 YEARS AGO"); e = c.text_extents("NOW"); c.move_to(X1 - e[2], Y + 72); c.show_text("NOW")
    c.set_font_size(44); c.set_source_rgba(1, .82, .3, k * ease((t - 9.2) / .3)); e = c.text_extents("HOMO SAPIENS: 300,000 YEARS"); c.move_to(X1 - e[2], Y - 52); c.show_text("HOMO SAPIENS: 300,000 YEARS")
def inset_box(c, k, X0, Y0, X1, Y1):
    c.set_source_rgba(.03, .06, .14, .9 * k); rr(c, X0, Y0, X1, Y1, 34); c.fill(); c.set_source_rgba(.5, .8, 1, .6 * k); c.set_line_width(4); rr(c, X0, Y0, X1, Y1, 34); c.stroke()
def xray_arm(c, t):
    k = win(t, 22.0, 24.15, .25)
    if k <= 0: return
    q = back(min(1, (t - 22.0) / .3)); c.save(); c.translate(540, 520); c.scale(q, q); c.translate(-540, -520)
    inset_box(c, k, 150, 250, 930, 790)
    sk = (.6, .8, 1)                                                                               # forearm + hand silhouette (x-ray)
    c.set_source_rgba(*sk, .28 * k); c.move_to(200, 430); c.curve_to(400, 410, 560, 420, 650, 430); c.curve_to(700, 400, 760, 395, 800, 410)
    for fy_ in (420, 455, 490, 525): c.line_to(880, fy_ - 8); c.curve_to(905, fy_ - 6, 905, fy_ + 14, 880, fy_ + 16)
    c.line_to(800, 560); c.curve_to(760, 590, 700, 590, 650, 560); c.curve_to(560, 580, 400, 590, 200, 590); c.close_path(); c.fill()
    c.set_source_rgba(*sk, .28 * k); c.save(); c.translate(745, 385); c.rotate(-.7); c.scale(60, 20); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()   # thumb
    c.set_source_rgba(.9, .95, 1, .55 * k); c.set_line_width(16); c.set_line_cap(1)                # two forearm bones
    c.move_to(215, 465); c.line_to(640, 462); c.move_to(215, 555); c.line_to(640, 548); c.stroke()
    c.set_source_rgba(1, .35, .3, .75 * k); c.set_line_width(7)                                     # the two usual arteries
    c.move_to(215, 440); c.curve_to(400, 432, 560, 438, 700, 430); c.move_to(215, 578); c.curve_to(400, 574, 560, 570, 700, 560); c.stroke()
    p = .5 + .5 * math.sin(t * 8); glow(c, 450, 510, 200, "#ff4a3a", .45 * k * (.6 + .4 * p))
    c.set_source_rgba(1, .3, .25, k); c.set_line_width(13); c.move_to(215, 510); c.curve_to(380, 504, 560, 515, 720, 500); c.stroke()   # the extra one, in the middle
    text(c, "EXTRA ARTERY", 540, 720, 60, (1, .5, .42)); c.restore()
def xray_spleen(c, t):
    k = win(t, 31.5, 33.65, .25)
    if k <= 0: return
    q = back(min(1, (t - 31.5) / .3)); c.save(); c.translate(540, 470); c.scale(q * .8, q * .8); c.translate(-540, -715)
    inset_box(c, k, 220, 400, 860, 1030)
    c.set_source_rgba(.6, .8, 1, .22 * k); c.new_path(); c.arc(540, 470, 60, 0, 6.3); c.fill(); rr(c, 400, 540, 680, 960, 90); c.fill()
    c.set_source_rgba(.85, .92, 1, .45 * k); c.set_line_width(7)
    for i in range(6): c.new_path(); c.save(); c.translate(540, 620 + i * 34); c.scale(1, .45); c.arc(0, 0, 120, math.pi * .05, math.pi * .95); c.restore(); c.stroke()
    s = 1 + .5 * ease((t - 32.1) / .7); c.save(); c.translate(610, 760); c.rotate(.5); c.scale(s, s)
    glow(c, 0, 0, 90, "#ff9a4a", .5 * k); c.set_source_rgba(1, .55, .3, k); c.save(); c.scale(44, 26); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill(); c.restore()
    text(c, "SPLEEN  +50%", 540, 990, 56, (1, .7, .4)); c.restore()
BONE_HOLES = [(rng.uniform(-150, 150), rng.uniform(-36, 36), rng.uniform(6, 14)) for _ in range(60)]
def xray_bone(c, t):
    k = win(t, 38.75, 45.35, .25)
    if k <= 0: return
    q = back(min(1, (t - 38.75) / .3)); c.save(); c.translate(540, 450); c.scale(q, q); c.translate(-540, -450)
    inset_box(c, k, 170, 230, 910, 700)
    mon = cl((t - 40.9) / 4.3) * 6
    c.save(); c.translate(540, 340); c.set_source_rgba(.92, .95, 1, .9 * k); rr(c, -170, -30, 170, 30, 30); c.fill()
    for sx_ in (-1, 1):
        for sy_ in (-1, 1): c.new_path(); c.arc(sx_ * 180, sy_ * 26, 36, 0, 6.3); c.fill()
    nh = (3 + 2 * min(6, 1 + int(mon))) if t > 40.6 else int(3 * ease((t - 39.0) / .8))
    c.set_source_rgba(.03, .06, .14, k)
    for (hx, hy, hr) in BONE_HOLES[:nh]: c.new_path(); c.arc(hx, hy * .7, hr * .6, 0, 6.3); c.fill()
    c.restore()
    if t > 40.6:
        kk = ease((t - 40.65) / .3); m = min(6, 1 + int(mon)); pct = 100 - 1.5 * m
        c.set_source_rgba(1, 1, 1, .2 * k * kk); rr(c, 240, 430, 840, 470, 20); c.fill()
        c.set_source_rgba(1, .82, .3, k * kk); rr(c, 240, 430, 240 + 600 * pct / 100, 470, 20); c.fill()
        text(c, "BONE DENSITY %.1f%%" % pct, 540, 535, 44, (.85, .9, 1)); text(c, "MONTH %d:  −1.5%% A MONTH" % m, 540, 625, 48, (1, .82, .3))
    else: text(c, "WEAKER BONES", 540, 560, 64, (1, .82, .3))
    c.restore()
def gauge(c, t):
    k = win(t, 45.7, 47.95, .25)
    if k <= 0: return
    c.save(); c.translate(0, -110); inset_box(c, k, 150, 420, 930, 970)
    c.select_font_face("Poppins", 0, 1)
    for i, (nm, val, cc) in enumerate((("EARTH", 1.0, (.45, .75, 1)), ("MARS", .38, (1, .55, .35)))):
        y = 540 + i * 140; f = ease((t - 45.85 - i * .3) / .6) * val
        c.set_font_size(44); c.set_source_rgba(1, 1, 1, k); c.move_to(200, y + 14); c.show_text(nm)
        c.set_source_rgba(1, 1, 1, .2 * k); rr(c, 400, y - 26, 860, y + 26, 24); c.fill(); c.set_source_rgba(*cc, k); rr(c, 400, y - 26, 400 + 460 * f, y + 26, 24); c.fill()
        c.set_font_size(40); c.set_source_rgba(1, 1, 1, k); s = "%d%%" % round(f * 100); e = c.text_extents(s); c.move_to(max(420, 390 + 460 * f - e[2]), y + 14); c.show_text(s)
    text(c, "GRAVITY", 540, 780, 46, (.75, .85, 1))
    if t > 46.55: text(c, "LESS THAN HALF", 540, 900, 64, (1, .82, .3))
    c.restore()
def bones_thick(c, t):
    k = win(t, 50.0, 52.4, .25)
    if k <= 0: return
    q = back(min(1, (t - 50.0) / .3)); c.save(); c.translate(540, 430); c.scale(q * .9, q * .9); c.translate(-540, -640)
    inset_box(c, k, 170, 400, 910, 880)
    for i, (x, w, nm) in enumerate(((380, 26, "EARTH"), (700, 26 + 26 * ease((t - 50.4) / .8), "MARS-BORN"))):
        c.set_source_rgba(.92, .95, 1, .9 * k); rr(c, x - w, 470, x + w, 740, w); c.fill()
        for sy_ in (470, 740):
            for sx_ in (-1, 1): c.new_path(); c.arc(x + sx_ * w * .8, sy_, w * .9 + 10, 0, 6.3); c.fill()
        text(c, nm, x, 830, 42, (.8, .88, 1))
    c.restore()
def labels(c, t):
    if 5.35 < t < 6.05: tag(c, 540, 330, "1,000,000 YEARS AGO", cl((t - 5.4) / .25), 60, "#7fe0ff")
    if 6.05 < t < 8.3: tag(c, 540, 330, "NO HOMO SAPIENS YET", cl((t - 6.1) / .3), 58, "#ffcf6a")
    if 14.05 < t < 15.98: tag(c, 540, 330, "SAME SPECIES?", cl((t - 14.1) / .3), 70, "#7ff0e8")
    if 17.3 < t < 19.0: tag(c, 540, 330, "STILL CHANGING", cl((t - 17.35) / .3), 66, "#ffcf6a")
    if 19.3 < t < 20.4: tag(c, 540, 330, "1880s", cl((t - 19.35) / .25), 84, "#f4e3c0")
    if 20.45 < t < 21.95: tag(c, 540, 330, "1 IN 10", cl((t - 20.5) / .25), 84, "#ff8a7a")
    if 24.35 < t < 26.35: tag(c, 540, 330, "TODAY: 1 IN 3", cl((t - 24.4) / .25), 76, "#ff8a7a")
    if 26.6 < t < 28.35: tag(c, 540, 330, "BAJAU · SOUTHEAST ASIA", cl((t - 26.65) / .3), 52, "#ffffff")
    if 29.7 < t < 31.45: tag(c, 540, 330, "MANY GENERATIONS", cl((t - 29.75) / .3), 60, "#ffcf6a")
    if 33.75 < t < 35.3: tag(c, 540, 330, "LONGER DIVES", cl((t - 33.8) / .3), 66, "#7fe0ff")
    if 35.55 < t < 37.35: tag(c, 540, 330, "+1,000,000 YEARS", cl((t - 35.6) / .3), 66, "#ffcf6a")
    if 37.45 < t < 38.5: tag(c, 540, 330, "ANOTHER PLANET", cl((t - 37.5) / .25), 66, "#ff9a6a")
    if 52.6 < t < 54.85: tag(c, 540, 330, "NEW SKIN?", cl((t - 52.65) / .3), 70, "#ffcf6a")
    if 55.0 < t < 56.7: tag(c, 540, 330, "GENERATIONS ON MARS", cl((t - 55.05) / .3), 56, "#ffffff")
    if 56.75 < t < 58.5: tag(c, 540, 330, "A NEW TYPE OF HUMAN", cl((t - 56.8) / .3), 58, "#ffcf6a")
def gen_tags(c, t):
    if not 55.0 < t < 58.56: return
    v = CAM(t)
    for i, (x, hh, g) in enumerate(((20440, 1.0, "1"), (20760, 1.05, "100"), (21080, 1.1, "200"), (21400, 1.15, "300"))):
        k = cl((t - 55.1 - i * .35) / .3)
        if k > 0: tag(c, (x - v.x) * v.z + 540, (GY - 852 * .9 * hh - 70 - v.y) * v.z + 960, g, k, 56, "#ffcf6a")
def caveman(c, t):
    if not 61.4 < t < 62.35: return
    k = cl((t - 61.45) / .2) * (1 - ease((t - 61.95) / .17))
    tag(c, 540, 520, "YOU'RE THE CAVEMAN", k, 66, "#ff8a5a")
def title(c, a=1.0):
    if a <= 0: return
    c.push_group()
    rr(c, 90, 160, 990, 460, 40); c.set_source_rgba(.04, .06, .15, .9); c.fill()
    outline_text(c, "YOU WAKE UP", 540, 250, 64, "#ffffff", 10)
    outline_text(c, "1,000,000 YEARS", 540, 352, 84, "#ffcf6a", 12)
    outline_text(c, "FROM NOW", 540, 432, 58, "#ffffff", 10)
    c.pop_group_to_source(); c.paint_with_alpha(a)
def U_post(c, lt):
    counter(c, lt); timeline(c, lt); xray_arm(c, lt); xray_spleen(c, lt); xray_bone(c, lt); gauge(c, lt); bones_thick(c, lt); labels(c, lt); gen_tags(c, lt); caveman(c, lt)
    if lt > END - .68: title(c, ease((lt - (END - .68)) / .3))

# ------------------------------------------------ captions
PHRASES = ["What if you woke up", "one million years from now?", "To get how long", "that is,", "go back the same", "amount of time...", "and Homo sapiens", "didn't even exist yet.",
           "Our species is only", "about three hundred", "thousand years old.", "So whoever's living here now...", "might not be", "the same species as you.", "Sounds crazy...",
           "but we're still changing,", "right now.", "In the eighteen-eighties,", "about one in ten people", "were born with", "an extra artery", "in their forearm.", "Today,",
           "it's about one in three.", "The Bajau people", "of Southeast Asia", "dive for their food.", "Over many generations,", "they've evolved spleens", "about fifty percent bigger...",
           "so they can stay", "underwater longer.", "Now give that", "a million years...", "on another planet.", "Low gravity", "weakens bones.", "In space, astronauts lose",
           "up to one", "and a half percent", "of their bone density", "every month.", "And Mars has", "less than half", "of Earth's gravity.", "One scientist thinks", "people born on Mars",
           "could slowly evolve", "thicker bones,", "maybe even new skin", "to handle the radiation...", "and in a few hundred", "generations,", "become a new", "type of human.",
           "So when you finally", "wake up...", "to them,", "you're the caveman."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def cap_y(t):
    if (t < 2.9 or t >= 58.56): return 1540
    if 2.9 <= t < 5.05: return 640
    if 38.6 <= t < 45.45 or 22.0 <= t < 24.15 or 31.5 <= t < 33.65 or 45.7 < t < 48.0 or 50.0 < t < 52.4: return 1500
    return 1380
def caption(c, t):
    c.save(); c.translate(-40, 0); r = karaoke(c, t, WORDS, CAP, END - .45, y=cap_y(t), maxw=740); c.restore(); return r

TITLE_UNTIL = 2.3
SH = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))

_VIG = {}
def grade(img, t):
    bgr = img[:, :, :3]; h, w = bgr.shape[:2]
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
        _VIG[(h, w)] = cv2.resize(np.clip(1 - .28 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1), (w, h)).astype(np.float32)[:, :, None]
    out = img.copy(); bgr = bgr.copy()
    sep = cl((t - 19.25) / .4) * (1 - cl((t - 24.0) / .5))                                        # 1880s
    if sep > 0:
        g_ = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)
        sp = np.dstack([g_ * .78, g_ * .93, np.minimum(255, g_ * 1.1 + 12)]).clip(0, 255).astype(np.uint8); bgr = cv2.addWeighted(bgr, 1 - .7 * sep, sp, .7 * sep, 0)
    uw = 0.0
    if 29.3 < t < 35.6: uw = cl((t - 29.3) / .3) * (1 - cl((t - 35.4) / .2))
    if uw > 0: bgr = cv2.addWeighted(bgr, 1 - .18 * uw, np.full_like(bgr, (120, 90, 10)), .18 * uw, 0)
    if 4.0 <= t < 11.6: bgr = cv2.addWeighted(bgr, .92, np.full_like(bgr, (40, 110, 200)), .08, 0)
    if 49.13 <= t < 58.56: bgr = cv2.addWeighted(bgr, .93, np.full_like(bgr, (60, 120, 220)), .07, 0)
    out[:, :, :3] = (bgr.astype(np.float32) * _VIG[(h, w)]).astype(np.uint8)
    return out
def zoom_blur(img, k):
    acc = img.astype(np.float32); h, w = img.shape[:2]
    for s in (1.03, 1.06, 1.1):
        z = 1 + (s - 1) * k * 2; M_ = np.float32([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]]); acc += cv2.warpAffine(img, M_, (w, h), borderMode=cv2.BORDER_REFLECT)
    return (acc / 4).astype(np.uint8)
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        near = min(abs(t - j) for j in JUMPS)
        if near < .12: img = zoom_blur(img, 1 - near / .12)
        else:
            a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
            if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
            if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
    img = grade(np.ascontiguousarray(img), t if t < END - .35 else 0.0)
    if t < END - .35:
        for T in (14.05, 20.45, 32.1, 61.45): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        U_post(c, t)
        if t >= TITLE_UNTIL: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "beats":
        for (t0, d), (t1, _) in zip(BEATS, BEATS[1:] + [(END, "")]): print(f"{t0:5.2f}-{t1:5.2f} ({t1 - t0:3.1f}s) {d}")
    elif a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/ms.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "mil", "/home/claude/mil_v.mp4", only)
