"""Quadrantids TONIGHT (Sun 3 Jan 2027 08:00): 'Up to 100 shooting stars an hour, tonight'. Same night world as quads.py.
python3 qtonight.py beats | sheet t1 t2 ... | render   (ONLY=a,b to re-render a range)"""
import sys, os, math, json, colorsys
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import styles, acting
import pieces as P
from readaloud import FY, cl, kf, MUMK
from bro import guy, text, person
import ctcam as CC
import side as SD
from acting import act, POSE, shadow
from depth import glow, punch
from capk import karaoke
from earth import tag
from fx import outline_text
import numpy as np, cv2

_AI = styles.Art.__init__
def _init(s, ctx, ol, olc): _AI(s, ctx, ol * .45, (.17, .14, .19))
styles.Art.__init__ = _init; styles.NOSE = True

JOB = "/home/claude/watchlumo-studio/jobs/2027-01-03-0800-quads-tonight"
WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/quadst/words.json"))]
END = 39.55

BEATS = [(0.0, "HILL frame 1: you + your mate on the hill, sky full of shooting stars, fireball; TONIGHT title; 'NEXT WEEK' struck out"),
         (2.2, "SKY: tilt up into the storm, counter UP TO 100 AN HOUR"),
         (3.95, "SKY: one huge meteor flies across the sky, camera follows it to the town"),
         (6.1, "TOWN: neighbour at his telescope, red X (NO TELESCOPE), he just looks up"),
         (7.45, "TOWN: you walk past the last streetlight into the dark"),
         (8.75, "HILL: your mate flings the blanket out, you arrive"),
         (9.5, "POV: your watch flips 11:59 -> 12:00 AM"),
         (10.42, "OVERHEAD: you both drop back onto the blanket; compass turns, feet to NE"),
         (12.3, "OVERHEAD: push into your face, 30 MIN timer, the dark lifts as your eyes adjust"),
         (13.74, "POV up: dark sky, only a satellite drifting (nothing...)"),
         (15.07, "POV up: one huge streak right over your head"),
         (16.34, "OVERHEAD: both faces lit by the flash, eyes following it"),
         (17.44, "POV up: another one, your mate's hand points at it"),
         (18.19, "OVERHEAD: your mate, mischievous, one finger up (now try this)"),
         (19.22, "POV up: wish after wish, each streak gets a numbered badge, counter climbs"),
         (21.47, "OVERHEAD: you, overwhelmed, card WISH #38: ???"),
         (22.92, "SKY -> SPACE: crane up past the stars to Earth and the dust trail"),
         (24.16, "SPACE: push into the trail to one speck, SPACE DUST"),
         (26.48, "SPACE: magnifier, a grain of sand on a fingertip, same size"),
         (28.37, "ATMOSPHERE: the speck plunges at Earth's air, gauge 40 KM/S"),
         (30.9, "ATMOSPHERE: it catches fire and burns up in a flash"),
         (32.1, "HILL: dawn, meteors fade, you both stretch (BY MORNING)"),
         (33.95, "TOWN -> BEDROOM: night rewinds, your mate asleep, meteors past the window (miss tonight)"),
         (35.1, "BEDROOM: calendar flips JAN -> AUGUST"),
         (37.12, "BEDROOM: you walk in, yank the duvet, he wakes, you point outside"),
         (38.85, "into the window -> frame 1 (loop)")]

# ------------------------------------------------ cast
def _mute(col, s=.6, v=.93):
    if isinstance(col, str): col = H_(col)
    h, sa, va = colorsys.rgb_to_hsv(*col[:3]); return colorsys.hsv_to_rgb(h, sa * s, va * v)
HERO = guy(3, moutfit="hoodie", top=H_("#3f7a7a"), top2=H_("#e9dccb"), hair=H_("#2e2018"), hstyle="short", beard=None, stubble=False, glasses=False,
           pants=H_("#2f3b52"), shoe=H_("#e8e6e1"), skin=H_("#d9a07c"), eye=.13, hsq=1.1)
MATE = guy(21, moutfit="jacket", top=_mute("#c08a2e"), top2=H_("#e9dccb"), pants=H_("#33343e"), hair=H_("#1e1612"), hstyle="curly", beard=None, stubble=False,
           glasses=False, skin=H_("#8d5a3b"), shoe=H_("#4a3f3a"), sole=H_("#2a2420"), eye=.13, hsq=1.1)
MATE_BED = dict(MATE, top=H_("#8a8f99"), moutfit="tee") if False else dict(MATE, top=H_("#8a8f99"))
NEIGH = guy(40, moutfit="jacket", top=H_("#2e2c33"), top2=H_("#ece6d8"), pants=H_("#34323a"), shoe=H_("#2a1e18"), sole=H_("#1a1410"), hair=H_("#6a6058"), glasses=True, beard=None, stubble=True, skin=H_("#e6b894"), eye=.13, hsq=1.1)
for _d in (HERO, MATE, MATE_BED, NEIGH): _d.update(arm_u=150, arm_f=128)
POSE["POCKET"] = dict(L=(10, -80, True), R=(10, -80, True))
POSE["POINT_UP"] = dict(L=(20, 10, False), R=(140, 172, False))
POSE["POINT_UP_L"] = dict(L=(140, 172, False), R=(20, 10, False))
POSE["CROSS_LOW"] = dict(L=(5, -120, True), R=(5, -120, True))

# ------------------------------------------------ world layout
GY = 1800
H1X = 760; H1WIN = (H1X + 120, 1180)
BR0, BR1 = -2820, -950
BWIN = (-2150, 1120)
EARTH0 = (2900, -5220)
ROCK = (5450, -5650)
SP = (4190, -5280)                          # the speck we follow
HX, HFY = 3455, 1900
MX, MFY = 3725, 1900
F1 = (3610, 1160, 1.45)
HR = (3640, 850)                            # where frame 1's shooting stars burst from
RAD = (4180, 1480)
SUN = (3965, 1715)
FT = (-5640, 650)                           # his fingertip in the overhead shot (world)
NX, NFY = 1400, 1930                        # neighbour with the telescope
OV = (-5200, 1000)                          # overhead set: the blanket seen from above
OHX, OMX, OFY = -5330, -5070, 1420
OVR = -.32
def ovp(x, y):
    dx, dy = x - OV[0], y - OV[1]; return (OV[0] + dx * math.cos(OVR) - dy * math.sin(OVR), OV[1] + dx * math.sin(OVR) + dy * math.cos(OVR))
ATM = (10000, 1000)                         # atmosphere set
PL = (10000, 2650); PR = 1300               # planet centre / radius in the atmosphere set
CAL = (-1200, 1110)

CAMK = [(0, *F1), (2.0, 3612, 1150, 1.52),
        (2.6, 3640, 520, 1.0), (3.9, 3660, 470, .96),                                          # tilt up into the storm
        (4.1, 3800, 520, .95), (5.0, 2900, 800, .95), (5.75, 1800, 1250, 1.05), (6.1, 1480, 1500, 1.2),   # follow the big one to town
        (7.3, 1500, 1530, 1.38), (7.55, 2100, 1520, 1.12), (8.65, 2800, 1500, 1.12),           # telescope, then the walk
        (8.85, 3580, 1560, 1.15), (9.45, 3590, 1540, 1.2),                                      # blanket
        (9.48, 3560, 1980, 1.5), (10.38, 3580, 1990, 1.65),                                     # watch POV (looking down)
        (10.42, -5200, 1000, 1.2), (12.25, -5200, 1200, .82),                                   # overhead
        (12.4, *ovp(-5300, 860), 1.15), (13.7, ovp(OHX, 740)[0] - 60, ovp(OHX, 740)[1], 3.0),
        (13.74, 3600, -1450, 1.0), (16.3, 3620, -1560, 1.1),                                     # POV up
        (16.34, *ovp(-5200, 780), 1.6), (17.4, *ovp(-5200, 770), 1.75),
        (17.44, 3500, -1500, 1.0), (18.15, 3480, -1510, 1.06),
        (18.19, -5222, 770, 1.58), (19.18, -5222, 760, 1.68),
        (19.22, 3700, -1500, 1.0), (21.43, 3720, -1560, 1.12),
        (21.47, -5354, 700, 1.55), (22.88, -5354, 712, 1.68),
        (22.92, 3600, -1700, 1.0), (23.35, 3150, -5100, .74), (24.16, 3150, -5150, .75), (25.1, SP[0], SP[1], 1.7),         # crane up to space
        (26.0, SP[0], SP[1], 2.6), (26.45, SP[0] + 100, SP[1] + 42, 2.6), (26.48, -5440, 730, 1.3), (28.31, -5440, 728, 1.32), (28.34, SP[0] + 100, SP[1] + 42, 2.6), (28.56, SP[0] - 330, SP[1] + 100, 2.3),
        (28.6, 10120, 900, 1.0), (30.9, 9900, 1080, 1.3), (32.03, 9760, 1210, 1.5), (32.05, -5288, 760, 1.5), (32.55, -5288, 752, 1.6),        # atmosphere
        (32.58, 3610, 1400, .95), (33.85, 3640, 1290, 1.32),                                       # dawn hill
        (34.25, H1X + 60, 1250, 1.05), (34.5, *H1WIN, 3.6),
        (34.52, -2220, 1380, 1.5), (35.05, -2235, 1390, 1.38),                                    # bedroom
        (35.35, CAL[0], CAL[1] + 40, 2.2), (37.0, CAL[0], CAL[1] + 60, 2.4),
        (37.4, -1990, 1400, 1.12), (38.5, -1990, 1390, 1.2),
        (38.88, -1990, 1390, 1.2), (38.9, -2257, 990, 2.6), (39.15, -2257, 990, 3.4),
        (39.17, *F1), (END, *F1)]
JUMPS = (10.42, 13.74, 16.34, 17.44, 18.19, 19.22, 21.47, 22.92, 26.48, 28.34, 28.6, 32.05, 32.58, 34.52, 38.9, 39.17)
def shake(t):
    s = 0.0
    for T, a in ((15.4, 14), (31.95, 22), (6.75, 6)):
        if 0 <= t - T < .35: s += a * (1 - (t - T) / .35)
    return s
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        k = shake(t); return CC.View(x + 2 * math.sin(t * .9) + k * math.sin(t * 61), y + 2 * math.sin(t * 1.1) + k * math.cos(t * 53), max(.7, z), 0)
CAM = Cam()

