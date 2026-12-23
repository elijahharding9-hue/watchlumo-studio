"""Quadrantids 2027: 'Don't Miss 100 Shooting Stars An Hour This Sunday'. Grown-up look, one continuous night world.
python3 quads.py beats | sheet t1 t2 ... | render   (ONLY=a,b to re-render a range)"""
import sys, os, math, json, colorsys
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import styles, acting
import pieces as P
from readaloud import FY, cl, kf, room, MUMK
from bro import guy, text, person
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

JOB = "/home/claude/watchlumo-studio/jobs/2027-01-01-1900-quads"
WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/quads/words.json"))]
END = 50.0

BEATS = [(0.0, "HILL frame 1: you + friend on a hill, sky full of shooting stars, a fireball, faces lit"),
         (3.87, "TOWN -> zoom into a dark bedroom window: a man asleep, meteors through the window behind him"),
         (6.46, "BEDROOM: push to the bedside clock, SUN 11:58 PM (here's the catch)"),
         (7.37, "BEDROOM: wall calendar, five days light up with shooting stars (most showers last days)"),
         (9.71, "BEDROOM: big wall clock, a glowing 6-hour slice sweeps round (QUADRANTIDS, 6 HOURS)"),
         (13.47, "HILL: out through the window into the meteor storm, UP TO 100 AN HOUR; then it stops"),
         (16.74, "SPACE: Earth sails into a dust trail; sparks where dust hits the air"),
         (19.84, "SPACE: along the trail to the dark rock 2003 EH1, DEAD COMET?"),
         (23.0, "OBSERVATORY 1922 (sepia): old star atlas, the Quadrans Muralis drawing"),
         (27.4, "OBSERVATORY: the astronomer strikes it out, DELETED 1922"),
         (29.91, "HILL 2026: huge full moon washes the sky out, faint meteors"),
         (32.27, "HILL 2027: moon gone, dark sky, bright meteors"),
         (35.32, "HILL: FIREBALL, close-up of both faces lit up"),
         (36.31, "SPACE: Earth, northern half glows (NORTHERN HALF)"),
         (38.48, "TOWN: you walk right, out past the streetlights"),
         (39.84, "HILL: you arrive, the sky's radiant low in the north-east, arrow NE"),
         (41.45, "HILL wide: the horizon warms toward dawn, MONDAY BEFORE DAWN"),
         (44.2, "POV: your phone slides into your pocket"),
         (45.57, "POV: one glance, the screen glares, the stars vanish (NIGHT VISION)"),
         (48.15, "POV: dim alarm screen, 3:30 AM MON, switch flips on"),
         (48.9, "fly back to frame 1 (loop)")]

# ------------------------------------------------ cast
def _mute(col, s=.6, v=.93):
    if isinstance(col, str): col = H_(col)
    h, sa, va = colorsys.rgb_to_hsv(*col[:3]); return colorsys.hsv_to_rgb(h, sa * s, va * v)
HERO = guy(3, moutfit="hoodie", top=H_("#3f7a7a"), top2=H_("#e9dccb"), hair=H_("#2e2018"), hstyle="short", beard=None, stubble=False, glasses=False,
           pants=H_("#2f3b52"), shoe=H_("#e8e6e1"), skin=H_("#d9a07c"), eye=.13, hsq=1.1)
FRIEND = dict(MUMK, top=_mute("#c46a3a"), top2=H_("#e9dccb"), woutfit="jacket", pants=H_("#33343e"), whair="ponytail", hair=H_("#3a2418"), skin=H_("#a8714f"),
              shoe=H_("#4a3f3a"), eye=.14, hsq=1.1)
SLEEPER = dict(guy(14), hair=H_("#8a8a8a"), skin=H_("#e2b08e"), eye=.13, hsq=1.1)
ASTRO = guy(40, moutfit="jacket", top=H_("#2e2c33"), top2=H_("#ece6d8"), pants=H_("#34323a"), shoe=H_("#2a1e18"), sole=H_("#1a1410"), hair=H_("#3a2e26"), glasses=True, beard=None, stubble=True, skin=H_("#e6b894"), eye=.13, hsq=1.1)
for _d in (HERO, SLEEPER, ASTRO): _d.update(arm_u=150, arm_f=128)
FRIEND.update(arm_u=140, arm_f=122)
POSE["STIFF"] = dict(L=(6, 3, False), R=(6, 3, False))
POSE["POCKET"] = dict(L=(10, -80, True), R=(10, -80, True))
POSE["POINT_UP"] = dict(L=(20, 10, False), R=(140, 172, False))       # pointing up at the sky
POSE["POINT_UP_L"] = dict(L=(140, 172, False), R=(20, 10, False))
POSE["CROSS_LOW"] = dict(L=(5, -120, True), R=(5, -120, True))         # arms folded low, cold

# ------------------------------------------------ world layout
GY = 1800                                  # ground line (town + hill horizon)
H1X = 760; H1WIN = (H1X + 120, 1180)        # the house whose window we zoom into
BR0, BR1 = -2820, -950                     # bedroom interior (elsewhere in the world: zoom-through cut)
BWIN = (-2150, 1120)
OB0, OB1 = 5300, 6700                       # observatory 1922
EARTH = [3300, -5200]; ROCK = (5450, -5650)
HX, HFY = 3455, 1900                        # you on the hill
FX_, FFY = 3725, 1885                       # friend
F1 = (3600, 60, 1.0)
HOOK2 = (3595, 1150, 1.42)                   # after the tilt: the two of them, faces lit
HR = (3790, 40)                             # where the hook's shooting stars fan out from (looking straight up)
RAD = (4180, 1480)                          # radiant, low in the north-east (right)

CAMK = [(0, *F1), (2.1, 3615, 20, 1.1), (2.6, *HOOK2), (3.8, 3600, 1135, 1.5),
        (4.35, H1X + 60, 1250, 1.05), (4.95, *H1WIN, 3.6),                                        # swing to town, push into the window
        (5.0, -2120, 1380, 1.6), (6.3, -2120, 1390, 1.3),                                       # CUT inside: the sleeper
        (6.55, -2405, 1460, 2.3), (7.25, -2408, 1460, 2.42),                                      # bedside clock
        (7.5, -1720, 1110, 1.9), (9.55, -1650, 1125, 2.3),                                      # calendar
        (9.85, -1420, 1150, 2.05), (13.1, -1385, 1140, 2.75), (13.44, BWIN[0], BWIN[1], 3.4),      # wall clock, then whip to the window
        (13.47, 3650, 1040, 1.2), (16.6, 3540, 1090, 1.42),              # CUT: hill sky, tilt down to the two of them
        (16.95, 3420, -1400, .9), (17.25, 3250, EARTH[1] + 120, .78), (19.75, 3290, EARTH[1] + 110, .82),          # crane up to space
        (20.15, ROCK[0] - 120, ROCK[1], 1.15), (22.9, ROCK[0] + 40, ROCK[1], 1.62),                      # along the trail to the rock
        (23.1, 5900, -600, 1.1), (23.3, 6090, 1250, 1.1), (24.15, 6080, 1258, 1.16), (24.55, 5950, 1300, 1.85), (26.2, 6050, 1340, 2.15), (26.65, 6090, 1250, 1.1),   # observatory, atlas
        (29.45, 6090, 1250, 1.15), (29.86, 5560, 990, 3.2),
        (30.15, 3500, 960, .93), (32.2, 3600, 990, 1.02), (35.25, 3540, 1060, 1.16),                 # hill: moon, then dark
        (35.5, 3600, 1190, 1.72), (36.2, 3600, 1195, 1.78),                                       # fireball close-up
        (36.45, 3420, -1400, .9), (36.7, EARTH[0] - 60, EARTH[1] - 120, .9), (38.35, EARTH[0] + 40, EARTH[1] - 180, 1.1), (38.6, 2300, -800, .95),             # northern half
        (38.75, 2050, 1250, 1.1), (39.75, 2560, 1250, 1.12),                                       # walking out of town
        (40.1, 3640, 1150, 1.02), (41.4, 3650, 1150, 1.08), (43.85, 3660, 1040, .9), (44.15, 3650, 700, 1.0),                # hill, NE, dawn
        (44.3, 3650, 820, 1.0), (48.85, 3700, 840, 1.16),                                         # looking up (phone POV)
        (49.25, *F1), (END, *F1)]
JUMPS = (5.0, 13.47, 29.91)                       # hard cuts: zoom-blur instead of motion blur
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.7, z), 0)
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
def head_top(kind, x, fy, sc): return (x, fy - acting.HEAD.get(kind, 852) * sc)

# ------------------------------------------------ sky, stars, meteors
def moon_k(t): return win(t, 29.95, 32.35, .3)                     # 2026: the full moon washes the sky
def dawn_k(t): return ease((t - 41.5) / 1.4) * (1 - ease((t - 48.9) / .4))
def glare_k(t): return win(t, 45.72, 47.85, .22)                    # phone glare: night vision gone
def sky_col(y, t):
    stops = [(-3600, "#04050b"), (-900, "#0a0f2b"), (700, "#18224d"), (1800, "#3c4c80")]
    if y <= stops[0][0]: col = H_(stops[0][1])
    else:
        col = H_(stops[-1][1])
        for (y0, c0), (y1, c1) in zip(stops, stops[1:]):
            if y < y1: col = mix(c0, c1, (y - y0) / (y1 - y0)); break
    m = moon_k(t) * cl((y + 1200) / 2000)
    if m > 0: col = mix(col, "#7f97bd", .75 * m)
    return col
def sky(c, v, t):
    x0, x1 = v.x - 640 / v.z, v.x + 640 / v.z; y0, y1 = v.y - 1000 / v.z, min(GY + 40, v.y + 1000 / v.z)
    if y1 <= y0: return
    g = cairo.LinearGradient(0, y0, 0, y1)
    for k in range(7): yy = y0 + (y1 - y0) * k / 6; g.add_color_stop_rgb(k / 6, *sky_col(yy, t))
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    if y1 > 900 and x1 > 2300:                                                    # dawn glow low on the right (north-east)
        d = dawn_k(t)
        if d > 0:
            gr = cairo.RadialGradient(4400, GY, 50, 4400, GY, 1500); gr.add_color_stop_rgba(0, 1, .72, .5, .55 * d); gr.add_color_stop_rgba(.5, .55, .55, .8, .3 * d); gr.add_color_stop_rgba(1, .3, .35, .7, 0)
            c.set_source(gr); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
            gb = cairo.LinearGradient(0, GY - 650, 0, GY); gb.add_color_stop_rgba(0, 1, .55, .55, 0); gb.add_color_stop_rgba(.6, 1, .6, .5, .28 * d); gb.add_color_stop_rgba(1, 1, .72, .42, .6 * d)
            gx = cairo.LinearGradient(2900, 0, 4500, 0); c.set_source(gb); c.rectangle(max(x0, 3000), GY - 650, x1 - max(x0, 3000), 650); c.fill()
    if y1 > 1000 and x0 < 2600:                                                   # town glow on the horizon
        gr = cairo.LinearGradient(0, GY - 500, 0, GY); gr.add_color_stop_rgba(0, 1, .7, .4, 0); gr.add_color_stop_rgba(1, 1, .7, .4, .22); c.set_source(gr); c.rectangle(x0, GY - 500, min(x1, 2900) - x0, 500); c.fill()
rng = np.random.default_rng(11)
STARS = np.column_stack([rng.uniform(-3000, 7600, 5200), rng.uniform(-7600, GY - 40, 5200), rng.uniform(1.2, 4.2, 5200), rng.uniform(0, 6.3, 5200)])
def stars(c, v, t, k=1.0):
    k *= 1 - .85 * moon_k(t) - .92 * glare_k(t)
    if k <= .02: return
    x0, x1 = v.x - 640 / v.z, v.x + 640 / v.z; y0, y1 = v.y - 1000 / v.z, v.y + 1000 / v.z
    sel = STARS[(STARS[:, 0] > x0) & (STARS[:, 0] < x1) & (STARS[:, 1] > y0) & (STARS[:, 1] < y1)]
    for x, y, r, ph in sel:
        a = k * (.55 + .45 * math.sin(t * 2.3 + ph)); c.set_source_rgba(1, 1, .96, a); c.new_path(); c.arc(x, y, r / max(1, v.z ** .5), 0, 6.3); c.fill()

def _meteor_list():
    """(t0, dur, x, y, dx, dy, length, bright) for the whole film, made once."""
    R = np.random.default_rng(5); M = []
    def shower(ta, tb, rate, box, bright=1.0, radiant=RAD, spread=.35):
        n = int((tb - ta) * rate)
        for i in range(n):
            t0 = ta + (tb - ta) * (i + R.uniform(0, 1)) / max(1, n); x = R.uniform(box[0], box[2]); y = R.uniform(box[1], box[3])
            a = math.atan2(y - radiant[1], x - radiant[0]) + R.uniform(-spread, spread) * .3
            M.append((t0, R.uniform(.45, .8), x, y, math.cos(a), math.sin(a), R.uniform(260, 520), bright * R.uniform(.6, 1.0), 1.0))
    hill = (2950, 250, 4250, 1350)
    def storm(ta, tb):
        n = int((tb - ta) * 26)
        for i in range(n):
            t0 = ta + (tb - ta) * (i + R.uniform(0, 1)) / n; ang = R.uniform(2.6, 3.95); r0 = R.uniform(250, 1100)
            M.append((t0, R.uniform(.9, 1.5), RAD[0] + r0 * math.cos(ang), RAD[1] + r0 * math.sin(ang), math.cos(ang), math.sin(ang), R.uniform(240, 460), R.uniform(.7, 1.0), 1.0))
    def hook(ta, tb):
        n = int((tb - ta) * 42)
        for i in range(n):
            t0 = ta + (tb - ta) * (i + R.uniform(0, 1)) / n; ang = R.uniform(0, 2 * math.pi); r0 = R.uniform(110, 1150)
            M.append((t0, R.uniform(.75, 1.3), HR[0] + r0 * math.cos(ang), HR[1] + r0 * math.sin(ang), math.cos(ang), math.sin(ang), R.uniform(320, 640), R.uniform(.8, 1.0), 1.6))
    hook(-1.4, 2.7); storm(1.8, 3.9); hook(48.4, 50.6)                 # frame 1 / loop (same seed window shape)
    shower(13.2, 15.25, 20.0, (3050, 200, 4150, 1300))                           # up to a hundred an hour, then over
    shower(29.9, 32.3, 1.0, hill, .28)                                          # washed out by the moon
    shower(32.3, 36.3, 5.0, hill)                                               # dark sky
    shower(39.8, 48.9, 4.5, (3050, 250, 4300, 1400))                            # north-east, dawn, phone
    shower(3.8, 13.5, 3.0, (BWIN[0] - 200, BWIN[1] - 190, BWIN[0] + 200, BWIN[1] + 190), .9, (BWIN[0] + 400, BWIN[1] + 260))   # through the bedroom window
    shower(3.8, 5.1, 3.0, (300, 700, 1300, 1150), .8, (1500, 1300))             # over the town
    return M
METEORS = _meteor_list()
def meteor(c, x, y, dx, dy, L, u, b, z=1.0, wm=1.0):
    """One streak: head at progress u (0..1) along its path, fading tail behind it, quick fade in/out."""
    a = b * math.sin(math.pi * min(1, u)) ** .6
    hx, hy = x + dx * L * u * 1.6, y + dy * L * u * 1.6; tl = L * min(1, .3 + u)
    g = cairo.LinearGradient(hx, hy, hx - dx * tl, hy - dy * tl); g.add_color_stop_rgba(0, 1, 1, .95, a); g.add_color_stop_rgba(.25, .75, .85, 1, a * .6); g.add_color_stop_rgba(1, .6, .7, 1, 0)
    c.set_source(g); c.set_line_cap(1); c.set_line_width(9 * wm / max(1, z ** .4)); c.new_path(); c.move_to(hx, hy); c.line_to(hx - dx * tl, hy - dy * tl); c.stroke()
    glow(c, hx, hy, 46 * wm, "#dfe8ff", .8 * a); c.set_source_rgba(1, 1, 1, a); c.new_path(); c.arc(hx, hy, 7 * wm, 0, 6.3); c.fill()
def meteors(c, v, t, box=None):
    k = 1 - .9 * glare_k(t)
    if k <= .05: return
    x0, x1 = v.x - 700 / v.z, v.x + 700 / v.z; y0, y1 = v.y - 1050 / v.z, v.y + 1050 / v.z
    for (t0, d, x, y, dx, dy, L, b, wm) in METEORS:
        if not (t0 <= t < t0 + d): continue
        if box and not (box[0] < x < box[2] and box[1] < y < box[3]): continue
        if not box and not (x0 < x < x1 and y0 < y < y1): continue
        meteor(c, x, y, dx, dy, L, (t - t0) / d, b * k, v.z, wm)