def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u, s=1.7): u = max(0.0, min(1.0, u)) - 1; return 1 + u * u * ((s + 1) * u + s)
def win(t, a, b, f=.25): return ease((t - a) / f) * (1 - ease((t - b) / f))
def rr(c, x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
def poly(c, pts, col, ol=6):
    A = Art(c, ol, OLC); A.poly(pts, H_(col) if isinstance(col, str) else col, smooth=False)
def mix(a, b, k): a, b = (H_(a) if isinstance(a, str) else a), (H_(b) if isinstance(b, str) else b); return tuple(x + (y - x) * k for x, y in zip(a, b))

# ------------------------------------------------ sky, stars, meteors
def dawn_k(t): return ease((t - 32.45) / .45) * (1 - ease((t - 33.95) / .35))
def sky_col(y, t):
    stops = [(-3600, "#04050b"), (-900, "#0b112f"), (700, "#1e2b5e"), (1800, "#4a5c95")]
    if y <= stops[0][0]: return H_(stops[0][1])
    for (y0, c0), (y1, c1) in zip(stops, stops[1:]):
        if y < y1: return mix(c0, c1, (y - y0) / (y1 - y0))
    return H_(stops[-1][1])
def sky(c, v, t):
    x0, x1 = v.x - 640 / v.z, v.x + 640 / v.z; y0, y1 = v.y - 1000 / v.z, min(GY + 40, v.y + 1000 / v.z)
    if y1 <= y0: return
    g = cairo.LinearGradient(x0, y0, x0, y1)
    for k in range(7): yy = y0 + (y1 - y0) * k / 6; g.add_color_stop_rgb(k / 6, *sky_col(yy, t))
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    d = dawn_k(t)
    if d > 0 and y1 > 0:
        gr = cairo.RadialGradient(4400, GY, 50, 4400, GY, 2300); gr.add_color_stop_rgba(0, 1, .72, .5, .7 * d); gr.add_color_stop_rgba(.45, .6, .55, .8, .4 * d); gr.add_color_stop_rgba(1, .3, .35, .7, 0)
        c.set_source(gr); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
        gb = cairo.LinearGradient(x0, GY - 900, x0, GY); gb.add_color_stop_rgba(0, 1, .6, .55, 0); gb.add_color_stop_rgba(1, 1, .72, .45, .55 * d); c.set_source(gb); c.rectangle(x0, GY - 900, x1 - x0, 900); c.fill()
    if y1 > 1000 and x0 < 2600:
        gr = cairo.LinearGradient(x0, GY - 500, x0, GY); gr.add_color_stop_rgba(0, 1, .7, .4, 0); gr.add_color_stop_rgba(1, 1, .7, .4, .22); c.set_source(gr); c.rectangle(x0, GY - 500, min(x1, 2900) - x0, 500); c.fill()
rng = np.random.default_rng(11)
STARS = np.column_stack([rng.uniform(-3000, 7600, 5600), rng.uniform(-7600, GY - 40, 5600), rng.uniform(1.2, 4.2, 5600), rng.uniform(0, 6.3, 5600)])
def adapt_k(t): return 1 - .55 * (1 - ease((t - 12.4) / 1.3)) if 12.3 < t < 13.74 else 1.0
def stars(c, v, t, k=1.0):
    k *= 1 - .8 * dawn_k(t)
    if k <= .02: return
    x0, x1 = v.x - 640 / v.z, v.x + 640 / v.z; y0, y1 = v.y - 1000 / v.z, v.y + 1000 / v.z
    sel = STARS[(STARS[:, 0] > x0) & (STARS[:, 0] < x1) & (STARS[:, 1] > y0) & (STARS[:, 1] < y1)]
    for x, y, r, ph in sel:
        a = k * (.55 + .45 * math.sin(t * 2.3 + ph)); c.set_source_rgba(1, 1, .96, a); c.new_path(); c.arc(x, y, r / max(1, v.z ** .5), 0, 6.3); c.fill()

def _meteor_list():
    R = np.random.default_rng(5); M = []
    def shower(ta, tb, rate, box, bright=1.0, radiant=RAD, wm=1.0):
        n = int((tb - ta) * rate)
        for i in range(n):
            t0 = ta + (tb - ta) * (i + R.uniform(0, 1)) / max(1, n); x = R.uniform(box[0], box[2]); y = R.uniform(box[1], box[3])
            a = math.atan2(y - radiant[1], x - radiant[0]) + R.uniform(-.1, .1)
            M.append((t0, R.uniform(.45, .8), x, y, math.cos(a), math.sin(a), R.uniform(260, 520), bright * R.uniform(.6, 1.0), wm))
    def hook(ta, tb):                                                                        # long thin streaks raining down from the north-east, all over the upper sky
        n = int((tb - ta) * 34)
        for i in range(n):
            t0 = ta + (tb - ta) * (i + R.uniform(0, 1)) / n; x = R.uniform(3200, 4150); y = R.uniform(480, 900)
            a = math.atan2(y - 150, x - 4600) + R.uniform(-.06, .06)
            M.append((t0, R.uniform(.55, .9), x, y, math.cos(a), math.sin(a), R.uniform(300, 520), R.uniform(.8, 1.0), 1.5))
    hook(-1.4, 2.4); hook(38.7, 40.6)
    shower(2.15, 3.95, 24.0, (3150, -250, 4250, 1050), 1.0, (4100, 1300), 1.3)   # the storm, as the counter climbs
    shower(3.9, 6.0, 6.0, (1600, 0, 4400, 1100), .9)
    shower(6.0, 9.0, 2.0, (900, 500, 2400, 1150), .8)                             # over the town
    shower(8.7, 9.5, 5.0, (3050, 500, 4200, 1300))                                # the hill
    shower(32.58, 33.2, 3.0, (3050, 300, 4300, 850), .7)                          # fading at dawn
    for t0 in (34.55, 34.85, 35.15, 37.4, 37.9, 38.3): M.append((t0, .6, BWIN[0] + 150, BWIN[1] - 160, -.8, .6, 300, 1.0, 1.2))
    shower(34.4, 39.2, 3.0, (BWIN[0] - 200, BWIN[1] - 190, BWIN[0] + 200, BWIN[1] + 190), .9, (BWIN[0] + 400, BWIN[1] + 260))   # past the bedroom window
    return M
METEORS = _meteor_list()
def meteor(c, x, y, dx, dy, L, u, b, z=1.0, wm=1.0):
    a = b * math.sin(math.pi * min(1, u)) ** .6
    hx, hy = x + dx * L * u * 1.6, y + dy * L * u * 1.6; tl = L * min(1, .3 + u)
    g = cairo.LinearGradient(hx, hy, hx - dx * tl, hy - dy * tl); g.add_color_stop_rgba(0, 1, 1, .95, a); g.add_color_stop_rgba(.25, .75, .85, 1, a * .6); g.add_color_stop_rgba(1, .6, .7, 1, 0)
    c.set_source(g); c.set_line_cap(1); c.set_line_width(9 * wm / max(1, z ** .4)); c.new_path(); c.move_to(hx, hy); c.line_to(hx - dx * tl, hy - dy * tl); c.stroke()
    glow(c, hx, hy, 46 * wm, "#dfe8ff", .8 * a); c.set_source_rgba(1, 1, 1, a); c.new_path(); c.arc(hx, hy, 7 * wm, 0, 6.3); c.fill()
    return hx, hy, a
def meteors(c, v, t, box=None):
    x0, x1 = v.x - 700 / v.z, v.x + 700 / v.z; y0, y1 = v.y - 1050 / v.z, v.y + 1050 / v.z
    hook_clip = 1010                                                                       # frame-1 streaks stay above the faces
    for (t0, d, x, y, dx, dy, L, b, wm) in METEORS:
        if not (t0 <= t < t0 + d): continue
        if box and not (box[0] < x < box[2] and box[1] < y < box[3]): continue
        if not box and not (x0 < x < x1 and y0 < y < y1): continue
        if wm == 1.5:
            c.save(); c.rectangle(x0 - 50, y0 - 50, x1 - x0 + 100, hook_clip - y0 + 50); c.clip(); meteor(c, x, y, dx, dy, L, (t - t0) / d, b, v.z, wm); c.restore()
        else: meteor(c, x, y, dx, dy, L, (t - t0) / d, b, v.z, wm)
FIREBALLS = [(-0.4, 1.15, 3990, 845, -.89, .46, 400, 2.2), (1.45, .9, 3150, 600, .8, .45, 460, 1.2)]
def fireballs(c, t):
    for t0, d, x, y, dx, dy, L, big in FIREBALLS:
        u = (t - t0) / d
        if not 0 <= u < 1: continue
        a = math.sin(math.pi * u) ** .5; hx, hy = x + dx * L * u, y + dy * L * u; tl = L * .55
        for w, al, col in ((46 * big, .18, (1, .6, .3)), (20 * big, .45, (1, .85, .55)), (8 * big, 1, (1, 1, .9))):
            g = cairo.LinearGradient(hx, hy, hx - dx * tl, hy - dy * tl); g.add_color_stop_rgba(0, *col, a * al); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.set_line_cap(1); c.set_line_width(w); c.new_path(); c.move_to(hx, hy); c.line_to(hx - dx * tl, hy - dy * tl); c.stroke()
        glow(c, hx, hy, 160 * big, "#ffd9a0", .85 * a); glow(c, hx, hy, 50 * big, "#ffffff", a)
def big_meteor(c, t):
    """3.95-5.95: one huge streak flying right to left across the sky; the camera follows it to the town."""
    u = (t - 3.95) / 2.0
    if not 0 <= u < 1: return
    hx, hy = 4500 - 3050 * u, 250 + 900 * u; dx, dy = -.959, .283; a = min(1, u / .08) * (1 - ease((u - .88) / .12)); tl = 1500
    for w, al, col in ((120, .16, (.6, .75, 1)), (50, .45, (.8, .9, 1)), (18, 1, (1, 1, .95))):
        g = cairo.LinearGradient(hx, hy, hx - dx * tl, hy - dy * tl); g.add_color_stop_rgba(0, *col, a * al); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.set_line_cap(1); c.set_line_width(w); c.new_path(); c.move_to(hx, hy); c.line_to(hx - dx * tl, hy - dy * tl); c.stroke()
    glow(c, hx, hy, 380, "#dfe8ff", .7 * a); glow(c, hx, hy, 110, "#ffffff", a)
def flash_k(t): return max([math.sin(math.pi * cl((t - t0) / d)) ** 2 * .5 for t0, d, *_ in FIREBALLS] + [0])

# ------------------------------------------------ town
HOUSES = [(80, 520, "#3d4258", "#2a2c3a", 1270), (H1X - 260, H1X + 330, "#4a4a5e", "#2e2a36", 1040), (1240, 1700, "#3e4a55", "#28303a", 1240), (1820, 2280, "#4a4252", "#2e2a34", 1150)]
LIT = {(0, 0), (2, 1), (3, 0)}
def town(c, t, x0, x1):
    for i, (a, b, col, roof, top) in enumerate(HOUSES):
        if b < x0 - 50 or a > x1 + 50: continue
        poly(c, [(a, top), (b, top), (b, GY), (a, GY)], col)
        poly(c, [(a - 30, top + 4), ((a + b) / 2, top - 230), (b + 30, top + 4)], roof)
        nw = 2; gap = (b - a) / nw
        for fl, wy in enumerate((top + 150, top + 420)):
            if wy + 170 > GY - 200: continue
            for j in range(nw):
                wx = a + gap * (j + .5)
                if i == 1 and fl == 0 and j == 1: continue
                lit = (i, j + fl) in LIT
                poly(c, [(wx - 62, wy), (wx + 62, wy), (wx + 62, wy + 160), (wx - 62, wy + 160)], "#e9b866" if lit else "#1c2238", 5)
                if lit: glow(c, wx, wy + 80, 160, "#ffcf7a", .22)
        poly(c, [((a + b) / 2 - 60, GY - 250), ((a + b) / 2 + 60, GY - 250), ((a + b) / 2 + 60, GY), ((a + b) / 2 - 60, GY)], "#2a2430", 5)
    if x0 < H1WIN[0] + 200 and x1 > H1WIN[0] - 200: house_window(c, t)
    c.set_source_rgb(*H_("#2b2e38")); c.rectangle(x0, GY, x1 - x0, 900); c.fill()
    c.set_source_rgb(*H_("#3a3d48")); c.rectangle(x0, GY, x1 - x0, 110); c.fill()
    for xx in range(int(x0) // 260 * 260, int(x1), 260): c.set_source_rgba(.85, .8, .6, .5); c.rectangle(xx, GY + 330, 120, 12); c.fill()
    for lx in (520, 1180, 1760, 2330):
        if x0 - 300 < lx < x1 + 300: P.street_light(c, lx, GY + 60, 2.3, on=True)
def house_window(c, t):
    x, y = H1WIN; w, h = 150, 190
    poly(c, [(x - w / 2 - 10, y - h / 2 - 10), (x + w / 2 + 10, y - h / 2 - 10), (x + w / 2 + 10, y + h / 2 + 10), (x - w / 2 - 10, y + h / 2 + 10)], "#cfc6b4", 5)
    g = cairo.LinearGradient(x, y - h / 2, x, y + h / 2); g.add_color_stop_rgb(0, .1, .12, .22); g.add_color_stop_rgb(1, .16, .18, .3); c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    for sx in (-1, 1): poly(c, [(x + sx * w / 2, y - h / 2), (x + sx * w * .22, y - h / 2), (x + sx * w * .3, y + h / 2), (x + sx * w / 2, y + h / 2)], "#4a5a78", 3)
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(5); c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.stroke()
def telescope(c, t):
    """Tripod telescope pointing up-right; eyepiece kept clear of his face."""
    A = Art(c, 6, OLC); ty = 1240
    for fx in (1500, 1690, 1610): A.poly([(1598, ty), (1606, ty), (fx + 7, NFY), (fx - 7, NFY)], H_("#3a3a42"), smooth=False)
    c.save(); c.translate(1600, ty - 10); c.rotate(-.62)
    A.poly([(-90, -30), (240, -40), (240, 40), (-90, 30)], H_("#d8d4cc"), smooth=False)
    A.poly([(240, -48), (290, -50), (290, 50), (240, 48)], H_("#3a3a42"), smooth=False)
    A.poly([(-130, -14), (-90, -16), (-90, 16), (-130, 14)], H_("#2a2a30"), smooth=False)
    c.restore()
def neighbour(c, t):
    if not 5.9 < t < 7.6: return
    acting.LIGHT = dict(x=1760, shade=.28, rim=(1, .82, .5), rim_a=.45, rim_w=5)
    telescope(c, t)
    if t < 6.78: act(c, "man", NEIGH, NX, NFY, 1.0, t, "unsure", dict(L=(20, 10, False), R=(105, 100, False)), 40, face="right")
    else: act(c, "man", NEIGH, NX, NFY, 1.0, t, "shocked" if t < 7.1 else "happy", POSE["POCKET"], 40, look_at=(1300, 600))
    acting.LIGHT = None
    k = win(t, 6.72, 7.6, .12)
    if k > 0:                                                                                # red X over the telescope
        s = back(min(1, (t - 6.72) / .18)) * .85; c.save(); c.translate(1680, 1160); c.scale(s, s); c.set_line_cap(1)
        for w, col in ((46, (1, 1, 1)), (30, (.85, .15, .12))):
            c.set_source_rgba(*col, k); c.set_line_width(w); c.move_to(-130, -130); c.line_to(130, 130); c.move_to(130, -130); c.line_to(-130, 130); c.stroke()
        c.restore()
def town_people(c, t):
    if 7.4 < t < 8.95:
        x = 2000 + 850 * ease((t - 7.45) / 1.3); acting.LIGHT = dict(x=x + 400, shade=.2, rim=(1, .82, .5), rim_a=.4, rim_w=5); SD.draw(c, "man", HERO, x, (t - 7.45) * 1.55, "walk", "idle", 1930)
        acting.LIGHT = None

# ------------------------------------------------ hill
TREES = [(4420, 1700, 1.1), (4600, 1730, 1.4)]
def hill(c, t, x0, x1):
    c.set_source_rgba(.95, .85, .6, .5)
    for i in range(40):
        lx = 2400 + i * 23 + (i * 37) % 17
        if lx < 3100: c.arc(lx, GY - 52 - (i * 13) % 20, 3, 0, 6.3); c.fill()
    d_ = dawn_k(t)
    if d_ > 0:                                                                                 # the sun coming up behind the far ridge
        sy = SUN[1] + 120 - 120 * ease((t - 32.7) / 1.1); glow(c, SUN[0], sy, 520, "#ffcf8a", .55 * d_); c.set_source_rgba(1, .86, .55, d_); c.arc(SUN[0], sy, 70, 0, 6.3); c.fill()
    far = mix("#1a2036", "#3a3a5a", .5 * dawn_k(t)); near = mix("#1f2a2a", "#34403a", .6 * dawn_k(t))
    c.set_source_rgb(*far); c.move_to(2300, GY); c.curve_to(2800, GY - 120, 3300, GY - 60, 3800, GY - 110); c.curve_to(4200, GY - 150, 4600, GY - 60, 5000, GY - 90); c.line_to(5000, GY + 60); c.line_to(2300, GY + 60); c.fill()
    for tx, ty, s in TREES: tree_sil(c, tx, ty, s, far)
    c.set_source_rgb(*near); c.move_to(2300, GY + 20); c.curve_to(2900, GY - 70, 3300, GY - 40, 3600, GY - 30); c.curve_to(3900, GY - 20, 4400, GY - 60, 5000, GY + 10); c.line_to(5000, 2900); c.line_to(2300, 2900); c.fill()
    c.set_source_rgba(.5, .6, .5, .25); c.set_line_width(3)
    for i in range(60):
        gx = 2350 + i * 45 + (i * 29) % 23; gy = GY + 120 + (i * 53) % 260
        for d in (-8, 0, 9): c.move_to(gx, gy); c.line_to(gx + d + 3 * math.sin(t * 1.3 + i), gy - 26); c.stroke()
    blanket(c, t)
def tree_sil(c, x, y, s, col):
    c.set_source_rgb(*col); c.rectangle(x - 10 * s, y - 120 * s, 20 * s, 130 * s); c.fill()
    for dx, dy, r in ((0, -230, 110), (-70, -170, 90), (70, -170, 90), (0, -320, 80)): c.arc(x + dx * s, y + dy * s, r * s, 0, 6.3); c.fill()
def blanket_k(t): return ease((t - 9.05) / .4) if 8.5 < t < 9.6 else 1.0
def blanket(c, t, air=False):
    """On the hill: laid flat. 8.75-9.05 your mate holds two corners and shakes it out (it billows in front of him), then it floats down flat."""
    k = blanket_k(t)
    if air != (k < 1): return
    flat_top = [(3330 + 550 * i / 4, 1915) for i in range(5)]; flat_bot = [(3930 - 650 * i / 4, 2010) for i in range(5)]
    held_top = [(HX - 300 + 600 * i / 4, 1335 + 40 * math.sin(math.pi * i / 4)) for i in range(5)]
    held_bot = [(HX + 280 - 570 * i / 4, 1700 + 45 * math.sin(t * 15 + i * 1.3)) for i in range(5)]
    top = [(h[0] + (f[0] - h[0]) * k, h[1] + (f[1] - h[1]) * k + 30 * math.sin(t * 13 + i) * (1 - k) * (k > 0)) for i, (h, f) in enumerate(zip(held_top, flat_top))]
    bot = [(h[0] + (f[0] - h[0]) * k, h[1] + (f[1] - h[1]) * k) for h, f in zip(held_bot, flat_bot)]
    pts = top + bot
    if k > .8: c.set_source_rgba(0, 0, 0, .25 * (k - .8) / .2); c.save(); c.translate(3600, 1955); c.scale(1, .2); c.arc(0, 0, 330, 0, 6.3); c.restore(); c.fill()
    A = Art(c, 5, OLC); A.poly(pts, H_("#6a4a4a"), smooth=k < 1)
    c.set_source_rgba(.85, .75, .6, .35); c.set_line_width(5)
    for j in range(1, 4): c.move_to(*top[j]); c.line_to(*bot[4 - j]); c.stroke()
    if k >= 1: A.poly([(3850, 1880), (3890, 1880), (3893, 1950), (3847, 1950)], H_("#c9c2b4"), smooth=False)

def hill_light(t):
    f = flash_k(t); d = dawn_k(t)
    rim = mix((.62, .76, 1), (1, .8, .55), max(f, .7 * d)); return dict(x=4300, shade=.34 - .12 * f - .1 * d, rim=rim, rim_a=.5 + .35 * f, rim_w=5)
def hill_people(c, t):
    acting.LIGHT = hill_light(t)
    if t < 2.3 or t > 39.1:                                                                   # frame 1 / loop
        tt = 0 if t > 39.1 else t
        act(c, "man", MATE, MX, MFY, .98, tt, "shocked", POSE["POINT_UP"], 2, look_at=(3900, 600))
        act(c, "man", HERO, HX, HFY, 1.0, tt, "happy" if 1.2 < tt < 2.3 else "shocked", POSE["CHEEKS"] if tt < 1.2 else POSE["HEART"], 1, look_at=(3850, 620))
    elif 8.6 < t < 9.6:                                                                      # you fling the blanket out; your sleepy mate trudges in behind
        act(c, "man", HERO, HX, HFY, 1.0, t, "happy", dict(L=(80, 80, False), R=(80, 80, False)) if t < 9.05 else (POSE["IDLE"] if t < 9.3 else POSE["HIPS"]), 1, look_at=(3600, 1900))
        u = ease((t - 8.7) / .75); mx = 4150 + (MX - 4150) * u
        if u < 1: c.save(); c.translate(mx, 0); c.scale(-1, 1); SD.draw(c, "man", MATE, 0, (t - 8.7) * 1.1, "walk", "tired", MFY); c.restore()
        else: act(c, "man", MATE, MX, MFY, .98, t, "tired", POSE["CROSS_LOW"], 2, look_at=(3500, 700))
    elif 32.55 < t < 34.3:
        st = t > 32.7 and t < 33.3
        act(c, "man", MATE, MX, MFY, .98, t, "tired" if t < 33.1 else "unsure", POSE["HIPS"] if t < 33.1 else POSE["POINT_UP"], 2, look_at=SUN)
        act(c, "man", HERO, HX, HFY, 1.0, t, "tired", dict(L=(150, 172, False), R=(20, 10, False)) if st else POSE["CROSS_LOW"], 1, look_at=SUN)
    acting.LIGHT = None

# ------------------------------------------------ overhead: the blanket seen from above
_R = np.random.default_rng(9)
BLADES = np.column_stack([_R.uniform(-6500, -3900, 2600), _R.uniform(-700, 2700, 2600), _R.uniform(-.6, .6, 2600), _R.uniform(14, 34, 2600), _R.uniform(0, 1, 2600)])
def ov_lift(t):                                                                               # 'lie back': they drop from sitting height onto the blanket
    return .14 * (1 - ease((t - 10.45) / .4)) if 10.4 < t < 10.9 else 0.0
def ov_flash(t):
    k = 0.0
    for T, d, a in ((16.3, .9, .9), (17.6, .5, .5), (32.0, .6, .9)):
        if T <= t < T + d: k = max(k, a * (1 - (t - T) / d))
    return k
def ov_world(c, t, v):
    x0, x1 = v.x - 700 / v.z, v.x + 700 / v.z; y0, y1 = v.y - 1050 / v.z, v.y + 1050 / v.z
    g = cairo.LinearGradient(x0, y0, x0, y1); g.add_color_stop_rgb(0, .1, .15, .14); g.add_color_stop_rgb(1, .12, .17, .15); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    sel = BLADES[(BLADES[:, 0] > x0) & (BLADES[:, 0] < x1) & (BLADES[:, 1] > y0) & (BLADES[:, 1] < y1)]
    c.set_line_cap(1); c.set_line_width(3)
    for x, y, a, L, s in sel:
        c.set_source_rgba(.32 + .2 * s, .42 + .18 * s, .38, .45); c.move_to(x, y); c.line_to(x + L * math.sin(a), y - L * math.cos(a)); c.stroke()
    c.save(); c.translate(*OV); c.rotate(OVR); c.translate(-OV[0], -OV[1])
    c.set_source_rgba(0, 0, 0, .3); rr(c, -5545, 495, -4825, 1545, 20); c.fill()                  # blanket + shadow
    A = Art(c, 6, OLC); A.poly([(-5560, 470), (-4840, 470), (-4840, 1520), (-5560, 1520)], H_("#6a4a4a"), smooth=False)
    c.set_source_rgba(.85, .75, .6, .3); c.set_line_width(7)
    for k in range(1, 6): c.move_to(-5560, 470 + k * 175); c.line_to(-4840, 470 + k * 175); c.stroke()
    c.set_source_rgba(.25, .12, .12, .35); c.set_line_width(26)
    for k in range(1, 4): c.move_to(-5560 + k * 180, 470); c.line_to(-5560 + k * 180, 1520); c.stroke()
    c.set_source_rgba(.85, .75, .6, .55); c.set_line_width(4)
    for k in range(37): fx = -5550 + k * 19.5; c.move_to(fx, 470); c.line_to(fx + 3, 440); c.move_to(fx, 1520); c.line_to(fx - 3, 1550); c.stroke()
    A.shape(lambda q: (q.move_to(-5470, 640), q.curve_to(-5470, 590, -4930, 590, -4930, 640), q.curve_to(-4930, 700, -5470, 700, -5470, 640), q.close_path()), H_("#8a9aa8"))   # rolled jacket under their heads
    c.set_source_rgba(0, 0, 0, .15); c.set_line_width(5)
    for k in range(4): c.move_to(-5400 + k * 140, 610); c.curve_to(-5390 + k * 140, 640, -5390 + k * 140, 650, -5400 + k * 140, 675); c.stroke()
    c.set_source_rgba(0, 0, 0, .12); c.set_line_width(10); c.move_to(-5500, 1400); c.curve_to(-5300, 1360, -5100, 1440, -4900, 1390); c.stroke()   # a fold
    compass(c, t)
    s = 1 + ov_lift(t); f = ov_flash(t)
    for x in (OHX, OMX):
        c.set_source_rgba(0, 0, 0, .28); c.save(); c.translate(x + 14, OFY - 400 * s + 16); c.scale(1, 3.2); c.arc(0, 0, 135 * s, 0, 6.3); c.restore(); c.fill()
    warm = 31.9 < t < 32.6
    acting.LIGHT = dict(x=-5200, shade=.3 - .2 * f, rim=mix((.62, .76, 1), (1, .7, .35) if warm else (1, 1, .9), f), rim_a=.35 + .5 * f, rim_w=4)
    ex_h, po_h, lk_h = "idle", dict(L=(145, 255, False), R=(145, 255, False)), (0, 0)
    if 12.3 <= t < 13.74: ex_h = "sleep" if 12.62 < t < 12.74 else "idle"
    elif 16.3 <= t < 17.44: ex_h, po_h, lk_h = "shocked", POSE["POINT_UP_L"], (-7, 4)
    elif 21.4 <= t < 22.95: ex_h, po_h, lk_h = "unsure", POSE["CHEEKS"], (5, 0)
    elif 26.4 <= t < 28.4: ex_h, po_h, lk_h = "unsure" if t < 27.3 else "shocked", dict(L=(150, 168, False), R=(20, 10, False)), (-8, -9)
    elif 31.9 <= t < 32.6: ex_h, po_h, lk_h = "shocked", POSE["CHEEKS"], (0, -6)
    elif 10.4 <= t < 12.3: ex_h, po_h, lk_h = "happy", dict(L=(145, 255, False), R=(145, 255, False)), (0, 0)
    ex_m, po_m, lk_m = "idle", POSE["HEART"], (0, 0)
    if 16.3 <= t < 17.44: ex_m, po_m, lk_m = "shocked", POSE["POINT_UP"], (-7, 4)
    elif 18.1 <= t < 19.3: ex_m, po_m, lk_m = "smug", POSE["HEART"], (-9, 0)
    elif 21.4 <= t < 22.95: ex_m, po_m, lk_m = "happy", POSE["IDLE"], (-9, 0)
    elif 26.4 <= t < 28.4: ex_m, po_m, lk_m = "idle", POSE["HEART"], (-9, -4)
    elif 31.9 <= t < 32.6: ex_m, po_m, lk_m = "shocked", POSE["HEART"], (0, -6)
    elif 10.4 <= t < 12.3: ex_m = "happy"
    act(c, "man", dict(HERO, look=lk_h), OHX, OFY - 852 * (s - 1) / 2, s, t, ex_h, po_h, 1, shadow_w=False)
    act(c, "man", dict(MATE, look=lk_m), OMX, OFY - 852 * (s - 1) / 2, .98 * s, t, ex_m, po_m, 2, shadow_w=False)
    acting.LIGHT = None
    if f > 0: glow(c, -5200, 700, 700, "#ffb070" if warm else "#dfe8ff", .3 * f)
    if 21.55 < t < 22.95: wish_card(c, t)
    c.restore()
    if 26.45 < t < 28.34:                                                                      # the grain on his fingertip, ringed like the speck
        glow(c, FT[0], FT[1] - 4, 40, "#fff2c0", .7); c.set_source_rgb(.95, .85, .6); c.arc(FT[0], FT[1] - 4, 10, 0, 6.3); c.fill(); star_icon(c, FT[0] + 9, FT[1] - 13, 7, .9)
        c.set_source_rgba(1, .82, .35, .95); c.set_line_width(4 / v.z * 1.6); c.arc(FT[0], FT[1] - 4, (60 + 14 * math.sin(t * 6)) / v.z * 1.4, 0, 6.3); c.stroke()
def compass(c, t):
    k = win(t, 11.15, 12.4, .25)
    if k <= 0: return
    x, y = OV; R = 530; ang = 3 * math.pi / 4 - 1.3 * (1 - ease((t - 11.2) / .75))
    c.set_source_rgba(1, .85, .45, .75 * k); c.set_line_width(8); c.set_dash([26, 16]); c.new_path(); c.arc(x, y, R, 0, 6.3); c.stroke(); c.set_dash([])
    for lab, off in (("N", -math.pi / 2), ("E", 0), ("S", math.pi / 2), ("W", math.pi)):
        a = ang + off; lx, ly = x + (R + 58) * math.cos(a), y + (R + 58) * math.sin(a)
        c.set_source_rgba(.04, .06, .15, .85 * k); c.arc(lx, ly, 46, 0, 6.3); c.fill(); text(c, lab, lx, ly + 18, 52, (1, .9, .6))
    a = ang - math.pi / 4; ax, ay = x + R * math.cos(a), y + R * math.sin(a); u = ease((t - 11.85) / .3)
    if u > 0:                                                                                # arrow from their feet to NE
        c.set_source_rgba(1, .85, .45, k); c.set_line_width(14); c.set_line_cap(1); c.move_to(x, OFY + 20); c.line_to(x + (ax - x) * u, OFY + 20 + (ay - 34 - OFY - 20) * u); c.stroke()
        if u > .95:
            c.move_to(ax, ay + 10); c.line_to(ax - 40, ay - 50); c.line_to(ax + 40, ay - 50); c.close_path(); c.fill()
            kk = back(min(1, (u - .95) / .05 if u < 1 else (t - 12.15) / .2 + 1)); c.save(); c.translate(ax, ay + 95); c.rotate(-OVR); c.scale(kk, kk)
            rr(c, -95, -55, 95, 55, 40); c.set_source_rgba(.04, .06, .15, .92); c.fill(); text(c, "NE", 0, 26, 74, (1, .85, .45)); c.restore()
def wish_card(c, t):
    k = back(min(1, (t - 21.55) / .25)); x, y = OHX + 60, 380
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .3); rr(c, -150, -70, 166, 84, 22); c.fill()
    rr(c, -160, -82, 156, 72, 22); c.set_source_rgb(.97, .95, .9); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    c.move_to(-20, 72); c.line_to(0, 108); c.line_to(22, 72); c.close_path(); c.set_source_rgb(.97, .95, .9); c.fill()
    text(c, "WISH #38:", 0, -24, 40, (.25, .2, .25)); text(c, "???", 0, 48, 64, (.85, .2, .18))
    c.restore()

# ------------------------------------------------ POV: looking straight up
POVM = []
def _pov():
    R = np.random.default_rng(21)
    POVM.append((15.1, 1.05, 4250, -2350, -.7, .71, 1100, 1.4, 3.3, 0))
    POVM.append((17.48, .62, 3180, -2150, .8, .6, 650, 1.0, 1.9, 0))
    ts = [19.45, 19.85, 20.15, 20.42, 20.62, 20.8, 20.95, 21.08, 21.19, 21.29, 21.37, 21.44]
    for i, t0 in enumerate(ts):
        a = R.uniform(.35, 1.2) * (1 if i % 2 else -1) + (0 if i % 2 else math.pi)
        POVM.append((t0, .62, R.uniform(3420, 3980), R.uniform(-2150, -1450), math.cos(a), math.sin(a) * .6, R.uniform(220, 330), 1.0, 1.7, i + 1))
_pov()
def pov_sky(c, t, v):
    if 13.74 < t < 15.1:                                                                      # a satellite drifting: the only thing moving
        u = (t - 13.74) / 1.36; sx, sy = 3260 + 330 * u, -1950 + 150 * u
        glow(c, sx, sy, 26, "#ffffff", .5); c.set_source_rgba(1, 1, 1, .95); c.arc(sx, sy, 5, 0, 6.3); c.fill()
    for (t0, d, x, y, dx, dy, L, b, wm, n) in POVM:
        u = (t - t0) / d
        if 0 <= u < 1: meteor(c, x, y, dx, dy, L, u, b, v.z, wm)
        if n and 0.35 <= u < 1.6:                                                               # a little wish star pops where it burned, then fades
            hx, hy = x + dx * L * .4 * 1.6, y + dy * L * .4 * 1.6; k = back(min(1, (u - .35) / .25)) * (1 - ease((u - 1.25) / .35))
            c.save(); c.translate(hx, hy); c.scale(k, k); glow(c, 0, 0, 70, "#ffd27a", .4); star_icon(c, 0, 0, 34, .95); c.restore()
def pov_m1_flash(t): return max(0, 1 - abs(t - 15.45) / .35) * .6 + max(0, 1 - abs(t - 17.8) / .25) * .3
def wishes_n(t):
    if t < 19.4: return 0
    n = sum(1 for (t0, d, *_r, nn) in POVM if nn and t >= t0 + .35 * d)
    if t > 21.0: n = max(n, min(37, 9 + int((t - 21.0) / .45 * 28)))
    return n

def earth_pos(t): return (EARTH0[0] + 260 * ease((t - 22.9) / 3.0), EARTH0[1])
def earth(c, t):
    x, y = earth_pos(t); R = 520
    glow(c, x, y, R * 1.35, "#6fa8ff", .35)
    g = cairo.RadialGradient(x - 160, y - 160, 40, x, y, R); g.add_color_stop_rgb(0, .32, .55, .85); g.add_color_stop_rgb(1, .1, .25, .55); c.set_source(g); c.arc(x, y, R, 0, 6.3); c.fill()
    c.save(); c.arc(x, y, R, 0, 6.3); c.clip(); sp = t * 30
    for (lx, ly, rx, ry, col, sd) in ((-170, -210, 250, 170, "#5f8a54", 1), (170, -320, 170, 100, "#6f8a5a", 2), (210, 80, 180, 240, "#8a7f52", 3), (-260, 190, 150, 200, "#5a7f50", 4)):
        cx_, cy_ = x + ((lx + sp + 600) % 1200) - 600, y + ly; rg = np.random.default_rng(sd)
        pts = [(cx_ + rx * math.cos(a_) * (1 + .28 * rg.uniform(-1, 1)), cy_ + ry * math.sin(a_) * (1 + .28 * rg.uniform(-1, 1))) for a_ in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        A = Art(c, 3, OLC); A.poly(pts, H_(col), smooth=True)
    c.set_source_rgba(1, 1, 1, .75); c.save(); c.translate(x, y - R * .93); c.scale(R * .55, R * .16); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_line_cap(1)
    for i in range(7):
        cy2 = y - 380 + i * 120; cx2 = x - 300 + ((i * 173 + sp * 1.4) % 600); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(16)
        c.move_to(cx2, cy2); c.curve_to(cx2 + 60, cy2 - 18, cx2 + 140, cy2 + 14, cx2 + 220, cy2 - 6); c.stroke()
    g = cairo.LinearGradient(x - R, y, x + R, y); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.55, 0, 0, 0, .05); g.add_color_stop_rgba(1, 0, 0, .05, .6); c.set_source(g); c.rectangle(x - R, y - R, 2 * R, 2 * R); c.fill()
    c.restore()
    c.set_source_rgba(.6, .8, 1, .55); c.set_line_width(10); c.arc(x, y, R + 6, 0, 6.3); c.stroke()
DUST = np.column_stack([np.random.default_rng(3).uniform(0, 1, 900), np.random.default_rng(4).normal(0, 1, 900), np.random.default_rng(6).uniform(1.5, 4, 900)])
def trail(c, t):
    ax, ay = ROCK; bx, by = 2300, -4720; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    for u, w, r in DUST:
        uu = (u + t * .01) % 1; spread = 60 + 300 * uu; px = ax + dx * uu + nx * w * spread; py = ay + dy * uu + ny * w * spread
        c.set_source_rgba(.95, .88, .75, .85 * (1 - .4 * uu)); c.new_path(); c.arc(px, py, r * 1.4, 0, 6.3); c.fill()
    c.set_line_cap(0)
    for k in range(14):
        w = 60 + k * 52; a = .028
        g = cairo.LinearGradient(ax, ay, bx, by); g.add_color_stop_rgba(0, .9, .82, .65, 0); g.add_color_stop_rgba(.12, .9, .82, .65, a); g.add_color_stop_rgba(.85, .9, .82, .65, a * .7); g.add_color_stop_rgba(1, .9, .82, .65, 0)
        c.set_source(g); c.set_line_width(w); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
def rock(c, t):
    x, y = ROCK; A = Art(c, 6, OLC); rot = t * .32
    c.set_line_cap(0)
    for k in range(10):
        g = cairo.LinearGradient(x, y, x + 900, y - 90); g.add_color_stop_rgba(0, .7, .8, 1, .035); g.add_color_stop_rgba(1, .7, .8, 1, 0); c.set_source(g)
        c.set_line_width(30 + k * 26); c.move_to(x + 60, y); c.line_to(x + 900, y - 90); c.stroke()
    c.save(); c.translate(x, y); c.rotate(rot)
    pts = [(220 * math.cos(a) * (1 + .18 * math.sin(3 * a + 1)), 150 * math.sin(a) * (1 + .2 * math.cos(2 * a))) for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)]
    A.poly(pts, H_("#5a5654"), smooth=True)
    for cx, cy, r in ((-60, -30, 34), (70, 20, 26), (10, 60, 18), (-110, 40, 16), (100, -50, 14)):
        c.set_source_rgba(0, 0, 0, .3); c.arc(cx, cy, r, 0, 6.3); c.fill(); c.set_source_rgba(1, 1, 1, .08); c.arc(cx - 4, cy - 4, r * .7, 0, 6.3); c.fill()
    c.restore()