FIREBALLS = [(.95, 1.45, 4380, -760, -.66, .75, 2300, 2.3), (1.55, 1.0, 2900, -420, .78, .62, 1300, 1.5), (35.28, 1.1, 3950, 1000, -.88, -.47, 760, 1.0)]
def fireballs(c, t):
    for t0, d, x, y, dx, dy, L, big in FIREBALLS:
        u = (t - t0) / d
        if not 0 <= u < 1: continue
        a = math.sin(math.pi * u) ** .5; hx, hy = x + dx * L * u, y + dy * L * u; tl = L * .55
        for w, al, col in ((46 * big, .18, (1, .6, .3)), (20 * big, .45, (1, .85, .55)), (8 * big, 1, (1, 1, .9))):
            g = cairo.LinearGradient(hx, hy, hx - dx * tl, hy - dy * tl); g.add_color_stop_rgba(0, *col, a * al); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.set_line_cap(1); c.set_line_width(w); c.new_path(); c.move_to(hx, hy); c.line_to(hx - dx * tl, hy - dy * tl); c.stroke()
        glow(c, hx, hy, 160 * big, "#ffd9a0", .85 * a); glow(c, hx, hy, 50 * big, "#ffffff", a)
def flash_k(t): return max([math.sin(math.pi * cl((t - t0) / d)) ** 2 * (1 if t0 > 10 else .5) for t0, d, *_ in FIREBALLS] + [0])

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
                if i == 1 and fl == 0 and j == 1: continue                     # H1's bedroom window is drawn separately
                lit = (i, j + fl) in LIT
                poly(c, [(wx - 62, wy), (wx + 62, wy), (wx + 62, wy + 160), (wx - 62, wy + 160)], "#e9b866" if lit else "#1c2238", 5)
                if lit: glow(c, wx, wy + 80, 160, "#ffcf7a", .22)
        poly(c, [((a + b) / 2 - 60, GY - 250), ((a + b) / 2 + 60, GY - 250), ((a + b) / 2 + 60, GY), ((a + b) / 2 - 60, GY)], "#2a2430", 5)
    if x0 < H1WIN[0] + 200 and x1 > H1WIN[0] - 200: house_window(c, t)
    c.set_source_rgb(*H_("#2b2e38")); c.rectangle(x0, GY, x1 - x0, 900); c.fill()               # pavement + road at night
    c.set_source_rgb(*H_("#3a3d48")); c.rectangle(x0, GY, x1 - x0, 110); c.fill()
    for xx in range(int(x0) // 260 * 260, int(x1), 260): c.set_source_rgba(.85, .8, .6, .5); c.rectangle(xx, GY + 330, 120, 12); c.fill()
    for lx in (520, 1180, 1760, 2330):
        if x0 - 300 < lx < x1 + 300: P.street_light(c, lx, GY + 60, 2.3, on=True)
def house_window(c, t):
    """H1 upstairs window: dark room, curtains, faint reflections of meteors on the glass."""
    x, y = H1WIN; w, h = 150, 190
    poly(c, [(x - w / 2 - 10, y - h / 2 - 10), (x + w / 2 + 10, y - h / 2 - 10), (x + w / 2 + 10, y + h / 2 + 10), (x - w / 2 - 10, y + h / 2 + 10)], "#cfc6b4", 5)
    g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); g.add_color_stop_rgb(0, .1, .12, .22); g.add_color_stop_rgb(1, .16, .18, .3); c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    for sx in (-1, 1): poly(c, [(x + sx * w / 2, y - h / 2), (x + sx * w * .22, y - h / 2), (x + sx * w * .3, y + h / 2), (x + sx * w / 2, y + h / 2)], "#4a5a78", 3)
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); c.set_source_rgba(1, 1, 1, .12); c.move_to(x - 40, y + 95); c.line_to(x + 10, y - 95); c.line_to(x + 34, y - 95); c.line_to(x - 16, y + 95); c.fill(); c.restore()
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(5); c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.stroke()

# ------------------------------------------------ bedroom (interior, night)
def bedroom(c, t):
    g = cairo.LinearGradient(0, 300, 0, FY); g.add_color_stop_rgb(0, .16, .18, .3); g.add_color_stop_rgb(1, .22, .24, .36); c.set_source(g); c.rectangle(BR0, -600, BR1 - BR0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#2c2a34")); c.rectangle(BR0, FY, BR1 - BR0, 1000); c.fill()
    x, y = BWIN; w, h = 430, 390                                                 # the window: night sky + meteors
    poly(c, [(x - w / 2 - 18, y - h / 2 - 18), (x + w / 2 + 18, y - h / 2 - 18), (x + w / 2 + 18, y + h / 2 + 18), (x - w / 2 - 18, y + h / 2 + 18)], "#c9c0ae", 6)
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); g.add_color_stop_rgb(0, .07, .09, .22); g.add_color_stop_rgb(1, .2, .26, .5); c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    for sx, sy, r in ((-150, -120, 2.5), (-60, -150, 2), (40, -90, 3), (130, -140, 2.2), (170, -40, 2), (-120, -20, 2.4), (80, 10, 2), (-30, -60, 1.8)):
        c.set_source_rgba(1, 1, .95, .85); c.arc(x + sx, y + sy, r, 0, 6.3); c.fill()
    c.set_source_rgba(.06, .07, .12, 1); c.move_to(x - w / 2, y + 120); c.curve_to(x - 100, y + 80, x + 60, y + 130, x + w / 2, y + 90); c.line_to(x + w / 2, y + h / 2); c.line_to(x - w / 2, y + h / 2); c.fill()   # rooftops
    v = CC.View(x, y, 1, 0); meteors(c, v, t, (x - w / 2, y - h / 2, x + w / 2, y + h / 2)); c.restore()
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(7); c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.stroke()
    for sx in (-1, 1): poly(c, [(x + sx * (w / 2 + 70), y - h / 2 - 50), (x + sx * w * .36, y - h / 2 - 50), (x + sx * w * .46, y + h / 2 + 60), (x + sx * (w / 2 + 80), y + h / 2 + 60)], "#4a5878", 5)
    poly(c, [(x - w / 2 - 110, y - h / 2 - 62), (x + w / 2 + 110, y - h / 2 - 62), (x + w / 2 + 110, y - h / 2 - 46), (x - w / 2 - 110, y - h / 2 - 46)], "#6a5a4a", 4)
    c.save(); g = cairo.LinearGradient(x, y + h / 2, x + 120, FY); g.add_color_stop_rgba(0, .7, .8, 1, .16); g.add_color_stop_rgba(1, .7, .8, 1, 0); c.set_source(g)   # moonlight on the floor
    c.move_to(x - w / 2, y + h / 2); c.line_to(x + w / 2, y + h / 2); c.line_to(x + w / 2 + 160, FY); c.line_to(x - w / 2 + 160, FY); c.fill(); c.restore()
    poly(c, [(-2590, FY - 260), (-2430, FY - 260), (-2430, FY), (-2590, FY)], "#4a3a30", 5)        # nightstand + clock
    poly(c, [(-2575, FY - 350), (-2445, FY - 350), (-2445, FY - 262), (-2575, FY - 262)], "#22252e", 4)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(46); c.set_source_rgb(1, .35, .3); c.move_to(-2567, FY - 290); c.show_text("11:58"); glow(c, -2510, FY - 305, 90, "#ff5040", .2)
    calendar(c, t); wall_clock(c, t)
    bed(c)
def bed(c):
    poly(c, [(-2420, FY - 540), (-2380, FY - 540), (-2380, FY), (-2420, FY)], "#4a3a2e", 5)            # headboard (left)
    poly(c, [(-1760, FY - 380), (-1725, FY - 380), (-1725, FY), (-1760, FY)], "#4a3a2e", 5)            # footboard
    poly(c, [(-2380, FY - 180), (-1760, FY - 180), (-1760, FY - 110), (-2380, FY - 110)], "#5a4636", 5)  # frame
    poly(c, [(-2380, FY - 262), (-1760, FY - 262), (-1760, FY - 180), (-2380, FY - 180)], "#d9d4ca", 5)  # mattress
    for lx in (-2370, -1782): poly(c, [(lx, FY - 110), (lx + 22, FY - 110), (lx + 22, FY), (lx, FY)], "#4a3a2e", 4)
    A = Art(c, 5, OLC); A.ell(-2290, FY - 298, 86, 40, H_("#ece6da"))
def sleeper(c, t):
    """The man asleep: head on the pillow (left), blanket rising and falling."""
    c.save(); c.rectangle(-2440, FY - 760, 720, 520); c.clip(); c.translate(-2098, FY + 53); c.rotate(-.45); person(c, "man", SLEEPER, 0, 0, .64, "sleep", "front", None); c.restore()
    A = Art(c, 6, OLC); b = 5 * math.sin(t * 1.5)
    A.shape(lambda q: (q.move_to(-2262, FY - 292), q.curve_to(-2150, FY - 420 - b, -1900, FY - 425 - b, -1770, FY - 360), q.line_to(-1762, FY - 175), q.line_to(-2268, FY - 175), q.close_path()), H_("#55657e"))
    A.shape(lambda q: (q.move_to(-2262, FY - 292), q.curve_to(-2235, FY - 330 - b, -2215, FY - 345 - b, -2200, FY - 352 - b), q.line_to(-2196, FY - 175), q.line_to(-2268, FY - 175), q.close_path()), H_("#d9d4ca"))