def speck_pos(t): u = ease((t - 28.37) / .22); return (SP[0] - 520 * u, SP[1] + 160 * u)
def speck(c, t, v):
    if not 23.5 < t < 28.62: return
    x, y = speck_pos(t); hl = ease((t - 24.9) / .3); r = 7 / max(1, v.z ** .3) * 2.2
    glow(c, x, y, 40, "#fff2d0", .5 + .3 * hl)
    c.save(); c.translate(x, y); c.rotate(t * 1.7)
    pts = [(r * 1.4 * math.cos(a) * (1 + .3 * math.sin(3 * a)), r * math.sin(a) * (1 + .25 * math.cos(2 * a))) for a in np.linspace(0, 2 * math.pi, 9, endpoint=False)]
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgb(.92, .84, .7); c.fill(); c.restore()
    if hl > 0 and t < 28.4:                                                                   # the ring that singles it out
        c.set_source_rgba(1, .82, .35, .95 * hl); c.set_line_width(4 / v.z * 1.6); c.arc(x, y, (60 + 14 * math.sin(t * 6)) / v.z * 1.4, 0, 6.3); c.stroke()
    if t > 28.37:                                                                             # it shoots off toward Earth
        c.set_source_rgba(1, .95, .8, .7); c.set_line_width(5 / v.z * 1.6); c.move_to(x, y); c.line_to(x + 260, y - 80); c.stroke()