CAL = (-1680, 1110)
def calendar(c, t):
    x, y = CAL; poly(c, [(x - 170, y - 200), (x + 170, y - 200), (x + 170, y + 190), (x - 170, y + 190)], "#e8e2d4", 5)
    poly(c, [(x - 170, y - 200), (x + 170, y - 200), (x + 170, y - 130), (x - 170, y - 130)], "#8a4a3a", 5); text(c, "OTHER SHOWERS", x, y - 152, 34, H_("#f4ecdc"))
    for k in range(28):
        cx, cy = x - 140 + (k % 7) * 47, y - 100 + (k // 7) * 70
        hot = 8 <= k <= 12; lk = ease((t - 7.75 - (k - 8) * .28) / .2) if hot and 7.5 < t < 9.8 else 0
        if lk > 0: c.set_source_rgba(1, .82, .4, .5 * lk); rr(c, cx - 3, cy - 5, cx + 42, cy + 60, 8); c.fill(); star_icon(c, cx + 20, cy + 26, 14 * back(lk), lk)
        c.set_source_rgba(.3, .27, .3, .9); c.select_font_face("Poppins", 0, 1); c.set_font_size(18); c.move_to(cx + 2, cy + 14); c.show_text(str(k + 1))
def star_icon(c, x, y, r, a=1.0):
    c.save(); c.translate(x, y); c.new_path()
    for i in range(10): rad = r if i % 2 == 0 else r * .45; an = -math.pi / 2 + i * math.pi / 5; (c.line_to if i else c.move_to)(rad * math.cos(an), rad * math.sin(an))
    c.close_path(); c.set_source_rgba(1, .86, .35, a); c.fill_preserve(); c.set_source_rgba(.4, .25, .1, a); c.set_line_width(2); c.stroke(); c.restore()
CLK = (-1370, 1150)
def wall_clock(c, t):
    x, y = CLK; R = 125
    c.set_source_rgba(0, 0, 0, .25); c.arc(x + 8, y + 10, R + 14, 0, 6.3); c.fill()
    c.set_source_rgb(*H_("#ece6d6")); c.arc(x, y, R + 12, 0, 6.3); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(7); c.stroke()
    u = ease((t - 12.0) / 1.0) if 9.7 < t < 13.6 else (1.0 if t >= 13.6 else 0)                  # the six-hour slice sweeps in on "six hours"
    k = cl((t - 10.1) / .3) if 9.7 < t < 13.6 else 0
    if k > 0:
        a0 = -math.pi / 2; c.move_to(x, y); c.arc(x, y, R, a0, a0 + math.pi * u + 1e-3); c.close_path(); c.set_source_rgba(1, .78, .3, .75 * k); c.fill()
        glow(c, x + 40, y, 160, "#ffcf6a", .25 * k * u)
    for i in range(12):
        an = i * math.pi / 6 - math.pi / 2; c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(6 if i % 3 == 0 else 3)
        c.move_to(x + (R - 22) * math.cos(an), y + (R - 22) * math.sin(an)); c.line_to(x + (R - 4) * math.cos(an), y + (R - 4) * math.sin(an)); c.stroke()
    hrs = (11 + 58 / 60 + (t - 6.5) / 60 * 2) if t > 6.5 else 11.966                                 # hands creep forward
    for ln, wdt, an in ((R * .5, 9, (hrs % 12) / 12 * 2 * math.pi - math.pi / 2), (R * .78, 6, (hrs % 1) * 2 * math.pi - math.pi / 2)):
        c.set_line_cap(1); c.set_line_width(wdt); c.move_to(x, y); c.line_to(x + ln * math.cos(an), y + ln * math.sin(an)); c.stroke()
    c.arc(x, y, 9, 0, 6.3); c.fill()

# ------------------------------------------------ hill
TREES = [(2560, 1720, 1.2), (2700, 1700, .9), (4420, 1700, 1.1), (4600, 1730, 1.4)]
def hill(c, t, x0, x1):
    c.set_source_rgba(.95, .85, .6, .5)                                                          # distant town lights on the left horizon
    for i in range(40):
        lx = 2400 + i * 23 + (i * 37) % 17
        if lx < 3100: c.arc(lx, GY - 52 - (i * 13) % 20, 3, 0, 6.3); c.fill()
    far = mix("#1a2036", "#2a3354", .4 * dawn_k(t)); near = mix("#1f2a2a", "#2c3a34", .5 * dawn_k(t) + .3 * moon_k(t))
    c.set_source_rgb(*far); c.move_to(2300, GY); c.curve_to(2800, GY - 120, 3300, GY - 60, 3800, GY - 110); c.curve_to(4200, GY - 150, 4600, GY - 60, 5000, GY - 90); c.line_to(5000, GY + 60); c.line_to(2300, GY + 60); c.fill()
    for tx, ty, s in TREES: tree_sil(c, tx, ty, s, far)
    c.set_source_rgb(*near); c.move_to(2300, GY + 20); c.curve_to(2900, GY - 70, 3300, GY - 40, 3600, GY - 30); c.curve_to(3900, GY - 20, 4400, GY - 60, 5000, GY + 10); c.line_to(5000, 2900); c.line_to(2300, 2900); c.fill()
    c.set_source_rgba(.5, .6, .5, .25); c.set_line_width(3)                                         # grass tufts in the foreground
    for i in range(60):
        gx = 2350 + i * 45 + (i * 29) % 23; gy = GY + 120 + (i * 53) % 260
        for d in (-8, 0, 9): c.move_to(gx, gy); c.line_to(gx + d + 3 * math.sin(t * 1.3 + i), gy - 26); c.stroke()
    blanket(c)
def tree_sil(c, x, y, s, col):
    c.set_source_rgb(*col); c.rectangle(x - 10 * s, y - 120 * s, 20 * s, 130 * s); c.fill()
    for dx, dy, r in ((0, -230, 110), (-70, -170, 90), (70, -170, 90), (0, -320, 80)): c.arc(x + dx * s, y + dy * s, r * s, 0, 6.3); c.fill()
def blanket(c):
    c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(3600, 1955); c.scale(1, .2); c.arc(0, 0, 330, 0, 6.3); c.restore(); c.fill()
    A = Art(c, 5, OLC); A.poly([(3330, 1915), (3880, 1915), (3930, 2010), (3280, 2010)], H_("#6a4a4a"), smooth=False)
    c.set_source_rgba(.85, .75, .6, .35); c.set_line_width(5)
    for k in range(5): c.move_to(3330 + k * 120, 1915); c.line_to(3290 + k * 135, 2010); c.stroke()
    A.poly([(3850, 1880), (3890, 1880), (3893, 1950), (3847, 1950)], H_("#c9c2b4"), smooth=False)     # a flask
def hill_light(t):
    f = flash_k(t); d = dawn_k(t); m = moon_k(t)
    rim = mix((.62, .76, 1), (1, .8, .55), max(f, .6 * d)); return dict(x=4300, shade=.34 - .12 * f - .08 * m, rim=rim, rim_a=.5 + .35 * f, rim_w=5)
def hill_people(c, t):
    acting.LIGHT = hill_light(t)
    sky_pt = (3700, 500)
    if 1.9 < t < 3.9:
        fb = 1.95 < t < 3.2
        act(c, "mom", dict(FRIEND, look=(-4, -12)), FX_, FFY, .96, t, "shocked", POSE["POINT_UP"] if fb else POSE["HEART"], 2)
        act(c, "man", dict(HERO, look=(-2, -12)), HX, HFY, 1.0, t, "shocked", POSE["CHEEKS"] if fb else POSE["POINT_UP_L"], 1)
    elif 13.4 < t < 16.8:
        over = t > 15.95
        act(c, "mom", FRIEND, FX_, FFY, .96, t, "unsure" if over else "shocked", POSE["CROSS_LOW"] if over else POSE["CHEEKS"], 2, look_at=sky_pt)
        act(c, "man", HERO, HX, HFY, 1.0, t, "unsure" if over else "happy", POSE["IDLE"] if over else POSE["POINT_UP_L"], 1, look_at=(3500, 400))
    elif 29.8 < t < 36.4:
        m = t < 32.3; fb = t > 35.3
        e1 = "unsure" if m else ("shocked" if fb or t < 33.6 else "happy"); e2 = "unsure" if m else ("happy" if fb or t > 34.4 else "shocked")
        act(c, "mom", FRIEND, FX_, FFY, .96, t, e2, POSE["POINT_UP"] if fb else (POSE["HIPS"] if m else (POSE["POINT_UP"] if t < 33.8 else POSE["CROSS_LOW"])), 2, look_at=(3300, 380))
        act(c, "man", HERO, HX, HFY, 1.0, t, e1, POSE["CHEEKS"] if fb else (POSE["POCKET"] if m else (POSE["HEART"] if t < 33.8 else POSE["POINT_UP_L"])), 1, look_at=(3200, 380) if not m else (3330, 640))
    elif 39.7 < t < 43.93:
        u = ease((t - 39.84) / 1.0); hx = 3250 + (HX - 3250) * u
        if u < 1: SD.draw(c, "man", HERO, hx, (t - 39.84) * 1.2, "walk", "idle", HFY)
        else: act(c, "man", HERO, HX, HFY, 1.0, t, "idle" if t < 41.5 else ("shocked" if t < 42.9 else "happy"), POSE["POINT_R"] if t < 41.5 else (POSE["POINT_UP_L"] if t < 42.9 else POSE["POCKET"]), 1, face="right" if t < 41.5 else None, look_at=RAD if t < 41.5 else (3350, 500))
        if t > 41.3: act(c, "mom", FRIEND, FX_, FFY, .96, t, "shocked" if t < 42.6 else "happy", POSE["CROSS_LOW"] if t < 42.6 else POSE["POINT_UP"], 2, look_at=(3900, 500), jump=(41.45, 30) if t < 42.2 else None)
    acting.LIGHT = None

# ------------------------------------------------ space
def earth_pos(t): return (2850 + 560 * ease((t - 16.9) / 2.9), EARTH[1] - 60 + 60 * ease((t - 16.9) / 2.9)) if 16.5 < t < 20.2 else (EARTH[0], EARTH[1])
def earth(c, t, north=0.0):
    x, y = earth_pos(t); R = 520
    glow(c, x, y, R * 1.35, "#6fa8ff", .35)
    g = cairo.RadialGradient(x - 160, y - 160, 40, x, y, R); g.add_color_stop_rgb(0, .32, .55, .85); g.add_color_stop_rgb(1, .1, .25, .55); c.set_source(g); c.arc(x, y, R, 0, 6.3); c.fill()
    c.save(); c.arc(x, y, R, 0, 6.3); c.clip(); sp = t * 30
    for (lx, ly, rx, ry, col, sd) in ((-170, -210, 250, 170, "#5f8a54", 1), (170, -320, 170, 100, "#6f8a5a", 2), (210, 80, 180, 240, "#8a7f52", 3), (-260, 190, 150, 200, "#5a7f50", 4)):
        cx_, cy_ = x + ((lx + sp + 600) % 1200) - 600, y + ly; rg = np.random.default_rng(sd)
        pts = [(cx_ + rx * math.cos(a_) * (1 + .28 * rg.uniform(-1, 1)), cy_ + ry * math.sin(a_) * (1 + .28 * rg.uniform(-1, 1))) for a_ in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        A = Art(c, 3, OLC); A.poly(pts, H_(col), smooth=True)
    c.set_source_rgba(1, 1, 1, .75); c.save(); c.translate(x, y - R * .93); c.scale(R * .55, R * .16); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()     # ice cap
    c.set_line_cap(1)
    for i in range(7):                                                                     # cloud wisps
        cy2 = y - 380 + i * 120; cx2 = x - 300 + ((i * 173 + sp * 1.4) % 600); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(16)
        c.move_to(cx2, cy2); c.curve_to(cx2 + 60, cy2 - 18, cx2 + 140, cy2 + 14, cx2 + 220, cy2 - 6); c.stroke()
    g = cairo.LinearGradient(x - R, 0, x + R, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.55, 0, 0, 0, .05); g.add_color_stop_rgba(1, 0, 0, .05, .6); c.set_source(g); c.rectangle(x - R, y - R, 2 * R, 2 * R); c.fill()
    if north > 0:
        g = cairo.LinearGradient(0, y - R, 0, y); g.add_color_stop_rgba(0, 1, .78, .35, .55 * north); g.add_color_stop_rgba(1, 1, .7, .3, .3 * north); c.set_source(g); c.rectangle(x - R, y - R, 2 * R, R); c.fill()
        c.set_source_rgba(1, .9, .6, .95 * north); c.set_line_width(9); c.set_dash([30, 18]); c.move_to(x - R, y); c.line_to(x + R, y); c.stroke(); c.set_dash([])
    c.restore()
    c.set_source_rgba(.6, .8, 1, .55); c.set_line_width(10); c.arc(x, y, R + 6, 0, 6.3); c.stroke()
DUST = np.column_stack([np.random.default_rng(3).uniform(0, 1, 900), np.random.default_rng(4).normal(0, 1, 900), np.random.default_rng(6).uniform(1.5, 4, 900)])
def trail(c, t):
    """Dust trail from the rock (upper right) down across Earth's path."""
    ax, ay = ROCK; bx, by = 2300, -4720; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    for u, w, r in DUST:
        uu = (u + t * .01) % 1; spread = 60 + 300 * uu; px = ax + dx * uu + nx * w * spread; py = ay + dy * uu + ny * w * spread
        c.set_source_rgba(.95, .88, .75, .85 * (1 - .4 * uu)); c.new_path(); c.arc(px, py, r * 1.4, 0, 6.3); c.fill()
    c.set_line_cap(0)
    for k in range(14):
        w = 60 + k * 52; a = .028
        g = cairo.LinearGradient(ax, ay, bx, by); g.add_color_stop_rgba(0, .9, .82, .65, 0); g.add_color_stop_rgba(.12, .9, .82, .65, a); g.add_color_stop_rgba(.85, .9, .82, .65, a * .7); g.add_color_stop_rgba(1, .9, .82, .65, 0)
        c.set_source(g); c.set_line_width(w); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
def sparks(c, t):
    if not 17.6 < t < 20.0: return
    x, y = earth_pos(t); R = 520
    for i in range(14):
        p = ((t * 1.7 + i / 14) % 1); an = .5 + 1.9 * ((i * .618) % 1); r0 = R + 30 - 60 * p
        c.set_source_rgba(1, .95, .8, .9 * (1 - p)); c.set_line_width(4); c.move_to(x + r0 * math.cos(an), y + r0 * math.sin(an)); c.line_to(x + (r0 - 40) * math.cos(an), y + (r0 - 40) * math.sin(an)); c.stroke()
def rock(c, t):
    x, y = ROCK; A = Art(c, 6, OLC); rot = t * .32
    c.set_line_cap(0)
    for k in range(10):                                                                      # faint dead tail, soft edges
        g = cairo.LinearGradient(x, y, x + 900, y - 90); g.add_color_stop_rgba(0, .7, .8, 1, .035); g.add_color_stop_rgba(1, .7, .8, 1, 0); c.set_source(g)
        c.set_line_width(30 + k * 26); c.move_to(x + 60, y); c.line_to(x + 900, y - 90); c.stroke()
    c.save(); c.translate(x, y); c.rotate(rot)
    pts = [(220 * math.cos(a) * (1 + .18 * math.sin(3 * a + 1)), 150 * math.sin(a) * (1 + .2 * math.cos(2 * a))) for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)]
    A.poly(pts, H_("#5a5654"), smooth=True)
    for cx, cy, r in ((-60, -30, 34), (70, 20, 26), (10, 60, 18), (-110, 40, 16), (100, -50, 14)):
        c.set_source_rgba(0, 0, 0, .3); c.arc(cx, cy, r, 0, 6.3); c.fill(); c.set_source_rgba(1, 1, 1, .08); c.arc(cx - 4, cy - 4, r * .7, 0, 6.3); c.fill()
    g = cairo.LinearGradient(-220, 0, 220, 0); g.add_color_stop_rgba(0, 1, .95, .85, .25); g.add_color_stop_rgba(1, 0, 0, 0, .4); c.set_source(g)
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill(); c.restore()
def sun_glow(c):
    glow(c, EARTH[0] - 2600, EARTH[1] + 200, 1600, "#fff1c8", .45)

# ------------------------------------------------ observatory 1922
QM = [(5880, 1220), (5990, 1180), (6110, 1215), (6170, 1320), (6090, 1420), (5960, 1400), (6030, 1300)]   # the constellation's stars on the atlas
def observatory(c, t):
    g = cairo.LinearGradient(0, 400, 0, FY); g.add_color_stop_rgb(0, .36, .27, .2); g.add_color_stop_rgb(1, .45, .34, .24); c.set_source(g); c.rectangle(OB0, -600, OB1 - OB0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#3a2a20")); c.rectangle(OB0, FY, OB1 - OB0, 1000); c.fill()
    for i in range(8): c.set_source_rgba(0, 0, 0, .08); c.rectangle(OB0 + i * 180, 400, 6, FY - 400); c.fill()   # panelling
    wx, wy = 5560, 980; c.set_source_rgb(*H_("#2a2a3a")); c.move_to(wx - 170, wy + 300); c.line_to(wx - 170, wy); c.arc(wx, wy, 170, math.pi, 0); c.line_to(wx + 170, wy + 300); c.close_path(); c.fill()
    for sx, sy in ((-80, -60), (40, -110), (100, 10), (-30, 80), (60, 160), (-110, 140)): c.set_source_rgba(1, 1, .9, .9); c.arc(wx + sx, wy + sy, 3, 0, 6.3); c.fill()
    c.set_source_rgba(.85, .72, .5, 1); c.set_line_width(12); c.move_to(wx - 170, wy + 300); c.line_to(wx - 170, wy); c.arc(wx, wy, 170, math.pi, 0); c.line_to(wx + 170, wy + 300); c.close_path(); c.stroke()
    P.bookshelf(c, 5470, FY, 1.6, "#5a4030", rows=4)
    poly(c, [(5760, 1520), (6300, 1460), (6320, 1520), (5780, 1590)], "#4a3226", 6)                     # slanted desk top
    poly(c, [(5790, 1590), (6300, 1520), (6300, FY), (5790, FY)], "#3e2a20", 6)
    atlas(c, t)
def atlas(c, t):
    """Old star chart on the desk: stars joined into a mural quadrant, its name written beside it."""
    poly(c, [(5810, 1120), (6260, 1110), (6280, 1500), (5800, 1510)], "#e4d3ae", 5)
    c.set_source_rgba(.45, .35, .25, .35); c.set_line_width(2)
    for k in range(6): c.move_to(5810, 1170 + k * 60); c.line_to(6270, 1160 + k * 60); c.stroke()
    erase = .62 * cl((t - 28.0) / 1.0) if t > 27.9 else 0; ink = (1 - erase) * (.55 + .45 * win(t, 24.4, 27.2, .4))
    if ink > .02:
        c.set_source_rgba(.35, .22, .12, ink); c.set_line_width(5)                                   # the quadrant figure
        c.move_to(*QM[0]); [c.line_to(*p) for p in QM[1:4]]; c.line_to(*QM[4]); c.line_to(*QM[5]); c.line_to(*QM[0]); c.stroke()
        c.new_path(); c.arc(5880, 1420, 280, -math.pi / 2 + .25, -.25); c.stroke()
        for k in range(9): an = -math.pi / 2 + .25 + k * (math.pi / 2 - .5) / 8; c.move_to(5880 + 262 * math.cos(an), 1420 + 262 * math.sin(an)); c.line_to(5880 + 280 * math.cos(an), 1420 + 280 * math.sin(an)); c.stroke()
        c.select_font_face("Georgia", 1, 0); c.set_font_size(30); c.move_to(5850, 1475); c.show_text("Quadrans Muralis")
    for (sx, sy) in QM + [(5850, 1160), (6200, 1180), (6230, 1400), (5840, 1330)]: c.set_source_rgba(.2, .14, .1, 1); star_icon_ink(c, sx, sy)
    if t > 27.95:                                                                                    # red pencil strike
        c.set_source_rgba(.75, .12, .1, .95); c.set_line_width(11); c.set_line_cap(1)
        u = ease((t - 27.95) / .35); c.move_to(5870, 1170); c.line_to(5870 + 330 * u, 1170 + 280 * u); c.stroke()
        u = ease((t - 28.35) / .35)
        if u > 0: c.move_to(6200, 1170); c.line_to(6200 - 330 * u, 1170 + 280 * u); c.stroke()
def star_icon_ink(c, x, y):
    c.new_path(); c.arc(x, y, 7, 0, 6.3); c.fill()
def astro(c, t):
    acting.LIGHT = dict(x=5560, shade=.22, rim=(1, .9, .7), rim_a=.35, rim_w=4)
    ex = "unsure" if t < 24.3 else ("smug" if t > 27.9 else "idle"); po = POSE["POINT_R"] if 27.25 < t < 28.75 else (POSE["CROSS_LOW"] if t < 24.3 or t > 28.75 else POSE["HEART"])
    act(c, "man", ASTRO, 6425, 1900, 1.0, t, ex, po, 30, face="left", look_at=(6050, 1300))
    acting.LIGHT = None

# ------------------------------------------------ town walk
def town_people(c, t):
    if 38.3 < t < 39.95:
        acting.LIGHT = dict(x=2330 if t > 39.0 else 1760, shade=.28, rim=(1, .82, .5), rim_a=.45, rim_w=5)
        x = 1950 + 620 * ease((t - 38.4) / 1.5); SD.draw(c, "man", HERO, x, (t - 38.4) * 1.25, "walk", "idle", 1930)
        acting.LIGHT = None

# ------------------------------------------------ world
def world(c, t, v):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z
    if lo < BR1 and hi > BR0 and 4.9 < t < 13.5:
        bedroom(c, t); acting.LIGHT = dict(x=BWIN[0] + 200, shade=.3, rim=(.6, .75, 1), rim_a=.4, rim_w=4); sleeper(c, t); acting.LIGHT = None; return
    if lo < OB1 and hi > OB0 and 22.9 < t < 29.95 and v.y > 1000:
        observatory(c, t); astro(c, t); return
    sky(c, v, t); stars(c, v, t)
    if v.y < -2000:
        sun_glow(c); trail(c, t); earth(c, t, north=ease((t - 36.5) / .5) if t > 36.3 else 0); sparks(c, t); rock(c, t); return
    if moon_k(t) > 0 and hi > 3000:
        k = moon_k(t); mx, my = 3330, 640 - 30 * (t - 30)
        glow(c, mx, my, 900, "#dfe8ff", .55 * k); c.set_source_rgba(.96, .96, .92, k); c.arc(mx, my, 170, 0, 6.3); c.fill()
        for cx, cy, r in ((-45, -30, 34), (55, 40, 26), (12, 70, 17)): c.set_source_rgba(.75, .76, .78, .7 * k); c.arc(mx + cx, my + cy, r, 0, 6.3); c.fill()
    meteors(c, v, t); fireballs(c, t)
    if 39.8 < t < 41.6 and hi > 3600: ne_arrow(c, t)
    if hi > 2300 and lo < 5000: hill(c, t, lo, hi)
    if lo < 2700: town(c, t, lo, min(hi, 2700))
    if hi > 2300 and lo < 5000: hill_people(c, t)
    town_people(c, t)
def ne_arrow(c, t):
    k = ease((t - 39.95) / .35) * (1 - ease((t - 41.35) / .25)); x, y = RAD
    if k <= 0: return
    x, y = 3900, 1190
    glow(c, x, y, 260, "#ffe2a0", .55 * k)
    c.set_line_cap(1)
    for i in range(6):                                                                       # shooting stars streaking out of the radiant
        an = 2.4 + i * .42; p = ((t - 39.9) * 1.3 + i * .37) % 1; r1 = 60 + 520 * p; r2 = r1 + 170
        g = cairo.LinearGradient(x + r2 * math.cos(an), y + r2 * math.sin(an), x + r1 * math.cos(an), y + r1 * math.sin(an)); g.add_color_stop_rgba(0, 1, 1, .95, k * (1 - p)); g.add_color_stop_rgba(1, .7, .8, 1, 0)
        c.set_source(g); c.set_line_width(7); c.move_to(x + r1 * math.cos(an), y + r1 * math.sin(an)); c.line_to(x + r2 * math.cos(an), y + r2 * math.sin(an)); c.stroke()
    c.set_source_rgba(1, 1, .9, k); c.arc(x, y, 18, 0, 6.3); c.fill()
    c.save(); c.translate(x, y - 190); c.scale(k, k); c.select_font_face("Poppins", 0, 1); c.set_font_size(78); e = c.text_extents("NE")
    c.set_source_rgba(.04, .06, .15, .88); rr(c, -e[2] / 2 - 24, -66, e[2] / 2 + 24, 26, 26); c.fill(); c.set_source_rgb(1, .85, .45); c.move_to(-e[2] / 2 - e[0], 0); c.show_text("NE"); c.restore()

def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI (screen space)
def pov_phone(c, t):
    """Your phone, first person: held at 44.2, slid into your jeans pocket, back out for the glare, then the alarm."""
    if not 44.2 <= t < 49.1: return
    pk_up = ease((t - 44.65) / .45) * (1 - ease((t - 45.55) / .35))                    # jeans pocket rising into view (looking down)
    if t < 44.7: y = 1150
    elif t < 45.55: y = 1150 + 620 * ease((t - 44.75) / .7)                              # into the pocket
    elif t < 48.88: y = 1770 - 620 * back(min(1, (t - 45.55) / .35))                     # out again: glare, then the alarm
    else: y = 1150 + 1100 * ease((t - 48.88) / .25)
    x = 540; w, h = 420, 820; sk = (.84, .6, .45); OL_ = (.17, .14, .19)
    gk = glare_k(t)
    if gk > 0: c.set_source_rgba(.01, .015, .04, .86 * gk); c.paint()                    # your eyes lose the dark: the sky goes black
    if pk_up > 0:                                                                          # back of the pocket (dark inside)
        top = 1920 - 700 * pk_up; c.set_source_rgb(.1, .13, .22); c.rectangle(0, top, 1080, 800); c.fill()
    c.save(); c.translate(x, y)
    sl = _mute(HERO["top"], 1, .85); c.set_source_rgb(*sl)                                 # sleeve + wrist from the bottom of the screen
    c.move_to(-170, h / 2 + 900); c.line_to(-70, h / 2 + 120); c.line_to(170, h / 2 + 100); c.line_to(230, h / 2 + 900); c.close_path(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(4); c.stroke()
    c.set_source_rgb(*sk); c.save(); c.translate(40, h / 2 - 40); c.scale(1, .8); c.arc(0, 0, 210, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()   # palm behind the phone
    c.set_source_rgba(0, 0, 0, .35); rr(c, -w / 2 + 14, -h / 2 + 20, w / 2 + 14, h / 2 + 20, 60); c.fill()
    rr(c, -w / 2, -h / 2, w / 2, h / 2, 60); c.set_source_rgb(.09, .09, .11); c.fill_preserve(); c.set_source_rgba(.6, .6, .65, 1); c.set_line_width(4); c.stroke()
    on = 45.75 < t < 47.75; alarm = t >= 48.12
    if on:
        g = cairo.LinearGradient(0, -h / 2, 0, h / 2); g.add_color_stop_rgb(0, .92, .95, 1); g.add_color_stop_rgb(1, .78, .86, 1); c.set_source(g); rr(c, -w / 2 + 18, -h / 2 + 18, w / 2 - 18, h / 2 - 18, 46); c.fill()
        for k in range(5): c.set_source_rgba(.2, .3, .5, .35); rr(c, -w / 2 + 50, -h / 2 + 120 + k * 120, w / 2 - 50, -h / 2 + 200 + k * 120, 18); c.fill()
    elif alarm:
        c.set_source_rgb(.05, .02, .02); rr(c, -w / 2 + 18, -h / 2 + 18, w / 2 - 18, h / 2 - 18, 46); c.fill()
        c.select_font_face("Poppins", 0, 1); c.set_font_size(104); c.set_source_rgb(.85, .25, .2); e = c.text_extents("3:30"); c.move_to(-e[2] / 2 - e[0], -60); c.show_text("3:30")
        c.set_font_size(44); e = c.text_extents("AM  MON"); c.move_to(-e[2] / 2 - e[0], 10); c.show_text("AM  MON")
        u = ease((t - 48.4) / .2); rr(c, -80, 90, 80, 170, 40); c.set_source_rgb(*mix((.3, .3, .32), (.75, .2, .15), u)); c.fill()
        c.set_source_rgb(.9, .88, .86); c.arc(-40 + 80 * u, 130, 32, 0, 6.3); c.fill()
    c.set_line_width(4)
    for k in range(4):                                                                     # fingertips curling round the left edge
        c.set_source_rgb(*sk); rr(c, -w / 2 - 30, 30 + k * 74, -w / 2 + 30, 82 + k * 74, 25); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()
    c.set_source_rgb(*sk); c.save(); c.translate(w / 2 - 6, 150); c.rotate(-.45); c.scale(1, 2.2); c.arc(0, 0, 38, 0, 6.3); c.restore(); c.fill_preserve()   # thumb over the right edge
    c.set_source_rgba(*OL_, 1); c.stroke()
    c.restore()
    if pk_up > 0:                                                                          # front of the jeans pocket, covering what goes in
        top = 1920 - 700 * pk_up; den = (.24, .33, .52)
        c.set_source_rgb(*den); c.move_to(0, top + 120); c.curve_to(300, top + 40, 760, top + 40, 1080, top + 120); c.line_to(1080, 1920); c.line_to(0, 1920); c.close_path(); c.fill_preserve()
        c.set_source_rgba(*OL_, 1); c.set_line_width(6); c.stroke()
        c.set_source_rgba(.06, .08, .14, .9); c.move_to(160, top + 98); c.curve_to(380, top + 52, 700, top + 52, 920, top + 98); c.curve_to(700, top + 150, 380, top + 150, 160, top + 98); c.fill()   # the pocket opening
        c.set_source_rgba(.95, .75, .35, .85); c.set_line_width(4); c.set_dash([16, 10]); c.move_to(0, top + 190); c.curve_to(300, top + 110, 760, top + 110, 1080, top + 190); c.stroke(); c.set_dash([])
        for rx_ in (150, 930): c.set_source_rgb(.85, .66, .3); c.arc(rx_, top + 100, 13, 0, 6.3); c.fill()   # rivets
        c.set_source_rgba(1, 1, 1, .06); c.rectangle(0, top + 220, 1080, 1920); c.fill()
    if on:
        k = glare_k(t); g = cairo.RadialGradient(540, 1150, 100, 540, 1150, 900); g.add_color_stop_rgba(0, .85, .9, 1, .55 * k); g.add_color_stop_rgba(1, .85, .9, 1, 0); c.set_source(g); c.paint()
def labels(c, t):
    """Key words only (x<930, y<1480 on screen)."""
    if 7.6 < t < 9.6: tag(c, 540, 470, "DAYS", cl((t - 7.7) / .3), 70, "#ffcf6a")
    if 10.35 < t < 11.9: tag(c, 540, 470, "QUADRANTIDS", cl((t - 10.45) / .3), 62, "#ffffff")
    if 12.35 < t < 13.4: tag(c, 540, 470, "6 HOURS", cl((t - 12.45) / .3), 78, "#ffcf6a")
    if 13.75 < t < 15.9: tag(c, 540, 330, "UP TO 100 AN HOUR", cl((t - 13.85) / .3), 60, "#ffcf6a")
    if 21.9 < t < 22.95: tag(c, 540, 330, "DEAD COMET?", cl((t - 22.0) / .3), 64, "#ffffff")
    if 23.35 < t < 25.2: tag(c, 540, 330, "1922", cl((t - 23.4) / .3), 78, "#f4e3c0")
    if 28.65 < t < 29.85: stamp(c, 560, 420, "DELETED 1922", t - 28.7)
    if 30.1 < t < 32.25: tag(c, 540, 330, "2026", cl((t - 30.2) / .3), 80, "#ffffff")
    if 32.3 < t < 35.25: tag(c, 540, 330, "2027", cl((t - 32.4) / .3), 80, "#ffcf6a")
    if 36.65 < t < 38.4: tag(c, 540, 300, "NORTHERN HALF", cl((t - 36.75) / .3), 62, "#ffcf6a")
    if 40.6 < t < 41.42: tag(c, 540, 300, "AFTER MIDNIGHT", cl((t - 40.7) / .2), 58, "#ffffff")
    if 41.6 < t < 44.15: tag(c, 540, 300, "MONDAY, BEFORE DAWN", cl((t - 41.7) / .3), 56, "#ffcf6a")
    if 46.3 < t < 47.85:
        k = cl((t - 46.35) / .25); tag(c, 540, 300, "NIGHT VISION", k, 58, "#ffffff")
        lv = 1 - ease((t - 46.5) / .9); c.set_source_rgba(.04, .06, .15, .9 * k); rr(c, 340, 345, 740, 385, 18); c.fill(); c.set_source_rgba(1, .8, .3, k); rr(c, 348, 352, 348 + 384 * lv + 1, 378, 13); c.fill()
def stamp(c, x, y, txt, u):
    k = ease(u / .18); s = (1.8 - .8 * k) * .8
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(-.12); c.scale(s, s); c.select_font_face("Poppins", 0, 1); c.set_font_size(84); e = c.text_extents(txt)
    rr(c, -e[2] / 2 - 30, -70, e[2] / 2 + 30, 34, 14); c.set_source_rgba(.97, .94, .88, .95 * k); c.fill_preserve(); c.set_source_rgba(.75, .16, .14, .92 * k); c.set_line_width(12); c.stroke()
    c.set_source_rgba(.75, .16, .14, k); c.move_to(-e[2] / 2 - e[0], 6); c.show_text(txt); c.restore()
def U_world(c, lt):
    calendar_hook(c, lt); pov_phone(c, lt); labels(c, lt)

CW = [("MON", "28", 0), ("TUE", "29", 0), ("WED", "30", 0), ("THU", "31", 0), ("FRI", "1", 1), ("SAT", "2", 1), ("SUN", "3", 1)]
def calendar_hook(c, t):
    """'This Sunday night': a calendar, Sunday the 3rd already night, circled and pointed at (pulsing); then we zoom into it."""
    if t < 1.25: a, z = 1 - ease((t - .95) / .3), 1 + 3.2 * ease((t - .95) / .3) ** 1.6
    elif t > 49.3: a, z = ease((t - 49.3) / .3), 1.0
    else: return
    if a <= 0: return
    tt = 0 if t > 49.3 else t; pulse = .5 - .5 * math.cos(tt * 7)
    X0, X1, Y0 = 90, 990, 560; cw = (X1 - X0) / 7; sx, sy = X0 + cw * 6.5, Y0 + 300           # SUN 3 cell centre
    c.save(); c.translate(sx, sy); c.scale(z, z); c.translate(-sx, -sy); c.push_group()
    c.set_source_rgba(0, 0, 0, .35); rr(c, X0 + 14, Y0 + 18, X1 + 14, Y0 + 718, 30); c.fill()
    rr(c, X0, Y0, X1, Y0 + 700, 30); c.set_source_rgb(.95, .93, .88); c.fill()
    c.save(); rr(c, X0, Y0, X1, Y0 + 700, 30); c.clip(); c.set_source_rgb(.62, .2, .18); c.rectangle(X0, Y0, X1 - X0, 100); c.fill(); c.restore()
    text(c, "JANUARY 2027", (X0 + X1) / 2, Y0 + 70, 58, (1, .97, .92))
    c.set_source_rgba(.4, .35, .35, .25); c.set_line_width(3)
    for k in range(1, 7): c.move_to(X0 + cw * k, Y0 + 165); c.line_to(X0 + cw * k, Y0 + 690); c.stroke()
    c.move_to(X0 + 10, Y0 + 445); c.line_to(X1 - 10, Y0 + 445); c.stroke()
    for i, (dn, num, cur) in enumerate(CW):
        cx = X0 + cw * (i + .5)
        text(c, dn, cx, Y0 + 145, 32, (.35, .3, .32) if i < 6 else (.62, .2, .18))
        if i == 6:                                                                     # Sunday is night
            c.set_source_rgb(.07, .09, .22); rr(c, cx - cw / 2 + 8, Y0 + 168, cx + cw / 2 - 8, Y0 + 436, 18); c.fill()
            for (ox, oy) in ((-32, -60), (28, -96), (38, -10), (-18, 50), (-40, 10)): c.set_source_rgba(1, 1, .9, .6 + .4 * math.sin(tt * 9 + ox)); c.arc(cx + ox, Y0 + 300 + oy, 3.2, 0, 6.3); c.fill()
            c.set_source_rgb(1, .95, .8); c.arc(cx + 26, Y0 + 212, 22, 0, 6.3); c.fill(); c.set_source_rgb(.07, .09, .22); c.arc(cx + 36, Y0 + 206, 20, 0, 6.3); c.fill()   # crescent
            for k_ in range(2):
                p = ((tt * 1.4 + k_ * .5) % 1); c.set_source_rgba(1, 1, 1, 1 - p); c.set_line_width(4); c.set_line_cap(1)
                c.move_to(cx - 20 + 70 * p, Y0 + 250 + 120 * p + k_ * 60); c.line_to(cx - 50 + 70 * p, Y0 + 232 + 120 * p + k_ * 60); c.stroke()
        text(c, num, cx, Y0 + 340, 84, (.74, .72, .72) if not cur else ((1, 1, 1) if i == 6 else (.2, .18, .22)))
        text(c, str(4 + i), cx, Y0 + 600, 60, (.45, .42, .44))
    c.set_source_rgb(.9, .15, .12); c.set_line_width(12); c.set_line_cap(1); c.new_path()      # red marker ring round Sunday, pulsing
    c.save(); c.translate(sx, sy + 4); c.scale(1 + .06 * pulse, (1 + .06 * pulse) * 1.55); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    c.save(); c.translate(sx - 150 - 18 * pulse, sy + 330 + 18 * pulse); c.rotate(-1.0)         # arrow pointing at it, bobbing
    c.set_source_rgba(.9, .15, .12, a); c.move_to(-150, -22); c.line_to(40, -22); c.line_to(40, -58); c.line_to(125, 0); c.line_to(40, 58); c.line_to(40, 22); c.line_to(-150, 22); c.close_path(); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, .9 * a); c.set_line_width(6); c.stroke(); c.restore()

def title(c):
    rr(c, 40, 200, 940, 470, 40); c.set_source_rgba(.04, .06, .15, .9); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(58); ws = [c.text_extents(q)[4] for q in ("UP TO ", "100", " SHOOTING STARS")]; x0 = 490 - sum(ws) / 2
    outline_text(c, "UP TO", x0 + c.text_extents("UP TO")[4] / 2, 310, 58, "#ffffff", 10); outline_text(c, "100", x0 + ws[0] + ws[1] / 2, 310, 58, "#ff5a4a", 10)
    outline_text(c, "SHOOTING STARS", x0 + ws[0] + ws[1] + c.text_extents(" ")[4] + c.text_extents("SHOOTING STARS")[4] / 2, 310, 58, "#ffffff", 10)
    outline_text(c, "AN HOUR, THIS SUNDAY", 490, 418, 56, "#ffcf6a", 10)

# ------------------------------------------------ captions
PHRASES = ["This Sunday night,", "the sky puts on", "one of the best shows", "of the year...", "and most people", "will sleep", "right through it.", "Here's the catch.",
           "Most meteor showers", "last for days.", "This one,", "the Quadrantids,", "peaks for only", "about six hours.", "Up to a hundred", "shooting stars an hour...", "then it's over.",
           "Every January,", "Earth flies through", "a trail of dust", "from a space rock", "that scientists think", "could be a dead comet.", "And the strangest part?", "It's named after",
           "a constellation", "that doesn't exist", "anymore.", "Astronomers deleted it", "in nineteen twenty-two.", "Last year,", "a full moon", "washed it out.", "This year,",
           "the sky's dark...", "and it's famous", "for fireballs.", "So if you're in", "the northern half", "of the world,", "get away", "from streetlights", "and look north-east",
           "after midnight.", "The best views come", "right before dawn", "on Monday.", "Keep your phone", "in your pocket.", "One glance", "at the screen", "wrecks your night vision.",
           "Set an alarm.", "Because..."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    y = 1500 if t > 43.93 else (520 if t < 2.55 else 1360)
    c.save(); c.translate(-40, 0); r = karaoke(c, t, WORDS, CAP, END, y=y, maxw=740); c.restore(); return r

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))

_VIG = {}
def grade(img, t):
    """Night grade: slightly cool, a little less saturation, soft vignette; sepia for 1922."""
    bgr = img[:, :, :3]; hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = (hsv[:, :, 1] * .9).astype(np.uint8); bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    x = np.arange(256, dtype=np.float32) / 255; lum = x * 255
    L = [np.clip(lum + 10 * (1 - x) - 2 * x, 0, 255), np.clip(lum + 2 * (1 - x), 0, 255), np.clip(lum - 4 * (1 - x) + 4 * x, 0, 255)]
    for ch in range(3): bgr[:, :, ch] = cv2.LUT(bgr[:, :, ch], L[ch].astype(np.uint8))
    h, w = bgr.shape[:2]
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
        _VIG[(h, w)] = cv2.resize(np.clip(1 - .32 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1), (w, h)).astype(np.float32)[:, :, None]
    out = img.copy(); out[:, :, :3] = (bgr.astype(np.float32) * _VIG[(h, w)]).astype(np.uint8)
    if 22.95 <= t < 29.95:
        g_ = cv2.cvtColor(out[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
        sep = np.dstack([g_ * .78, g_ * .93, np.minimum(255, g_ * 1.1 + 12)]).clip(0, 255).astype(np.uint8)
        out[:, :, :3] = cv2.addWeighted(out[:, :, :3], .4, sep, .6, 0)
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
        if near < .12: img = zoom_blur(img, 1 - near / .12)
        else:
            a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
            if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
            if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
    img = grade(np.ascontiguousarray(img), t if t < END - .35 else 0.0)
    if t < END - .35:
        for T in (2.4, 28.7, 35.45): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/qs.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "quads", "/home/claude/quads_v.mp4", only)