def sun_glow(c): glow(c, EARTH0[0] - 2600, EARTH0[1] + 200, 1600, "#fff1c8", .45)

# ------------------------------------------------ atmosphere: the speck hits our air
_A = np.random.default_rng(31)
ASTARS = np.column_stack([_A.uniform(8700, 11300, 500), _A.uniform(-700, 1600, 500), _A.uniform(1.2, 3.6, 500)])
SPEEDL = np.column_stack([_A.uniform(-1, 1, 40), _A.uniform(0, 1, 40), _A.uniform(120, 360, 40)])
def atm_pos(t): u = (t - 28.6) / 3.3; return (10650 - 1150 * u, 300 + 1050 * u)
def heat(t): return ease((t - 30.6) / .8) * .5 + ease((t - 31.38) / .35) * .5
def atm(c, t, v):
    x0, x1 = v.x - 700 / v.z, v.x + 700 / v.z; y0, y1 = v.y - 1050 / v.z, v.y + 1050 / v.z
    g = cairo.LinearGradient(x0, y0, x0, y1); g.add_color_stop_rgb(0, .01, .015, .04); g.add_color_stop_rgb(1, .03, .05, .12); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    for x, y, r in ASTARS:
        if x0 < x < x1 and y0 < y < y1: c.set_source_rgba(1, 1, .96, .8); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    px, py = PL
    gr = cairo.RadialGradient(px, py, PR - 30, px, py, PR + 300); gr.add_color_stop_rgba(0, .55, .8, 1, 1); gr.add_color_stop_rgba(.12, .4, .7, 1, .75); gr.add_color_stop_rgba(.5, .2, .45, 1, .3); gr.add_color_stop_rgba(1, .1, .3, .9, 0)
    c.set_source(gr); c.new_path(); c.arc(px, py, PR + 300, 0, 6.3); c.fill()
    gp = cairo.RadialGradient(px - 400, py - 1500, 100, px, py, PR); gp.add_color_stop_rgb(0, .2, .45, .75); gp.add_color_stop_rgb(1, .06, .16, .36); c.set_source(gp); c.new_path(); c.arc(px, py, PR, 0, 6.3); c.fill()
    c.save(); c.new_path(); c.arc(px, py, PR, 0, 6.3); c.clip()
    sp = t * 25
    for (lx, ly, rx, ry, col, sd) in ((-420, -1210, 330, 110, "#5f8a54", 1), (260, -1240, 260, 90, "#7a7a4e", 2), (700, -1050, 240, 120, "#5a7f50", 3), (-900, -980, 260, 140, "#6f8a5a", 4)):
        cx_, cy_ = px + lx + sp, py + ly; rg = np.random.default_rng(sd)
        pts = [(cx_ + rx * math.cos(a_) * (1 + .25 * rg.uniform(-1, 1)), cy_ + ry * math.sin(a_) * (1 + .25 * rg.uniform(-1, 1))) for a_ in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        A = Art(c, 3, OLC); A.poly(pts, H_(col), smooth=True)
    for i in range(14):                                                                        # soft cloud swirls
        rg = np.random.default_rng(40 + i); cx_ = px - 1000 + rg.uniform(0, 2000) + sp * 1.3; cy_ = py - PR + 40 + rg.uniform(0, 380)
        c.set_source_rgba(1, 1, 1, .5); c.save(); c.translate(cx_, cy_); c.scale(rg.uniform(90, 200), rg.uniform(18, 38)); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.restore()
    c.set_source_rgba(.8, .93, 1, .95); c.set_line_width(5); c.new_path(); c.arc(px, py, PR + 3, 0, 6.3); c.stroke()
    if t > 31.98: return
    x, y = atm_pos(t); dx, dy = -.739, .674; h = heat(t)
    c.set_line_cap(1)
    for a_, p, L in SPEEDL:
        q = (p + t * 2.2) % 1; ox = x + 480 * a_ * dy + (q - .5) * -900 * dx; oy = y - 480 * a_ * dx + (q - .5) * -900 * dy
        c.set_source_rgba(.8, .9, 1, .28 * (1 - abs(q - .5) * 2)); c.set_line_width(4); c.move_to(ox, oy); c.line_to(ox - dx * L, oy - dy * L); c.stroke()
    if h > 0:
        tl = 120 + 900 * h
        for w, al, col in ((90 * h + 20, .25, (1, .45, .15)), (40 * h + 10, .55, (1, .75, .35)), (14, .95, (1, 1, .85))):
            g = cairo.LinearGradient(x, y, x - dx * tl, y - dy * tl); g.add_color_stop_rgba(0, *col, al * min(1, h * 2)); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.set_line_width(w); c.new_path(); c.move_to(x, y); c.line_to(x - dx * tl, y - dy * tl); c.stroke()
        glow(c, x, y, 120 + 260 * h, "#ffb060", .8 * h)
    else: glow(c, x, y, 90, "#e8eeff", .35)
    c.save(); c.translate(x, y); c.rotate(t * 3)
    pts = [(85 * math.cos(a) * (1 + .3 * math.sin(3 * a)), 60 * math.sin(a) * (1 + .25 * math.cos(2 * a))) for a in np.linspace(0, 2 * math.pi, 9, endpoint=False)]
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgb(*mix((.72, .66, .6), (1, .95, .8), h)); c.fill_preserve()
    c.set_source_rgba(.17, .14, .19, 1 - h); c.set_line_width(6); c.stroke(); c.restore()
    glow(c, x + dx * 70, y + dy * 70, 110, "#d8e8ff" if h < .3 else "#fff0c0", .55 + .4 * h)                     # the front edge glowing as it rams the air

def white_k(t): return ease((t - 31.85) / .1) * (1 - ease((t - 31.98) / .14))

# ------------------------------------------------ bedroom
def bedroom(c, t):
    g = cairo.LinearGradient(BR0, 300, BR0, FY); g.add_color_stop_rgb(0, .16, .18, .3); g.add_color_stop_rgb(1, .22, .24, .36); c.set_source(g); c.rectangle(BR0, -600, BR1 - BR0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#2c2a34")); c.rectangle(BR0, FY, BR1 - BR0, 1000); c.fill()
    x, y = BWIN; w, h = 430, 390
    poly(c, [(x - w / 2 - 18, y - h / 2 - 18), (x + w / 2 + 18, y - h / 2 - 18), (x + w / 2 + 18, y + h / 2 + 18), (x - w / 2 - 18, y + h / 2 + 18)], "#c9c0ae", 6)
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    g = cairo.LinearGradient(x, y - h / 2, x, y + h / 2); g.add_color_stop_rgb(0, .07, .09, .22); g.add_color_stop_rgb(1, .2, .26, .5); c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    for sx, sy, r in ((-150, -120, 2.5), (-60, -150, 2), (40, -90, 3), (130, -140, 2.2), (170, -40, 2), (-120, -20, 2.4), (80, 10, 2), (-30, -60, 1.8)):
        c.set_source_rgba(1, 1, .95, .85); c.arc(x + sx, y + sy, r, 0, 6.3); c.fill()
    c.set_source_rgba(.06, .07, .12, 1); c.move_to(x - w / 2, y + 120); c.curve_to(x - 100, y + 80, x + 60, y + 130, x + w / 2, y + 90); c.line_to(x + w / 2, y + h / 2); c.line_to(x - w / 2, y + h / 2); c.fill()
    v = CC.View(x, y, 1, 0); meteors(c, v, t, (x - w / 2, y - h / 2, x + w / 2, y + h / 2)); c.restore()
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(7); c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.stroke()
    for sx in (-1, 1): poly(c, [(x + sx * (w / 2 + 70), y - h / 2 - 50), (x + sx * w * .36, y - h / 2 - 50), (x + sx * w * .46, y + h / 2 + 60), (x + sx * (w / 2 + 80), y + h / 2 + 60)], "#4a5878", 5)
    poly(c, [(x - w / 2 - 110, y - h / 2 - 62), (x + w / 2 + 110, y - h / 2 - 62), (x + w / 2 + 110, y - h / 2 - 46), (x - w / 2 - 110, y - h / 2 - 46)], "#6a5a4a", 4)
    c.save(); g = cairo.LinearGradient(x, y + h / 2, x + 120, FY); g.add_color_stop_rgba(0, .7, .8, 1, .16); g.add_color_stop_rgba(1, .7, .8, 1, 0); c.set_source(g)
    c.move_to(x - w / 2, y + h / 2); c.line_to(x + w / 2, y + h / 2); c.line_to(x + w / 2 + 160, FY); c.line_to(x - w / 2 + 160, FY); c.fill(); c.restore()
    poly(c, [(-2590, FY - 260), (-2430, FY - 260), (-2430, FY), (-2590, FY)], "#4a3a30", 5)
    poly(c, [(-2575, FY - 350), (-2445, FY - 350), (-2445, FY - 262), (-2575, FY - 262)], "#22252e", 4)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(46); c.set_source_rgb(1, .35, .3); c.move_to(-2572, FY - 290); c.show_text("11:30"); glow(c, -2510, FY - 305, 90, "#ff5040", .2)
    poster(c); calendar(c, t); drawers(c); bed(c)
def drawers(c):
    poly(c, [(-1370, 1450), (-1030, 1450), (-1030, FY), (-1370, FY)], "#5a4636", 5)
    for k in range(3):
        poly(c, [(-1350, 1475 + k * 108), (-1050, 1475 + k * 108), (-1050, 1565 + k * 108), (-1350, 1565 + k * 108)], "#6a5444", 4)
        c.set_source_rgb(.85, .78, .6); c.arc(-1200, 1520 + k * 108, 9, 0, 6.3); c.fill()
    poly(c, [(-1150, 1370), (-1080, 1370), (-1090, 1450), (-1140, 1450)], "#a8603e", 4)                # plant pot
    A = Art(c, 4, OLC)
    for dx, dy, r in ((-20, -40, 34), (20, -55, 30), (0, -80, 28)): A.ell(-1115 + dx, 1380 + dy, r, r * .7, H_("#4f7a4a"))
    poly(c, [(-1330, 1400), (-1220, 1400), (-1220, 1450), (-1330, 1450)], "#2e3346", 4)                # a stack of books
def poster(c):
    poly(c, [(-2780, 820), (-2600, 820), (-2600, 1080), (-2780, 1080)], "#2a3048", 5)
    c.set_source_rgba(1, .85, .5, .8); c.set_line_width(4); c.move_to(-2760, 880); c.line_to(-2640, 1000); c.stroke(); c.arc(-2640, 1000, 8, 0, 6.3); c.fill()
def bed(c):
    poly(c, [(-2420, FY - 540), (-2380, FY - 540), (-2380, FY), (-2420, FY)], "#4a3a2e", 5)
    poly(c, [(-1760, FY - 380), (-1725, FY - 380), (-1725, FY), (-1760, FY)], "#4a3a2e", 5)
    poly(c, [(-2380, FY - 180), (-1760, FY - 180), (-1760, FY - 110), (-2380, FY - 110)], "#5a4636", 5)
    poly(c, [(-2380, FY - 262), (-1760, FY - 262), (-1760, FY - 180), (-2380, FY - 180)], "#d9d4ca", 5)
    for lx in (-2370, -1782): poly(c, [(lx, FY - 110), (lx + 22, FY - 110), (lx + 22, FY), (lx, FY)], "#4a3a2e", 4)
    A = Art(c, 5, OLC); A.ell(-2290, FY - 298, 86, 40, H_("#ece6da"))
def yank_k(t): return ease((t - 37.95) / .32)
def sleeper(c, t):
    """Your mate asleep: head on the pillow; on the yank he jolts up, eyes wide."""
    yk = yank_k(t); rot = -.45 + .22 * yk; ex = "shocked" if t > 38.0 else "sleep"
    c.save(); c.rectangle(-2440, FY - 800, 720, 560); c.clip(); c.translate(-2098 - 20 * yk, FY + 53 - 30 * yk); c.rotate(rot); person(c, "man", MATE_BED, 0, 0, .64, ex, "front", None); c.restore()
    if yk <= 0: duvet(c, t)
    if yk < .5: A = Art(c, 6, OLC); b = 5 * math.sin(t * 1.5); A.shape(lambda q: (q.move_to(-2262, FY - 292), q.curve_to(-2235, FY - 330 - b, -2215, FY - 345 - b, -2200, FY - 352 - b), q.line_to(-2196, FY - 175), q.line_to(-2268, FY - 175), q.close_path()), H_("#d9d4ca"))
def duvet(c, t):
    yk = yank_k(t); dk = ease((t - 38.4) / .25); A = Art(c, 6, OLC); b = 5 * math.sin(t * 1.5) * (1 - yk)
    P0 = [(-2262, FY - 292), (-2150, FY - 420 - b), (-1900, FY - 425 - b), (-1770, FY - 360), (-1762, FY - 175), (-2268, FY - 175)]
    P1 = [(-2030, FY - 300), (-1960, FY - 420), (-1860, FY - 520), (-1800, FY - 540), (-1770, FY - 380), (-2040, FY - 180)]     # taut from the bed to his hand
    P2 = [(-2010, FY - 40), (-1950, FY - 130), (-1830, FY - 140), (-1790, FY - 80), (-1780, FY + 30), (-2030, FY + 30)]         # heap on the floor
    Q = [(a[0] + (b_[0] - a[0]) * yk, a[1] + (b_[1] - a[1]) * yk) for a, b_ in zip(P0, P1)]
    if dk > 0: Q = [(a[0] + (b_[0] - a[0]) * dk, a[1] + (b_[1] - a[1]) * dk) for a, b_ in zip(Q, P2)]
    A.shape(lambda q: (q.move_to(*Q[0]), q.curve_to(*Q[1], *Q[2], *Q[3]), q.line_to(*Q[4]), q.line_to(*Q[5]), q.close_path()), H_("#55657e"))

MONTHS = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST"]
def month_i(t):
    if t < 35.85: return 0.0
    return min(7.0, (t - 35.85) / .065)
def cal_page(c, t, m):
    x, y = CAL; w2, h0, h1 = 170, 200, 190
    poly(c, [(x - w2, y - h0), (x + w2, y - h0), (x + w2, y + h1), (x - w2, y + h1)], "#e8e2d4", 5)
    hdr = mix("#8a4a3a", "#c07a2a", m / 7); poly(c, [(x - w2, y - h0), (x + w2, y - h0), (x + w2, y - 130), (x - w2, y - 130)], hdr, 5)
    text(c, MONTHS[m], x, y - 150, 40, H_("#f4ecdc"))
    hot = {2} if m == 0 else ({11, 12} if m == 7 else set())
    for k in range((31, 28, 31, 30, 31, 30, 31, 31)[m]):
        cx, cy = x - 140 + (k % 7) * 47, y - 104 + (k // 7) * 58
        if k in hot and m == 7:
            lk = ease((t - 36.45) / .2); c.set_source_rgba(1, .82, .4, .7 * lk); rr(c, cx - 3, cy - 5, cx + 42, cy + 50, 8); c.fill(); star_icon(c, cx + 20, cy + 32, 12 * back(lk), lk)
        c.set_source_rgba(.3, .27, .3, .9); c.select_font_face("Poppins", 0, 1); c.set_font_size(18); c.move_to(cx + 2, cy + 14); c.show_text(str(k + 1))
        if k in hot and m == 0:
            c.set_source_rgba(.85, .15, .12, .95); c.set_line_width(5); c.save(); c.translate(cx + 18, cy + 22); c.scale(1, .85); c.arc(0, 0, 30, 0, 6.3); c.restore(); c.stroke()
def calendar(c, t):
    x, y = CAL; mi = month_i(t); m = int(mi); fl = mi - m if m < 7 else 0
    if fl > 0:                                                                                 # next month underneath, this page lifting off the top
        cal_page(c, t, m + 1); c.save(); c.translate(x, y - 200); c.scale(1, max(.02, 1 - fl)); c.translate(-x, -(y - 200)); cal_page(c, t, m); c.restore()
    else: cal_page(c, t, m)
    c.set_source_rgba(.3, .3, .32, 1); c.arc(x, y - 214, 10, 0, 6.3); c.fill()

def star_icon(c, x, y, r, a=1.0):
    c.save(); c.translate(x, y); c.new_path()
    for i in range(10): rad = r if i % 2 == 0 else r * .45; an = -math.pi / 2 + i * math.pi / 5; (c.line_to if i else c.move_to)(rad * math.cos(an), rad * math.sin(an))
    c.close_path(); c.set_source_rgba(1, .86, .35, a); c.fill_preserve(); c.set_source_rgba(.4, .25, .1, a); c.set_line_width(2); c.stroke(); c.restore()
def bedroom_people(c, t):
    acting.LIGHT = dict(x=BWIN[0] + 200, shade=.3, rim=(.6, .75, 1), rim_a=.4, rim_w=4)
    sleeper(c, t)
    if 37.1 < t < 39.2:
        u = ease((t - 37.12) / .62); hx = -1360 + (-1700 + 1360) * u
        if u < 1: c.save(); c.translate(hx, 0); c.scale(-1, 1); SD.draw(c, "man", HERO, 0, (t - 37.12) * 1.4, "walk", "idle", FY + 40); c.restore()
        else:
            pose = dict(L=(20, 10, False), R=(55, 48, False)) if t < 37.98 else (dict(L=(20, 10, False), R=(60, 105, False)) if t < 38.4 else dict(L=(20, 10, False), R=(122, 128, False)))
            act(c, "man", HERO, -1700, FY + 40, 1.0, t, "smug" if t < 38.4 else "idle", pose, 1, face="left")
            if yank_k(t) > 0: duvet(c, t)
    acting.LIGHT = None

# ------------------------------------------------ world
def world(c, t, v):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z
    if lo < BR1 and hi > BR0 and 34.4 < t < 39.2:
        bedroom(c, t); bedroom_people(c, t); return
    if -6600 < v.x < -3800: ov_world(c, t, v); return
    if v.x > 8600: atm(c, t, v); return
    sky(c, v, t); stars(c, v, t, adapt_k(t))
    if v.y < -2000:
        sun_glow(c); trail(c, t); earth(c, t); rock(c, t); speck(c, t, v); return
    meteors(c, v, t); fireballs(c, t); big_meteor(c, t); pov_sky(c, t, v)
    if hi > 2300 and lo < 5000: hill(c, t, lo, hi)
    if lo < 2700: town(c, t, lo, min(hi, 2700))
    if hi > 2300 and lo < 5000: hill_people(c, t); blanket(c, t, air=True)
    neighbour(c, t); town_people(c, t)
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI (screen space, drawn after the blur)
def pov_grass(c, t):
    """Lying on your back: grass blades poke into the bottom corners of the view."""
    c.set_line_cap(1)
    for side in (0, 1):
        for i in range(26):
            bx = (i * 23 + (i * 37) % 19) if side == 0 else 1080 - (i * 23 + (i * 41) % 17); h = 140 + (i * 53) % 240; sw = 14 * math.sin(t * 1.4 + i)
            c.set_source_rgba(.03, .05, .05, .95); c.set_line_width(12 - (i % 4) * 2); c.move_to(bx, 1940)
            c.curve_to(bx + sw * .3, 1920 - h * .4, bx + sw, 1920 - h * .8, bx + sw * 1.6 + (18 if side == 0 else -18), 1920 - h); c.stroke()
def watch_pov(c, t):
    if not 9.48 <= t < 10.42: return
    k = ease((t - 9.48) / .18); oy = 260 * (1 - k)
    c.set_source_rgba(0, 0, 0, .25); c.paint()
    a = 1.0; ox, oy0 = 520, 980 + oy; sk = H_("#d9a07c"); OL_ = (.17, .14, .19)
    c.save(); c.translate(ox, oy0); c.scale(1.35, 1.35); c.rotate(a)
    c.set_source_rgb(*_mute(HERO["top"], 1, .85)); c.move_to(170, -105); c.line_to(1300, -150); c.line_to(1300, 150); c.line_to(170, 105); c.close_path(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*sk); rr(c, -40, -72, 190, 72, 40); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()          # forearm
    c.set_source_rgb(*sk); rr(c, -190, -80, -20, 80, 36); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()                                         # fist
    for k_ in range(4): c.set_source_rgb(*sk); rr(c, -232, -78 + k_ * 40, -150, -42 + k_ * 40, 18); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()   # curled fingers
    c.set_source_rgb(*sk); c.save(); c.translate(-120, -82); c.rotate(-.3); c.scale(1.6, .7); c.arc(0, 0, 30, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()   # thumb
    c.set_source_rgb(.12, .12, .14); c.rectangle(40, -80, 70, 160); c.fill()                                                  # strap
    c.restore()
    wx, wy = ox + 100 * math.cos(a), oy0 + 100 * math.sin(a); c.save(); c.translate(wx, wy); c.scale(1.3, 1.3); c.translate(-wx, -wy)
    c.set_source_rgba(0, 0, 0, .35); rr(c, wx - 120 + 10, wy - 100 + 12, wx + 120 + 10, wy + 100 + 12, 40); c.fill()
    rr(c, wx - 120, wy - 100, wx + 120, wy + 100, 40); c.set_source_rgb(.1, .1, .12); c.fill_preserve(); c.set_source_rgba(.65, .65, .7, 1); c.set_line_width(6); c.stroke()
    rr(c, wx - 98, wy - 78, wx + 98, wy + 78, 28); c.set_source_rgb(.02, .05, .08); c.fill()
    s = "11:59" if t < 9.8 else "12:00"; col = (.55, .85, 1) if t < 9.8 else (1, .85, .45)
    if 9.8 <= t < 9.95: col = (1, 1, 1)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(76); e = c.text_extents(s); c.set_source_rgb(*col); c.move_to(wx - e[2] / 2 - e[0], wy + 12); c.show_text(s)
    c.set_font_size(30); e = c.text_extents("AM"); c.move_to(wx - e[2] / 2 - e[0], wy + 56); c.show_text("PM" if t < 9.8 else "AM")
    if t >= 9.8: glow(c, wx, wy, 220, "#ffd27a", .25 * (1 - ease((t - 10.0) / .3)))
    c.restore()
def pointing_hand(c, t):
    """Your mate's arm comes into the POV from the bottom right, finger on the streak."""
    if not 17.5 < t < 18.2: return
    k = ease((t - 17.5) / .18); dx = 420 * (1 - k); OL_ = (.17, .14, .19); sk = H_("#8d5a3b")
    c.save(); c.translate(860 + dx, 1230 + dx * .6); c.rotate(-2.3)
    c.set_source_rgb(*_mute(MATE["top"], 1, .9)); rr(c, -900, -95, -70, 95, 40); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()   # sleeve
    c.set_source_rgb(*sk); rr(c, -110, -70, 40, 70, 34); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()                                               # fist
    c.set_source_rgb(*sk); rr(c, 0, -68, 175, -26, 21); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()                                                 # index finger
    c.set_source_rgba(*OL_, .6); c.set_line_width(4)
    for yy in (-14, 14, 42): c.move_to(10, yy); c.line_to(38, yy); c.stroke()                                                                                       # curled fingers
    c.set_source_rgb(*sk); c.save(); c.translate(-30, 70); c.scale(1.5, .8); c.arc(0, 0, 30, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()   # thumb
    c.restore()

def timer_ring(c, t):
    if not 12.35 < t < 13.74: return
    k = ease((t - 12.35) / .2); u = ease((t - 12.45) / 1.15); x, y, R = 200, 330, 105
    c.save(); c.translate(x, y); c.scale(back(min(1, (t - 12.35) / .25)), back(min(1, (t - 12.35) / .25)))
    c.set_source_rgba(.04, .06, .15, .9 * k); c.arc(0, 0, R + 18, 0, 6.3); c.fill()
    c.set_source_rgba(1, .82, .35, k); c.move_to(0, 0); c.arc(0, 0, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * u + 1e-3); c.close_path(); c.fill()
    c.set_source_rgba(.04, .06, .15, 1); c.arc(0, 0, R - 26, 0, 6.3); c.fill()
    text(c, "30", 0, 10, 62, (1, 1, 1)); text(c, "MIN", 0, 54, 28, (1, .85, .5)); c.restore()
def gauge(c, t):
    if not 28.9 < t < 31.9: return
    k = ease((t - 28.9) / .2) * (1 - ease((t - 31.7) / .2)); x, y, R = 800, 1250, 140
    v = min(1.0, back(min(1, (t - 28.95) / .4))) * 40 + .6 * math.sin(t * 40)
    c.set_source_rgba(.04, .06, .15, .9 * k); c.new_path(); c.arc(x, y, R + 22, math.pi, 2 * math.pi); c.close_path(); c.fill()
    c.set_line_width(4)
    for i in range(11):
        an = math.pi + i * math.pi / 10; c.set_source_rgba(1, 1, 1, .8 * k); c.move_to(x + (R - 22) * math.cos(an), y + (R - 22) * math.sin(an)); c.line_to(x + R * math.cos(an), y + R * math.sin(an)); c.stroke()
    an = math.pi + math.pi * v / 50; c.set_source_rgba(1, .35, .25, k); c.set_line_width(9); c.set_line_cap(1); c.move_to(x, y); c.line_to(x + (R - 12) * math.cos(an), y + (R - 12) * math.sin(an)); c.stroke()
    c.set_source_rgba(1, 1, 1, k); c.arc(x, y, 12, 0, 6.3); c.fill()
    c.save(); c.translate(x, y + 0); text(c, "40" if v > 39.4 else f"{int(round(v))}", -60, -30, 44, (1, .85, .45)); c.restore()
def magnifier(c, t):
    if not 26.75 < t < 28.25: return
    k = back(min(1, (t - 26.75) / .3)) * (1 - ease((t - 28.05) / .2)); x, y, R = 330, 470, 175
    v = CAM(t); gx, gy = (FT[0] - v.x) * v.z + 540, (FT[1] - 4 - v.y) * v.z + 960
    c.set_source_rgba(1, .82, .35, .9 * min(1, k)); c.set_line_width(5); c.set_dash([14, 10]); c.move_to(gx, gy - 50); c.line_to(x - 30, y + R * min(1, k)); c.stroke(); c.set_dash([])
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .35); c.arc(10, 14, R + 14, 0, 6.3); c.fill()
    c.save(); c.arc(0, 0, R, 0, 6.3); c.clip()
    g = cairo.LinearGradient(0, -R, 0, R); g.add_color_stop_rgb(0, .86, .8, .7); g.add_color_stop_rgb(1, .7, .62, .52); c.set_source(g); c.paint()
    sk = (.85, .62, .48); c.set_source_rgb(*sk); c.save(); c.translate(0, 150); c.scale(1, 1.25); c.arc(0, 0, 135, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.6, .4, .3, .5); c.set_line_width(3)
    for i in range(7): c.save(); c.translate(0, 135); c.scale(1, .6); c.arc(0, 0, 28 + i * 20, math.pi * 1.1, math.pi * 1.9); c.restore(); c.stroke()
    c.set_source_rgb(.83, .72, .5); c.save(); c.translate(0, -2); c.rotate(.5); c.new_path()
    for i in range(8): an = i * math.pi / 4; r = 24 * (1 + .25 * math.sin(3 * an)); (c.line_to if i else c.move_to)(r * math.cos(an), r * math.sin(an))
    c.close_path(); c.fill_preserve(); c.set_source_rgba(.4, .3, .2, 1); c.set_line_width(2); c.stroke(); c.restore()
    c.restore()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(10); c.arc(0, 0, R, 0, 6.3); c.stroke(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(3); c.arc(0, 0, R + 6, 0, 6.3); c.stroke()
    c.restore()

def next_week(c, t):
    if not .55 < t < 1.6: return
    k = cl((t - .56) / .15) * (1 - ease((t - 1.4) / .2)); tag(c, 540, 470, "NEXT WEEK", k, 60, "#ffffff")
    u = ease((t - .62) / .18)
    if u > 0: c.set_source_rgba(.9, .15, .12, k); c.set_line_width(12); c.set_line_cap(1); c.move_to(340, 452); c.line_to(340 + 400 * u, 452); c.stroke()
def labels(c, t):
    if 2.5 < t < 3.95:
        n = int(100 * ease((t - 2.3) / .45)); tag(c, 540, 330, f"UP TO {n} AN HOUR", cl((t - 2.55) / .25), 62, "#ffcf6a")
    if 6.8 < t < 7.42: tag(c, 790, 730, "NO TELESCOPE", cl((t - 6.82) / .2), 64, "#ffffff")
    if 19.4 < t < 21.47:
        n = wishes_n(t); tag(c, 540, 300, f"WISHES: {n}", cl((t - 19.45) / .2), 62, "#ffcf6a")
    if 24.95 < t < 26.45: tag(c, 540, 300, "SPACE DUST", cl((t - 25.0) / .25), 66, "#ffffff")
    if 26.6 < t < 28.25: tag(c, 540, 200, "GRAIN OF SAND", cl((t - 26.6) / .25), 64, "#f4e3c0")
    if 34.55 < t < 35.15: tag(c, 540, 300, "EARLIER TONIGHT", cl((t - 34.57) / .2), 60, "#ffffff")
def adapt_veil(c, t):
    if 12.3 < t < 13.74:
        a = .5 * (1 - ease((t - 12.45) / 1.15)); c.set_source_rgba(0, 0, .02, a); c.paint()
def pov_flash(c, t):
    k = pov_m1_flash(t) if 15.1 < t < 18.2 else 0
    if k > 0: c.set_source_rgba(.85, .9, 1, .35 * k); c.paint()
    w = white_k(t)
    if w > 0: c.set_source_rgba(1, .97, .9, .95 * w); c.paint()
def rewind(c, t):
    """33.95-34.5: the night winds back to earlier tonight (scan lines + rewind symbol)."""
    k = win(t, 33.95, 34.5, .1)
    if k <= 0: return
    c.set_source_rgba(1, 1, 1, .07 * k)
    for yy in range(0, 1920, 9): c.rectangle(0, yy, 1080, 2)
    c.fill()
    c.save(); c.translate(540, 300); rr(c, -120, -62, 120, 62, 40); c.set_source_rgba(.04, .06, .15, .9 * k); c.fill()
    c.set_source_rgba(1, 1, 1, k)
    for ox in (-10, -70): c.move_to(ox + 60, -38); c.line_to(ox, 0); c.line_to(ox + 60, 38); c.close_path(); c.fill()
    c.restore()
def is_pov(t): return (13.74 <= t < 16.34) or (17.44 <= t < 18.19) or (19.22 <= t < 21.47)
def U_world(c, t):
    if is_pov(t): pov_grass(c, t)
    adapt_veil(c, t); rewind(c, t); watch_pov(c, t); pointing_hand(c, t); timer_ring(c, t); magnifier(c, t); gauge(c, t); next_week(c, t); labels(c, t); pov_flash(c, t)

def title(c):
    rr(c, 60, 60, 1020, 285, 36); c.set_source_rgba(.04, .06, .15, .55); c.fill()
    glow(c, 540, 140, 300, "#ffcf6a", .16); outline_text(c, "TONIGHT", 540, 170, 104, "#ffcf6a", 12)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(52); ws = [c.text_extents(q)[4] for q in ("100", " SHOOTING STARS AN HOUR")]; x0 = 540 - sum(ws) / 2
    outline_text(c, "100", x0 + ws[0] / 2, 250, 52, "#ff5a4a", 9); outline_text(c, "SHOOTING STARS AN HOUR", x0 + ws[0] + c.text_extents(" ")[4] + c.text_extents("SHOOTING STARS AN HOUR")[4] / 2, 250, 52, "#ffffff", 9)

# ------------------------------------------------ captions
PHRASES = ["Tonight.", "Not next week.", "Tonight,", "up to a hundred", "shooting stars an hour", "are going to fly", "across the sky.", "And you don't need", "a telescope.",
           "You need", "somewhere dark...", "and a blanket.", "After midnight,", "lie back and", "face north-east.", "Give your eyes", "half an hour.", "At first, nothing...",
           "then one streaks", "right over your head.", "Then another.", "Now try this.", "Make a wish", "on every single one.", "You'll run out", "of wishes first.", "But here's",
           "the crazy part.", "Each one is", "a speck of", "space dust,", "most no bigger", "than a grain", "of sand...", "hitting our air", "at forty kilometres", "a second.",
           "That's why it", "burns up", "in a flash.", "And by morning,", "it's over.", "Miss tonight,", "and the next shower", "this big", "isn't until August.", "So...",
           "who are you", "dragging outside", "tonight?"]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def cap_y(t):
    if 9.48 <= t < 10.42: return 1400
    if 26.5 < t < 28.4: return 1420
    return 1400
def caption(c, t):
    c.save(); c.translate(-40, 0); r = karaoke(c, t, WORDS, CAP, END, y=cap_y(t), maxw=740); c.restore(); return r

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))

_VIG = {}
def grade(img, t):
    bgr = img[:, :, :3]; hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = (hsv[:, :, 1] * .9).astype(np.uint8); bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    x = np.arange(256, dtype=np.float32) / 255; lum = x * 255
    L = [np.clip(lum + 10 * (1 - x) - 2 * x, 0, 255), np.clip(lum + 2 * (1 - x), 0, 255), np.clip(lum - 4 * (1 - x) + 4 * x, 0, 255)]
    for ch in range(3): bgr[:, :, ch] = cv2.LUT(bgr[:, :, ch], L[ch].astype(np.uint8))
    h, w = bgr.shape[:2]
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
        _VIG[(h, w)] = cv2.resize(np.clip(1 - .32 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1), (w, h)).astype(np.float32)[:, :, None]
    out = img.copy(); out[:, :, :3] = (bgr.astype(np.float32) * _VIG[(h, w)]).astype(np.uint8)
    f = flash_k(t)
    if f > .02: out[:, :, :3] = cv2.addWeighted(out[:, :, :3], 1, np.full_like(out[:, :, :3], (150, 200, 255)), .22 * f, 0)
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
        if near < .1: img = zoom_blur(img, 1 - near / .1)
        elif 7.6 < t < 8.6: pass
        else:
            a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
            if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
            if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
    img = grade(np.ascontiguousarray(img), t if t < END - .35 else 0.0)
    if t < END - .35:
        for T in (6.75, 15.3, 16.36, 31.4): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        U_world(c, t)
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/qt.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "qtonight", "/home/claude/qtonight_v.mp4", only)
