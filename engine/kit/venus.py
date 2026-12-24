"""Venus this Sunday (Fri 1 Jan 2027 08:00): 'That Bright Star Before Sunrise Isn't a Star'. Grown-up look, one continuous world.
python3 venus.py beats | sheet t1 t2 ... | render   (ONLY=a,b to re-render a range)"""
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

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/venus/words.json"))]
END = 57.6

BEATS = [(0.0, "HOUSE frame 1: you lean out of your window at dawn, Venus blazing + crescent moon; title THIS SUNDAY"),
         (2.4, "SKY: tilt up to the 'star', push in; NOT A STAR stamp; zoom into it"),
         (4.95, "SPACE: it's a whole planet, Venus globe turning (VENUS)"),
         (7.18, "BEDROOM: pull back out of the window, you pull the curtain open (all you need is a window)"),
         (8.83, "NIGHT SKY: Venus vs the stars, 10x BRIGHTER card"),
         (11.75, "NIGHT SKY -> AIRLINER over the ocean, Venus ahead"),
         (13.75, "COCKPIT: the co-pilot wakes from a nap, altimeter 35,000"),
         (16.4, "POV windscreen: Venus ahead, a ghost plane outline over it (ANOTHER PLANE?)"),
         (17.9, "SPACE: push on the globe, it turns ominous on 'horrifying'"),
         (20.9, "DAWN SKY wide: SUNDAY 3 JAN, arc from the sun to Venus, 47 deg, FARTHEST FROM THE SUN"),
         (24.6, "HOUSE: the crescent moon slides in beside Venus, you grin (CRESCENT MOON)"),
         (26.45, "BEDROOM night: POV phone, alarm set 7:00 VENUS; rings; 1 HOUR BEFORE SUNRISE"),
         (28.2, "GARDEN: you step out, look up south-east (SOUTH-EAST)"),
         (29.95, "POV: your fist at arm's length, Venus on top, moon one fist down-right"),
         (34.42, "GARDEN: your face, curious; tilt up to the light; zoom in"),
         (37.55, "SPACE lineup: heat bars, Venus the hottest (HOTTEST PLANET)"),
         (39.65, "VENUS SURFACE: a lead block melts (LEAD)"),
         (41.3, "VENUS SURFACE: tilt up to acid clouds dripping (SULFURIC ACID)"),
         (42.85, "VENUS SURFACE: a can crushes flat"),
         (44.45, "OCEAN: dive down past a sub, depth gauge to NEARLY 1 KM"),
         (47.2, "SPACE: acid clouds shine; sunlight bounces off, follow it to Earth"),
         (51.45, "GARDEN: the light lands on your face"),
         (52.35, "GARDEN wide: days pass, the moon drifts off (BACK IN FEBRUARY)"),
         (55.1, "FRIEND'S ROOM: you yank the duvet off your mate"),
         (57.3, "back to frame 1 (loop)")]

# ------------------------------------------------ cast
def _mute(col, s=.6, v=.93):
    if isinstance(col, str): col = H_(col)
    h, sa, va = colorsys.rgb_to_hsv(*col[:3]); return colorsys.hsv_to_rgb(h, sa * s, va * v)
def base(d, **k): d = dict(d); d.update(k); return d
HERO = guy(3, moutfit="hoodie", top=_mute("#b5543a", .75), top2=H_("#e9dccb"), hair=H_("#2e2018"), hstyle="short", beard=None, stubble=False, glasses=False,
           pants=H_("#2f3b52"), shoe=H_("#e8e6e1"), skin=H_("#d9a07c"), eye=.13, hsq=1.1)
MATE = guy(22, moutfit="tee", top=_mute("#4f6a8a"), top2=_mute("#4f6a8a"), hair=H_("#1c1410"), hstyle="short", beard=None, stubble=True, glasses=False, skin=H_("#8d5a3e"), eye=.13, hsq=1.1)
def pilot_shirt(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 7, bt + 14), (cx + 7, bt + 14), (cx + 10, bt + tb * .62), (cx, bt + tb * .7), (cx - 10, bt + tb * .62)], H_("#1f2a44"))
    for s in (-1, 1):
        x0 = cx + s * 48; A.poly([(x0 - 26, bt + 2), (x0 + 26, bt + 2), (x0 + 26, bt + 22), (x0 - 26, bt + 22)], H_("#1f2a44"))
        for k in range(3): ctx.set_source_rgb(.92, .76, .32); ctx.rectangle(x0 - 20 + k * 14, bt + 6, 8, 12); ctx.fill()
FO = guy(31, moutfit="tee", top=H_("#eef0f2"), top2=H_("#eef0f2"), hair=H_("#3a2a20"), hstyle="short", beard=None, stubble=True, glasses=False, skin=H_("#c68863"), eye=.13, hsq=1.1)
CAPT = guy(47, moutfit="tee", top=H_("#eef0f2"), top2=H_("#eef0f2"), hair=H_("#8a8a8a"), hstyle="short", beard="tache", stubble=False, glasses=False, skin=H_("#9a6a48"), eye=.13, hsq=1.1)
FO["over_torso"] = pilot_shirt; CAPT["over_torso"] = pilot_shirt
SUBP = base(MUMK, woutfit="jumper", top=_mute("#c9a03a"), top2=_mute("#c9a03a"), whair="bun", hair=H_("#1a1210"), skin=H_("#a8714f"), necklace=False, glasses=False, eye=.14, hsq=1.1)
def suit(ctx, A, st, cx, bt, tb, hip_y, g):
    A.poly([(cx - 46, bt + 40), (cx + 46, bt + 40), (cx + 46, bt + 104), (cx - 46, bt + 104)], H_("#c9ccd4"))
    for k, colr in enumerate(((.95, .3, .2), (.3, .85, .45), (.95, .8, .3))): ctx.set_source_rgb(*colr); ctx.new_path(); ctx.arc(cx - 24 + k * 24, bt + 72, 8, 0, 6.3); ctx.fill()
    A.poly([(cx - 74, hip_y - 34), (cx + 74, hip_y - 34), (cx + 76, hip_y - 8), (cx - 76, hip_y - 8)], H_("#8a8e98")); ctx.new_path()
ASTRO = guy(58, moutfit="jumper", top=H_("#eceef2"), top2=H_("#eceef2"), pants=H_("#e2e4ea"), shoe=H_("#7a7e88"), sole=H_("#4a4e58"), hair=H_("#2a1e16"), hstyle="short", beard=None, stubble=False,
            glasses=False, skin=H_("#c68863"), eye=.13, hsq=1.1)
ASTRO["over_torso"] = suit
for _d in (HERO, MATE, FO, CAPT, ASTRO): _d.update(arm_u=150, arm_f=128)
POSE["POINT_UP"] = dict(L=(20, 10, False), R=(140, 172, False))
POSE["CROSS_LOW"] = dict(L=(5, -120, True), R=(5, -120, True))
POSE["CURTAIN"] = dict(L=(20, 10, False), R=(95, 60, False))          # arm out to the side, holding the curtain
POSE["PULL"] = dict(L=(70, 40, False), R=(70, 40, False))             # both arms forward, pulling the duvet
POSE["STRETCH"] = dict(L=(150, 170, True), R=(150, 170, True))
POSE["DOWN"] = dict(L=(10, 5, False), R=(12, 5, False))
POSE["PT_DIAG"] = dict(L=(20, 10, False), R=(128, 134, False))
POSE["PT_UL2"] = dict(L=(128, 134, False), R=(20, 10, False))
POSE["SHIELD"] = dict(L=(120, 150, True), R=(25, 15, False))
POSE["CURT_L"] = dict(L=(85, 95, False), R=(20, 10, False))
POSE["PT_DOWN_L"] = dict(L=(48, 40, False), R=(20, 10, False))
POSE["POCKET"] = dict(L=(10, -80, True), R=(10, -80, True))
POSE["ONE_UP_L"] = dict(L=(110, 160, True), R=(20, 10, False))
POSE["POINT_UL"] = dict(L=(128, 134, False), R=(20, 10, False))         # pointing up-left at Venus

# ------------------------------------------------ world layout
GY = 1800
VEN = (400, 772); MOONP = (575, 815)                                 # frame 1 sky (world = screen at F1)
WIN0, WIN1, WINT, WINB = 520, 860, 1000, 1420                        # your upstairs window (outside view)
HX, HFY = 690, 1902
F1 = (545, 975, 1.6)
SUNP = (-560, 1830)                                                  # the sun, just under the horizon
BR0, BR1 = -3300, -900; BWIN = (-2050, 1130); BWW, BWH = 520, 470    # your bedroom (inside)
VG = (12000, -5000); VR = 620                                        # Venus globe in space
EARTHP = (14400, -4760)
NS0, NS1 = 39000, 45500; NSV = (40800, 620)                          # night sky over the ocean
PLANE0 = (41650, 880); PS = .72
CK = 50750                                                           # cockpit interior
GD0, GD1 = -7200, -3600; GVEN = (-5600, 700); GMOON = (GVEN[0] + 190, GVEN[1] + 210); GDOOR = -4150
LU = (60000, -3000)                                                  # planet lineup
VS0, VS1 = 69800, 72600                                              # Venus surface
OC = 81000                                                           # ocean
B2X = -9000                                                          # your mate's room

def plane_x(t): return PLANE0[0] + 160 - 110 * (t - 11.5)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u, s=1.7): u = max(0.0, min(1.0, u)) - 1; return 1 + u * u * ((s + 1) * u + s)
def win(t, a, b, f=.25): return ease((t - a) / f) * (1 - ease((t - b) / f))

FC = (GVEN[0] + 65, GVEN[1] + 188, 1.7)                              # fist POV framing
CAMK = [(0, *F1), (2.25, 562, 998, 1.7), (2.75, VEN[0] - 95, VEN[1] + 40, 2.0), (4.3, VEN[0], VEN[1], 2.7), (4.93, VEN[0], VEN[1], 11),        # tilt up, push into the 'star'
        (4.95, VG[0], VG[1], .42), (6.95, VG[0] - 20, VG[1], 1.0), (7.16, VG[0], VG[1], .3),                                  # SPACE: the globe
        (7.18, BWIN[0] - 40, BWIN[1] - 60, 3.0), (7.45, -1930, 1250, 1.16), (8.55, -1960, 1220, 1.22), (8.81, BWIN[0] - 40, BWIN[1] - 60, 4.5),   # bedroom, curtain
        (8.83, NSV[0] - 180, NSV[1] - 60, 1.35), (11.45, NSV[0] + 120, NSV[1] - 190, 1.0),                                                  # night sky, 10x brighter
        (11.75, 41450, 820, .56), (13.2, 41420, 840, .74), (13.45, plane_x(13.45) - 230, 850, 1.1), (13.73, plane_x(13.73) - 274, 860, 4.2),  # airliner, into the cockpit
        (13.75, CK + 20, 1250, 1.16), (16.38, CK + 20, 1225, 1.06),                                                                     # cockpit
        (16.4, NSV[0] + 160, NSV[1] + 60, 1.35), (17.55, NSV[0] + 130, NSV[1] + 20, 1.6), (17.88, NSV[0], NSV[1], 9),               # POV windscreen, into Venus
        (17.9, VG[0], VG[1], .6), (20.6, VG[0] + 40, VG[1] + 30, 1.15), (20.88, VG[0], VG[1], .3),                               # globe, ominous
        (20.9, 200, 1180, .58), (22.3, 150, 1150, .64), (24.3, 220, 1100, .74),                                                                         # dawn sky wide, the arc
        (24.85, 560, 1050, 1.02), (26.3, 600, 1120, 1.12), (26.43, 690, 1200, 3.4),                                             # down to your window, moon slides in
        (26.45, -2050, 1300, 1.6), (27.98, -2060, 1300, 1.55), (28.18, BWIN[0], BWIN[1], 4.0),                                   # bedroom night (phone POV), out the window
        (28.2, -4560, 1330, .98), (28.9, -4800, 1300, 1.0), (29.4, -5150, 1150, .85), (29.9, -5160, 1140, .88),                                                                    # garden, you step out
        (29.95, FC[0] - 40, FC[1] + 30, 1.62), (34.35, FC[0] + 30, FC[1] + 10, 1.95),                                                                     # fist POV
        (34.42, -4950, 1170, 2.6), (36.2, -4955, 1160, 2.4), (36.6, GVEN[0] + 10, GVEN[1] + 30, 1.5), (37.3, GVEN[0], GVEN[1] + 10, 1.75), (37.53, *GVEN, 10),      # your face, tilt up, into the light
        (37.55, LU[0] + 800, LU[1] - 170, .5), (39.42, LU[0] + 700, LU[1] - 160, .55), (39.63, LU[0] + 520, LU[1], 4),           # lineup, into Venus
        (39.65, 70950, 1440, 1.4), (41.2, 70975, 1430, 1.46), (41.6, 70900, 1000, 1.02), (42.75, 70950, 960, 1.08),              # surface: lead, then acid clouds
        (43.1, 71110, 1470, 1.32), (44.2, 71130, 1520, 1.45), (44.43, 71180, 1740, 5),                                         # the can
        (44.45, OC, 380, 1.0), (46.7, OC, 4980, 1.0), (47.18, OC, 5000, 1.04),                                                   # ocean dive
        (47.2, VG[0] - 60, VG[1], .82), (49.55, VG[0] - 200, VG[1] - 150, .9), (50.15, VG[0] - 120, VG[1] - 120, .72),                    # acid clouds shine
        (51.15, EARTHP[0] - 120, EARTHP[1], 1.1), (51.43, *EARTHP, 6),                                                          # follow the light to Earth
        (51.45, -4955, 1165, 2.7), (52.3, -4955, 1160, 2.85),                                                                  # your face
        (52.95, -5250, 1170, .82), (54.7, -5200, 1150, .86), (55.08, -4000, 1060, 3.5),                                         # garden wide, moon drifts; up to the house
        (55.1, -8790, 1330, .98), (56.85, -8780, 1340, 1.0), (57.28, B2X - 800, 1110, 3.2),                            # mate's room
        (57.3, 690, 1150, 2.2), (57.56, *F1), (END, *F1)]
JUMPS = (4.95, 7.18, 8.83, 13.75, 16.4, 17.9, 20.9, 26.45, 28.2, 29.95, 34.42, 37.55, 39.65, 44.45, 47.2, 51.45, 55.1, 57.3)
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        if 11.75 <= t < 13.75: x += -45 * (t - 11.75) * .0                                    # (plane drift is in the keys)
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.25, z), 0)
CAM = Cam()
def vb(v): return v.x - 560 / v.z, v.x + 560 / v.z, v.y - 1000 / v.z, v.y + 1000 / v.z

def rr(c, x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); c.new_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()
def poly(c, pts, col, ol=6):
    A = Art(c, ol, OLC); A.poly(pts, H_(col) if isinstance(col, str) else col, smooth=False)
def col_(x): return H_(x) if isinstance(x, str) else x
def mix(a, b, k): a, b = col_(a), col_(b); return tuple(p + (q - p) * k for p, q in zip(a, b))
def wtext(c, s, x, y, size, col, a=1.0):
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s); c.set_source_rgba(*col_(col)[:3], a); c.move_to(x - e[2] / 2 - e[0], y); c.show_text(s); c.new_path()

# ------------------------------------------------ sky things
def venus_pt(c, x, y, s=1.0, t=0.0, a=1.0):
    """Venus as you see it: a blazing white point with soft glow and four thin spikes."""
    if a <= 0: return
    tw = 1 + .07 * math.sin(t * 6.3) + .04 * math.sin(t * 11.7)
    glow(c, x, y, 330 * s, "#fff2d6", .32 * a); glow(c, x, y, 120 * s * tw, "#ffffff", .75 * a)
    c.set_line_cap(1)
    for ang, L in ((0, 1), (math.pi / 2, 1), (math.pi / 4, .45), (3 * math.pi / 4, .45)):
        L *= 210 * s * tw; dx, dy = math.cos(ang) * L, math.sin(ang) * L
        g = cairo.LinearGradient(x - dx, y - dy, x + dx, y + dy); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, .97, .9 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.set_line_width(3.2 * s); c.new_path(); c.move_to(x - dx, y - dy); c.line_to(x + dx, y + dy); c.stroke()
    c.set_source_rgba(1, 1, 1, a); c.new_path(); c.arc(x, y, 11 * s, 0, 6.3); c.fill()
def crescent(c, x, y, r, a=1.0, lit=(-.7, .7), k=.62):
    """Thin crescent, lit side toward `lit` (the sun below the horizon), faint earthshine on the rest."""
    if a <= 0: return
    glow(c, x, y, r * 3.2, "#fff1d0", .2 * a)
    c.set_source_rgba(.55, .6, .75, .16 * a); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    c.push_group(); c.set_source_rgba(1, .97, .86, a); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    c.set_operator(cairo.OPERATOR_CLEAR); c.new_path(); c.arc(x - lit[0] * r * k, y - lit[1] * r * k, r * 1.02, 0, 6.3); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()
def dawn_col(y):
    stops = [(-1400, "#0c1436"), (200, "#1d2f6a"), (900, "#365a98"), (1350, "#6a8cbc"), (1650, "#d3a4a0"), (1820, "#f4b97e")]
    if y <= stops[0][0]: return H_(stops[0][1])
    for (y0, c0), (y1, c1) in zip(stops, stops[1:]):
        if y < y1: return mix(c0, c1, (y - y0) / (y1 - y0))
    return H_(stops[-1][1])
def dawn_sky(c, v, x0, x1, y0, y1, sun=SUNP, gy=GY):
    y1 = min(y1, gy + 60)
    if y1 <= y0: return
    g = cairo.LinearGradient(x0, y0, x0, y1)
    for k in range(8): yy = y0 + (y1 - y0) * k / 7; g.add_color_stop_rgb(k / 7, *dawn_col(yy - (gy - GY)))
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    gr = cairo.RadialGradient(sun[0], sun[1], 40, sun[0], sun[1], 1500); gr.add_color_stop_rgba(0, 1, .75, .45, .7); gr.add_color_stop_rgba(.45, 1, .62, .5, .25); gr.add_color_stop_rgba(1, .5, .4, .6, 0)
    c.set_source(gr); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
R_ = np.random.default_rng(11)
STARS = np.column_stack([R_.uniform(-9000, 90000, 30000), R_.uniform(-8000, 1700, 30000), R_.uniform(1.2, 4.0, 30000), R_.uniform(0, 6.3, 30000)])
def stars(c, v, t, k=1.0, fade_y=None):
    if k <= .02: return
    x0, x1, y0, y1 = vb(v); sel = STARS[(STARS[:, 0] > x0) & (STARS[:, 0] < x1) & (STARS[:, 1] > y0) & (STARS[:, 1] < y1)]
    for x, y, r, ph in sel:
        f = 1.0 if fade_y is None else cl((fade_y - y) / 900)
        a = k * f * (.5 + .45 * math.sin(t * 2.3 + ph))
        if a > .03: c.set_source_rgba(1, 1, .96, a); c.new_path(); c.arc(x, y, r / max(1, v.z ** .5), 0, 6.3); c.fill()

# ------------------------------------------------ frame 1: your house at dawn
ROOFS = [(-900, -560, 1430), (-560, -180, 1360), (-180, 160, 1470), (160, 380, 1400)]
def town_far(c, x0, x1):
    for a, b, top in ROOFS:
        if b < x0 or a > x1: continue
        c.set_source_rgb(*H_("#232a44")); c.move_to(a, GY + 400); c.line_to(a, top); c.line_to((a + b) / 2, top - 150); c.line_to(b, top); c.line_to(b, GY + 400); c.close_path(); c.fill()
        c.rectangle(a + 40, top - 210, 36, 120); c.fill()
        for j in range(2):
            wx = a + (b - a) * (.3 + .4 * j); lit = (a + j) % 3 == 0
            c.set_source_rgba(*((1, .8, .45, .85) if lit else (.1, .12, .2, 1))); c.rectangle(wx - 26, top + 90, 52, 70); c.fill()
            if lit: glow(c, wx, top + 125, 90, "#ffcf7a", .18)
    c.set_source_rgb(*H_("#1c2132")); c.rectangle(x0, GY + 380, x1 - x0, 3000); c.fill()
    if x0 < -100: P.street_light(c, -150, GY + 250, 2.0, on=True)
    glow(c, SUNP[0], 1480, 620, "#ffd29a", .55); glow(c, SUNP[0], 1500, 240, "#fff2d8", .6)                          # the sun, just under the horizon
def house_front(c, t):
    """Your house: wall, slate roof edge, the open upstairs window with warm light behind you."""
    poly(c, [(380, 930), (1500, 930), (1500, 2700), (380, 2700)], "#55607e", 6)
    c.set_source_rgba(1, 1, 1, .035)
    for yy in range(950, 2700, 46): c.rectangle(380, yy, 1120, 3); c.fill()                    # brick courses (subtle)
    poly(c, [(350, 860), (1520, 860), (1520, 940), (350, 940)], "#2a2f3e", 6)                     # slate edge + gutter
    poly(c, [(340, 930), (1530, 930), (1530, 958), (340, 958)], "#d9d4ca", 4)
    gr = cairo.RadialGradient(690, 1200, 60, 690, 1200, 520); gr.add_color_stop_rgba(0, 1, .78, .45, .28); gr.add_color_stop_rgba(1, 1, .7, .4, 0)
    c.set_source(gr); c.rectangle(380, 958, 1120, 900); c.fill()                                  # warm spill on the wall
    poly(c, [(1040, 958), (1068, 958), (1068, 2700), (1040, 2700)], "#3a4058", 4)                       # drainpipe
    poly(c, [(500, 1720), (880, 1720), (880, 2080), (500, 2080)], "#e4ddcf", 6)                          # downstairs window, lit
    g2 = cairo.LinearGradient(0, 1740, 0, 2060); g2.add_color_stop_rgb(0, .9, .66, .4); g2.add_color_stop_rgb(1, .66, .42, .28); c.set_source(g2); c.rectangle(522, 1742, 336, 316); c.fill()
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(6); c.new_path(); c.move_to(690, 1742); c.line_to(690, 2058); c.stroke(); glow(c, 690, 1900, 300, "#ffcf8a", .2)
    poly(c, [(WIN0 - 28, WINT - 28), (WIN1 + 28, WINT - 28), (WIN1 + 28, WINB + 30), (WIN0 - 28, WINB + 30)], "#e4ddcf", 6)
    g = cairo.LinearGradient(0, WINT, 0, WINB); g.add_color_stop_rgb(0, .95, .7, .42); g.add_color_stop_rgb(1, .72, .46, .3); c.set_source(g); c.rectangle(WIN0, WINT, WIN1 - WIN0, WINB - WINT); c.fill()
    poly(c, [(WIN0 + 30, WINT + 40), (WIN0 + 110, WINT + 40), (WIN0 + 110, WINT + 200), (WIN0 + 30, WINT + 200)], "#b07a50", 3)   # a picture on the back wall
    c.set_source_rgba(1, .9, .7, .55); c.new_path(); c.arc(WIN1 - 70, WINT + 70, 34, 0, 6.3); c.fill(); glow(c, WIN1 - 70, WINT + 70, 140, "#ffd59a", .5)   # lamp
def window_sill(c, t):
    poly(c, [(WIN0 - 50, WINB), (WIN1 + 50, WINB), (WIN1 + 60, WINB + 42), (WIN0 - 60, WINB + 42)], "#efe9dc", 6)
    sw = .06 * math.sin(t * 1.7)                                                                    # open casement, swinging a touch
    poly(c, [(WIN1, WINT), (WIN1 + 120 + 20 * sw, WINT + 30), (WIN1 + 120 + 20 * sw, WINB - 26), (WIN1, WINB)], "#e4ddcf", 5)
    c.set_source_rgba(.55, .7, .95, .28); c.new_path(); c.move_to(WIN1 + 14, WINT + 18); c.line_to(WIN1 + 104 + 20 * sw, WINT + 42); c.line_to(WIN1 + 104 + 20 * sw, WINB - 38); c.line_to(WIN1 + 14, WINB - 14); c.fill()
def hero_window(c, t):
    """You, leaning out: pointing at Venus at first, a grin when the moon slides in."""
    acting.LIGHT = dict(x=VEN[0] - 200, shade=.3, rim=(1, .82, .6), rim_a=.55, rim_w=6)
    c.save(); c.rectangle(WIN0 - 200, WINT - 400, WIN1 - WIN0 + 400, WINB - WINT + 400); c.clip()
    if 20.9 <= t < 24.6: exp, pose = "happy", POSE["NERVOUS"]
    elif 24.6 <= t < 26.5: exp, pose = ("shocked" if t < 25.6 else "happy"), (POSE["CHEEKS"] if t < 25.6 else POSE["HIPS"])
    else:
        j = math.sin(t * 4.4) if t < 2.6 else 0.0; exp, pose = "shocked", (dict(L=(128 + 9 * j, 134 + 7 * j, False), R=(20, 10, False)) if (t < 2.45 or t >= 57.0) else POSE["NERVOUS"])
    act(c, "man", dict(HERO, look=(-8, -12)), HX, HFY, 1.0, t, exp, pose, 1, shadow_w=False)
    c.restore(); acting.LIGHT = None
    window_sill(c, t)

def lens(c, t):
    """Frame 1 / loop: a magnifying glass over the 'star' shows what it really is: a planet."""
    k = (1 - ease((t - 2.05) / .3)) if t < 2.5 else (ease((t - 57.32) / .2) if t >= 57.3 else 0)
    if k <= 0: return
    x, y = VEN; r = 104 * back(k, 1.3) * (1 + .04 * math.sin(t * 7) * (1 - ease(t / 1.8)) if t < 2.5 else 1)
    c.save(); c.translate(x, y); c.rotate(.75); A = Art(c, 6, OLC); A.shape(lambda q: rr(q, -18, r + 4, 18, r + 130, 14), H_("#3a2e2a")); c.restore()   # handle, down-left
    c.set_source_rgb(.02, .03, .07); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    c.save(); c.new_path(); c.arc(x, y, r, 0, 6.3); c.clip()
    for i in range(14): c.set_source_rgba(1, 1, .95, .7); c.new_path(); c.arc(x - r + (i * 37) % (2 * r), y - r + (i * 53) % (2 * r), 1.6, 0, 6.3); c.fill()
    globe(c, x, y, r * .76, t, shine=.6); c.restore()
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(5); c.new_path(); c.arc(x, y, r - 10, 3.6, 4.4); c.stroke()
    c.set_source_rgb(.93, .9, .82); c.set_line_width(14); c.new_path(); c.arc(x, y, r, 0, 6.3); c.stroke()
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(4); c.new_path(); c.arc(x, y, r + 8, 0, 6.3); c.stroke()
def moon_pos(t):
    """Frame 1 / loop: moon in place. 24.8-25.6: it slides in. 52.4-54.3 (garden): drifts down-left and thins."""
    if 24.6 <= t < 26.5: u = ease((t - 24.85) / .8); return (MOONP[0] + 420 * (1 - u), MOONP[1] + 4 * (1 - u)), 1.0
    return MOONP, 1.0
def sky_frame1(c, v, t):
    x0, x1, y0, y1 = vb(v); dawn_sky(c, v, x0, x1, y0, y1)
    stars(c, v, t, .9, fade_y=1250)
    if 20.9 <= t < 24.6: arc_47(c, t)
    vx, vy = VEN
    if 20.9 <= t < 24.6:
        u = ease((t - 22.55) / 1.0); vx, vy = SUNP[0] + (VEN[0] - SUNP[0]) * (.55 + .45 * u), 1470 + (VEN[1] - 1470) * (.55 + .45 * u)
    venus_pt(c, vx, vy, 1.0, t)
    if not (20.9 <= t < 24.7):
        (mx, my), a = moon_pos(t); crescent(c, mx, my, 52, a)
    town_far(c, x0, x1)
    if t < 2.6:                                                                                   # birds crossing the dawn sky
        for i, (bx, by, sp) in enumerate(((-120, 1180, 330), (-260, 1230, 300), (-60, 1270, 350))):
            x = bx + sp * t; y = by - 40 * t + 6 * math.sin(t * 9 + i); fl = math.sin(t * 14 + i * 2) * 16
            c.set_source_rgba(.1, .1, .16, .9); c.set_line_width(5); c.set_line_cap(1); c.new_path(); c.move_to(x - 26, y - fl); c.line_to(x, y); c.line_to(x + 26, y - fl); c.stroke()
def arc_47(c, t):
    """Dotted arc on the sky from the sun to Venus, with 47 degrees."""
    k = ease((t - 22.5) / .5)
    if k <= 0: return
    sx, sy = SUNP[0], 1470; vx, vy = VEN; n = 40; u_max = ease((t - 22.55) / 1.0) * .45 + .55
    c.set_source_rgba(1, .86, .5, .85 * k); c.set_line_width(7); c.set_line_cap(1)
    for i in range(n):
        u = i / n * u_max
        if i % 2: continue
        bx = sx + (vx - sx) * u; by = sy + (vy - sy) * u - 260 * math.sin(math.pi * u / max(u_max, .01) * .5 + 0) * 0
        cxm, cym = (sx + vx) / 2 - 220, (sy + vy) / 2 - 160                                       # bow it up into the sky
        p = u / u_max if u_max > 0 else 0; uu = u
        qx = (1 - uu) ** 2 * sx + 2 * (1 - uu) * uu * cxm + uu * uu * vx; qy = (1 - uu) ** 2 * sy + 2 * (1 - uu) * uu * cym + uu * uu * vy
        c.new_path(); c.arc(qx, qy, 7, 0, 6.3); c.fill()
    glow(c, sx, sy, 300, "#ffd28a", .5 * k)
    if t > 22.9:
        kk = cl((t - 22.9) / .3); c.save(); c.translate((sx + vx) / 2 - 150, (sy + vy) / 2 - 140); s = back(kk); c.scale(s, s)
        c.select_font_face("Poppins", 0, 1); c.set_font_size(120); e = c.text_extents("47°"); c.set_source_rgba(.04, .06, .15, .85 * kk); rr(c, -e[2] / 2 - 34, -110, e[2] / 2 + 34, 34, 40); c.fill()
        c.set_source_rgba(1, .85, .45, kk); c.move_to(-e[2] / 2 - e[0], 0); c.show_text("47°"); c.restore()

# ------------------------------------------------ Venus globe (space)
def globe(c, x, y, R, t, red=0.0, shine=0.0):
    glow(c, x, y, R * 1.45, "#ffe6a8", .3 + .25 * shine)
    g = cairo.RadialGradient(x - R * .35, y - R * .35, R * .1, x, y, R); g.add_color_stop_rgb(0, 1, .98, .9); g.add_color_stop_rgb(.65, .95, .88, .7); g.add_color_stop_rgb(1, .78, .66, .46)
    c.set_source(g); c.new_path(); c.arc(x, y, R, 0, 6.3); c.fill()
    c.save(); c.new_path(); c.arc(x, y, R, 0, 6.3); c.clip()
    sp = t * 26
    for i in range(-6, 7):                                                                     # soft swirls drifting
        yy = y + i * R * .17; amp = R * .12; col = (.82, .7, .48, .13) if i % 2 else (1, 1, .95, .16)
        c.set_source_rgba(*col); c.set_line_width(R * .1); c.new_path()
        for k in range(41):
            xx = x - R + 2 * R * k / 40; ph = (xx - x + sp) / R
            yv = yy + amp * abs(math.sin(ph * 1.2 + i * .4)) * (1 - abs(xx - x) / R * .4) - amp * .5
            (c.line_to if k else c.move_to)(xx, yv)
        c.stroke()
    c.push_group(); c.set_source_rgba(.62, .5, .32, 1); c.set_line_cap(1)                            # the faint sideways 'Y' of Venus' clouds (one layer, no knots)
    for w_ in (R * .16, R * .1, R * .05):
        c.set_line_width(w_); c.new_path(); c.move_to(x + R * 1.0, y); c.line_to(x + R * .5, y)
        c.curve_to(x + R * .1, y - R * .08, x - R * .3, y - R * .42, x - R * 1.0, y - R * .55)
        c.new_path(); c.move_to(x + R * 1.0, y); c.line_to(x + R * .5, y); c.curve_to(x + R * .1, y - R * .08, x - R * .3, y - R * .42, x - R * 1.0, y - R * .55); c.stroke()
        c.new_path(); c.move_to(x + R * .5, y); c.curve_to(x + R * .1, y + R * .08, x - R * .3, y + R * .42, x - R * 1.0, y + R * .55); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(.1)
    if red > 0:
        gr = cairo.RadialGradient(x + R * .1, y + R * .2, R * .05, x, y, R); gr.add_color_stop_rgba(0, 1, .35, .1, .75 * red); gr.add_color_stop_rgba(.6, 1, .25, .05, .35 * red); gr.add_color_stop_rgba(1, .6, .1, 0, 0)
        c.set_source(gr); c.rectangle(x - R, y - R, 2 * R, 2 * R); c.fill()
        pul = .5 + .5 * math.sin(t * 9); gh = cairo.RadialGradient(x, y + R * .3, R * .05, x, y + R * .3, R * 1.05); gh.add_color_stop_rgba(0, 1, .55, .15, .8 * red * (.75 + .25 * pul)); gh.add_color_stop_rgba(.6, 1, .3, .05, .4 * red); gh.add_color_stop_rgba(1, .8, .15, 0, 0)
        c.set_source(gh); c.rectangle(x - R, y - R, 2 * R, 2 * R); c.fill()
    g = cairo.LinearGradient(x - R, 0, x + R, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.55, 0, 0, 0, .08); g.add_color_stop_rgba(1, .02, .01, .05, .78)
    c.set_source(g); c.rectangle(x - R, y - R, 2 * R, 2 * R); c.fill()
    if shine > 0:
        gs = cairo.RadialGradient(x - R * .45, y - R * .3, 10, x - R * .45, y - R * .3, R * .8); gs.add_color_stop_rgba(0, 1, 1, .95, .7 * shine); gs.add_color_stop_rgba(1, 1, 1, .9, 0)
        c.set_source(gs); c.rectangle(x - R, y - R, 2 * R, 2 * R); c.fill()
    c.restore()
    g2 = cairo.RadialGradient(x, y, R * .97, x, y, R * 1.06); g2.add_color_stop_rgba(0, 1, .95, .8, 0); g2.add_color_stop_rgba(.4, 1, .95, .8, .35); g2.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.set_source(g2); c.new_path(); c.arc(x, y, R * 1.06, 0, 6.3); c.fill()                                  # soft atmosphere ring
def space(c, v, t):
    x0, x1, y0, y1 = vb(v); c.set_source_rgb(.015, .02, .05); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    stars(c, v, t, .9)
def sun_far(c, x, y, k=1.0):
    glow(c, x, y, 2200, "#fff1c8", .5 * k); glow(c, x, y, 700, "#ffffff", .5 * k)
def globe_scene(c, v, t):
    space(c, v, t); sun_far(c, VG[0] - 3200, VG[1] - 200)
    red = 0.0; shine = 0.0
    if 17.9 <= t < 20.9: red = .12 * ease((t - 18.4) / 1.4) + .26 * ease((t - 19.9) / .35)
    if 47.2 <= t < 51.45: shine = .35 + .65 * win(t, 48.55, 49.6, .25)
    globe(c, VG[0], VG[1], VR, t, red, shine)
    if 47.2 <= t < 51.45: light_rays(c, t)
    if 49.0 <= t < 51.45: small_earth(c, *EARTHP, 95, t)
def small_earth(c, x, y, r, t):
    glow(c, x, y, r * 1.6, "#6fa8ff", .35)
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, .35, .6, .9); g.add_color_stop_rgb(1, .1, .25, .55); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
    c.save(); c.new_path(); c.arc(x, y, r, 0, 6.3); c.clip()
    for lx, ly, rx, ry in ((-30, -25, 45, 30), (35, 30, 30, 40), (-40, 45, 25, 20)):
        c.set_source_rgb(.36, .55, .34); c.save(); c.translate(x + lx, y + ly); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    g = cairo.LinearGradient(x - r, 0, x + r, 0); g.add_color_stop_rgba(.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .7); c.set_source(g); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.fill(); c.restore()
def light_rays(c, t):
    """Sunlight comes in from the left, hits the acid cloud tops, and bounces off toward Earth."""
    c.set_line_cap(1)
    for i in range(7):                                                                         # incoming sunlight (always there in this beat)
        yy = VG[1] - VR * .75 + i * VR * .25; xs = VG[0] - 2600; xe = VG[0] - math.sqrt(max(0, VR * VR - (yy - VG[1]) ** 2))
        ph = (t * 1.2 + i * .23) % 1
        g = cairo.LinearGradient(xs, yy, xe, yy); g.add_color_stop_rgba(0, 1, .85, .45, 0); g.add_color_stop_rgba(.7, 1, .85, .5, .35); g.add_color_stop_rgba(1, 1, .92, .65, .55)
        c.set_source(g); c.set_line_width(14); c.new_path(); c.move_to(xs, yy); c.line_to(xe, yy); c.stroke()
        px = xs + (xe - xs) * ph; c.set_source_rgba(1, .95, .7, .6); c.new_path(); c.arc(px, yy, 9, 0, 6.3); c.fill()
    if t >= 49.7:                                                                              # the bounce: one bright ray to Earth
        hx0, hy0 = VG[0] - VR * .55, VG[1] - VR * .55; ix, iy = VG[0] - 1500, hy0 - 700
        u0 = ease((t - 49.7) / .3); jx, jy = ix + (hx0 - ix) * u0, iy + (hy0 - iy) * u0
        c.set_source_rgba(1, .9, .55, .95); c.set_line_width(16); c.new_path(); c.move_to(ix, iy); c.line_to(jx, jy); c.stroke()
        an = math.atan2(hy0 - iy, hx0 - ix); c.save(); c.translate(jx, jy); c.rotate(an); c.new_path(); c.move_to(10, 0); c.line_to(-40, -24); c.line_to(-40, 24); c.close_path(); c.fill(); c.restore()
        u = ease((t - 49.95) / 1.25); ex, ey = hx0 + (EARTHP[0] - hx0) * u, hy0 + (EARTHP[1] - hy0) * u
        g = cairo.LinearGradient(hx0, hy0, ex, ey); g.add_color_stop_rgba(0, 1, .95, .7, .95); g.add_color_stop_rgba(1, 1, 1, .85, 1); c.set_source(g); c.set_line_width(16)
        c.new_path(); c.move_to(hx0, hy0); c.line_to(ex, ey); c.stroke(); glow(c, ex, ey, 140, "#fff4d0", .9)
        if u > .02: an = math.atan2(ey - hy0, ex - hx0); c.set_source_rgba(1, 1, .9, 1); c.save(); c.translate(ex, ey); c.rotate(an); c.new_path(); c.move_to(14, 0); c.line_to(-40, -26); c.line_to(-40, 26); c.close_path(); c.fill(); c.restore(); glow(c, hx0, hy0, 220, "#ffffff", .7 * win(t, 49.75, 50.6, .15))

# ------------------------------------------------ bedroom (yours, inside)
def bedroom(c, t, night=False):
    g = cairo.LinearGradient(BR0, 300, BR0, FY); g.add_color_stop_rgb(0, .16, .17, .27); g.add_color_stop_rgb(1, .22, .22, .32); c.set_source(g); c.rectangle(BR0, -600, BR1 - BR0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#2c2a34")); c.rectangle(BR0, FY, BR1 - BR0, 1000); c.fill()
    x, y = BWIN; w, h = BWW, BWH
    poly(c, [(x - w / 2 - 18, y - h / 2 - 18), (x + w / 2 + 18, y - h / 2 - 18), (x + w / 2 + 18, y + h / 2 + 18), (x - w / 2 - 18, y + h / 2 + 18)], "#c9c0ae", 6)
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    vv = CC.View(x, y, 1, 0)
    if night:
        g = cairo.LinearGradient(x, y - h / 2, x, y + h / 2); g.add_color_stop_rgb(0, .05, .06, .16); g.add_color_stop_rgb(1, .12, .15, .32); c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
        for sx, sy, r in ((-180, -150, 2.5), (-60, -170, 2), (40, -100, 3), (150, -150, 2.2), (190, -40, 2), (-130, -30, 2.4), (90, 10, 2)):
            c.set_source_rgba(1, 1, .95, .8); c.new_path(); c.arc(x + sx, y + sy, r, 0, 6.3); c.fill()
    else:
        g = cairo.LinearGradient(x, y - h / 2, x, y + h / 2); [g.add_color_stop_rgb(k / 5, *dawn_col(900 + k * 190)) for k in range(6)]; c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
        venus_pt(c, x - 70, y - 90, .55, t); crescent(c, x + 35, y + 25, 22, 1.0)
    c.set_source_rgba(.06, .07, .12, 1)
    for hx0, hw, ht in ((-260, 150, 110), (-120, 130, 80), (0, 160, 120), (150, 140, 90)):                  # rooftops: houses with chimneys
        c.new_path(); c.move_to(x + hx0, y + h / 2); c.line_to(x + hx0, y + 200 - ht); c.line_to(x + hx0 + hw / 2, y + 140 - ht); c.line_to(x + hx0 + hw, y + 200 - ht); c.line_to(x + hx0 + hw, y + h / 2); c.close_path(); c.fill()
        c.rectangle(x + hx0 + hw * .7, y + 130 - ht, 18, 50); c.fill()
        if hx0 % 2 == 0: c.set_source_rgba(1, .8, .45, .9); c.rectangle(x + hx0 + 30, y + 220 - ht, 22, 26); c.fill(); c.set_source_rgba(.06, .07, .12, 1)
    c.restore()
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(7); c.new_path(); c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.stroke()
    op = 1.0 if night else ease((t - 7.25) / .5)                                              # right curtain slides open on 'window'
    if night: op = .2
    poly(c, [(x - w / 2 - 80, y - h / 2 - 50), (x - w * .36, y - h / 2 - 50), (x - w * .46, y + h / 2 + 60), (x - w / 2 - 90, y + h / 2 + 60)], "#4a5878", 5)
    E = x - 35 if (not night and t < 7.85) else (x - 35 + (w / 2 - 20) * ease((t - 7.85) / .3) if not night else x + w / 2 - 30)   # held at your hand, then flung open
    poly(c, [(E, y - h / 2 - 50), (x + w / 2 + 80, y - h / 2 - 50), (x + w / 2 + 90, y + h / 2 + 60), (E - 20, y + h / 2 + 60)], "#4a5878", 5)
    c.set_source_rgba(0, 0, 0, .18); c.set_line_width(4)
    for k in range(1, 4): xx = E + (x + w / 2 + 80 - E) * k / 4; c.new_path(); c.move_to(xx, y - h / 2 - 40); c.line_to(xx + 6, y + h / 2 + 50); c.stroke()   # folds
    poly(c, [(x - w / 2 - 110, y - h / 2 - 62), (x + w / 2 + 110, y - h / 2 - 62), (x + w / 2 + 110, y - h / 2 - 46), (x - w / 2 - 110, y - h / 2 - 46)], "#6a5a4a", 4)
    if not night:
        c.save(); g = cairo.LinearGradient(x, y + h / 2, x + 120, FY); g.add_color_stop_rgba(0, 1, .85, .7, .18 * op); g.add_color_stop_rgba(1, 1, .85, .7, 0); c.set_source(g)
        c.new_path(); c.move_to(x - w / 2, y + h / 2); c.line_to(x + w / 2, y + h / 2); c.line_to(x + w / 2 + 160, FY); c.line_to(x - w / 2 + 160, FY); c.fill(); c.restore()
    poly(c, [(-2900, FY - 260), (-2740, FY - 260), (-2740, FY), (-2900, FY)], "#4a3a30", 5)        # nightstand
    P.plant(c, -1250, FY, .9, pot="#9a6a4a")
    bed(c, -2700)
def bed(c, x0):
    o = x0 - (-2420)
    poly(c, [(-2420 + o, FY - 540), (-2380 + o, FY - 540), (-2380 + o, FY), (-2420 + o, FY)], "#4a3a2e", 5)
    poly(c, [(-1760 + o, FY - 380), (-1725 + o, FY - 380), (-1725 + o, FY), (-1760 + o, FY)], "#4a3a2e", 5)
    poly(c, [(-2380 + o, FY - 180), (-1760 + o, FY - 180), (-1760 + o, FY - 110), (-2380 + o, FY - 110)], "#5a4636", 5)
    poly(c, [(-2380 + o, FY - 262), (-1760 + o, FY - 262), (-1760 + o, FY - 180), (-2380 + o, FY - 180)], "#d9d4ca", 5)
    for lx in (-2370, -1782): poly(c, [(lx + o, FY - 110), (lx + 22 + o, FY - 110), (lx + 22 + o, FY), (lx + o, FY)], "#4a3a2e", 4)
    A = Art(c, 5, OLC); A.ell(-2290 + o, FY - 298, 86, 40, H_("#ece6da"))
def hero_bedroom(c, t):
    """At the window: draws the curtain back, looks out, face lit by the dawn."""
    acting.LIGHT = dict(x=BWIN[0], shade=.32, rim=(1, .82, .62), rim_a=.5, rim_w=5)
    pose = POSE["CURT_L"] if t < 8.0 else POSE["HIPS"]
    act(c, "man", HERO, -1700, FY + 40, 1.02, t, "happy" if t > 7.7 else "unsure", pose, 1, look_at=(BWIN[0] - 60, BWIN[1] - 60))
    acting.LIGHT = None

# ------------------------------------------------ night sky + airliner
def night_sky(c, v, t):
    x0, x1, y0, y1 = vb(v)
    g = cairo.LinearGradient(x0, y0, x0, min(y1, 1640)); g.add_color_stop_rgb(0, .02, .03, .09); g.add_color_stop_rgb(.75, .05, .08, .2); g.add_color_stop_rgb(1, .14, .17, .32)
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, min(y1, 1640) - y0); c.fill()
    stars(c, v, t, 1.0)
    if y1 > 1600:                                                                              # the ocean far below
        c.set_source_rgb(.025, .04, .09); c.rectangle(x0, 1640, x1 - x0, y1 - 1640); c.fill()
        c.set_source_rgba(1, .97, .88, .35)
        for i in range(30):
            gx = NSV[0] - 60 + ((i * 37) % 120) - 60 + 4 * math.sin(t * 3 + i); gy = 1660 + i * 12
            if x0 < gx < x1: c.rectangle(gx - 20 - i, gy, 40 + 2 * i, 3); c.fill()                # Venus glitter on the sea
        for i in range(9):
            cx_ = 39500 + i * 760; c.set_source_rgba(.6, .65, .8, .12); c.save(); c.translate(cx_, 1600 + (i % 3) * 30); c.scale(380, 40); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    venus_pt(c, NSV[0], NSV[1], 1.15, t)
def airliner(c, x, y, s, t):
    """Side view, nose left, cruising at night. No livery."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(260, 20), (430, 20), (560, 150), (480, 150)], H_("#5a6070"), smooth=False)                   # far wing
    A.poly([(470, -10), (560, -10), (600, -210), (545, -210)], H_("#9aa2b2"), smooth=False)                 # tail fin
    A.shape(lambda q: (q.move_to(-470, 10), q.curve_to(-470, -40, -420, -58, -340, -58), q.line_to(520, -58), q.curve_to(580, -58, 610, -30, 620, -10), q.line_to(620, 20),
                       q.curve_to(560, 50, 500, 58, 440, 58), q.line_to(-360, 58), q.curve_to(-430, 58, -470, 40, -470, 10), q.close_path()), H_("#c4cad6"))
    c.set_source_rgba(.05, .07, .14, .9); c.new_path(); c.move_to(-430, -18); c.line_to(-380, -40); c.line_to(-330, -40); c.line_to(-345, -14); c.close_path(); c.fill()   # cockpit window
    for k in range(26):
        wx = -280 + k * 28; c.set_source_rgba(1, .86, .55, .9); c.new_path(); c.arc(wx, -12, 6, 0, 6.3); c.fill()
    A.poly([(-40, 30), (160, 30), (330, 190), (250, 190)], H_("#7a8090"), smooth=False)                      # near wing
    A.shape(lambda q: (q.move_to(40, 82), q.line_to(200, 82), q.curve_to(220, 82, 220, 130, 200, 130), q.line_to(40, 130), q.close_path()), H_("#9aa2b2"))   # engine
    A.poly([(470, 10), (640, 0), (650, 25), (480, 30)], H_("#8a92a2"), smooth=False)
    blink = (t * 1.1) % 1 < .12
    c.set_source_rgba(1, .2, .2, 1); c.new_path(); c.arc(330, 190, 9, 0, 6.3); c.fill(); glow(c, 330, 190, 60, "#ff4040", .6)
    if blink: glow(c, 600, -210, 120, "#ffffff", .9)
    c.restore()

# ------------------------------------------------ cockpit (inside, looking back at the pilots)
def cockpit(c, t):
    x0 = CK - 800; c.set_source_rgb(*H_("#20232b")); c.rectangle(x0, 0, 1600, 2600); c.fill()
    poly(c, [(CK - 110, 820), (CK + 110, 820), (CK + 110, 1500), (CK - 110, 1500)], "#2c3039", 5)      # door at the back
    for s in (-1, 1):                                                                             # side windows
        pts = [(CK + s * 470, 760), (CK + s * 760, 700), (CK + s * 760, 1060), (CK + s * 470, 1080)]
        poly(c, pts, "#0b1024", 5)
        for k in range(6): c.set_source_rgba(1, 1, .95, .7); c.new_path(); c.arc(CK + s * (520 + k * 40), 760 + (k * 53) % 260, 2, 0, 6.3); c.fill()
    c.set_source_rgb(*H_("#2a2d35")); c.rectangle(x0, 560, 1600, 150); c.fill()                     # overhead panel
    for k in range(9):
        c.set_source_rgba(.32, .34, .4, 1); rr(c, CK - 560 + k * 125, 600, CK - 470 + k * 125, 668, 8); c.fill()
        c.set_source_rgba(.95, .8, .45, .7); c.rectangle(CK - 540 + k * 125, 620, 14, 8); c.fill()
    for sx in (-270, 270):                                                                        # seats
        A = Art(c, 5, OLC); A.shape(lambda q, sx=sx: (rr(q, CK + sx - 170, 900, CK + sx + 170, 1800, 60)), H_("#33363e"))
        A.shape(lambda q, sx=sx: (rr(q, CK + sx - 120, 860, CK + sx + 120, 1010, 50)), H_("#3b3e46"))
def pilots(c, t):
    acting.LIGHT = dict(x=CK, shade=.34, rim=(.5, .72, 1), rim_a=.5, rim_w=5)
    if t < 14.55: fe, fp, lk = "sleep", POSE["DOWN"], None
    elif t < 15.0: fe, fp, lk = "shocked", POSE["ONE_UP_L"], None
    elif t < 15.45: fe, fp, lk = "tired", POSE["IDLE"], None
    elif t < 16.1: fe, fp, lk = "unsure", POSE["IDLE"], (CK - 270, 1600)
    else: fe, fp, lk = "shocked", POSE["IDLE"], None
    act(c, "man", FO, CK - 270, 1950, 1.08, t, fe, fp, 3, shadow_w=False, look_at=lk, jump=(14.55, 34))
    act(c, "man", CAPT, CK + 270, 1950, 1.08, t, "idle" if t < 14.7 or t > 15.6 else "smug", POSE["IDLE"], 4, shadow_w=False, look_at=(CK - 270, 1100) if 14.7 < t < 15.6 else None)
    acting.LIGHT = None
def panel(c, t):
    A = Art(c, 6, OLC); A.poly([(CK - 820, 1480), (CK + 820, 1480), (CK + 820, 2700), (CK - 820, 2700)], H_("#191b20"), smooth=False)
    A.poly([(CK - 820, 1440), (CK + 820, 1440), (CK + 820, 1500), (CK - 820, 1500)], H_("#24262c"), smooth=False)
    for i, sx in enumerate((-370, -125, 125, 370)):
        x, y = CK + sx, 1640; w, h = 210, 170
        c.set_source_rgb(.03, .04, .06); rr(c, x - w / 2 - 12, y - h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12, 14); c.fill()
        if i in (0, 3):                                                                          # attitude displays
            c.save(); rr(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 8); c.clip(); c.set_source_rgb(.2, .45, .85); c.rectangle(x - w / 2, y - h / 2, w, h / 2); c.fill()
            c.set_source_rgb(.5, .32, .18); c.rectangle(x - w / 2, y, w, h / 2); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(x - w / 2, y - 2, w, 4); c.fill()
            c.set_source_rgb(.04, .04, .05); c.rectangle(x + w / 2 - 70, y - h / 2, 70, h); c.fill()
            c.restore()
        else:
            c.save(); rr(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 8); c.clip(); c.set_source_rgb(.02, .03, .05); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
            c.set_source_rgb(.9, .3, .9); c.set_line_width(4); c.new_path(); c.move_to(x, y + h / 2); c.line_to(x + 20, y - h / 2); c.stroke()
            c.set_source_rgba(.4, .8, 1, .7); c.set_line_width(2); c.new_path(); c.arc(x, y + h / 2, 120, math.pi, 2 * math.pi); c.stroke(); c.restore()
        glow(c, x, y, 220, "#7fb2ff", .18)

# ------------------------------------------------ garden (back of the house, before dawn)
def garden(c, v, t):
    x0, x1, y0, y1 = vb(v); gs = (GVEN[0] - 860, GY + 30)
    dawn_sky(c, v, x0, x1, y0, y1, sun=(-6400, 1830))
    stars(c, v, t, .9, fade_y=1250)
    venus_pt(c, *GVEN, 1.0, t)
    mx, my, ma, mr = GMOON[0], GMOON[1], 1.0, 52
    if 52.35 <= t < 55.1:
        u = ease((t - 52.6) / 1.8); mx, my = GMOON[0] - 520 * u, GMOON[1] + 420 * u; ma = 1 - ease((t - 53.9) / .5)
    crescent(c, mx, my, mr, ma, k=.62 + .15 * (ma < 1))
    c.set_source_rgb(*H_("#1d2436")); c.new_path(); c.move_to(GD0 - 400, GY + 20)                     # far rooftops + trees beyond the fence
    for i in range(16): xx = GD0 - 400 + i * 300; c.line_to(xx + 80, GY - 160 - (i % 3) * 70); c.line_to(xx + 220, GY - 160 - (i % 3) * 70); c.line_to(xx + 300, GY - 40)
    c.line_to(GD1 + 400, GY + 20); c.close_path(); c.fill()
    for tx in (-6800, -6550): c.set_source_rgb(*H_("#1a2030")); c.new_path(); c.arc(tx, GY - 420, 220, 0, 6.3); c.fill(); c.rectangle(tx - 20, GY - 300, 40, 320); c.fill()
    for xx in range(GD0, GD1, 90): poly(c, [(xx, GY - 260), (xx + 80, GY - 260), (xx + 80, GY + 40), (xx, GY + 40)], "#3a3430", 4)   # fence
    poly(c, [(-6420, GY - 360), (-6000, GY - 360), (-5980, GY + 40), (-6440, GY + 40)], "#3e3a3a", 5)        # shed
    poly(c, [(-6460, GY - 360), (-6210, GY - 470), (-5960, GY - 360)], "#2a2628", 5)
    c.set_source_rgb(*H_("#26302a")); c.rectangle(x0, GY + 30, x1 - x0, 1200); c.fill()                     # lawn
    c.set_source_rgba(.5, .62, .52, .22); c.set_line_width(3)
    for i in range(70):
        gx = GD0 + i * 55 + (i * 29) % 23; gy = GY + 120 + (i * 53) % 300
        for d in (-8, 0, 9): c.new_path(); c.move_to(gx, gy); c.line_to(gx + d + 3 * math.sin(t * 1.3 + i), gy - 24); c.stroke()
    poly(c, [(-4420, 640), (-3500, 640), (-3500, GY + 300), (-4420, GY + 300)], "#4c5468", 6)               # back of the house
    poly(c, [(-4440, 590), (-3480, 590), (-3480, 650), (-4440, 650)], "#2a2f3e", 5)
    poly(c, [(GDOOR - 110, GY - 430), (GDOOR + 110, GY - 430), (GDOOR + 110, GY + 30), (GDOOR - 110, GY + 30)], "#f0c27a", 5)   # kitchen door, lit
    glow(c, GDOOR, GY - 200, 420, "#ffcf8a", .35)
    poly(c, [(-4060, 860), (-3800, 860), (-3800, 1150), (-4060, 1150)], "#c9c0ae", 5)                       # upstairs window (your mate's room)
    c.set_source_rgb(.12, .14, .24); c.rectangle(-4040, 880, 220, 250); c.fill()
def hero_garden(c, t):
    acting.LIGHT = dict(x=GVEN[0], shade=.32, rim=(.95, .82, .7), rim_a=.5, rim_w=5)
    if 28.2 <= t < 29.05:
        u = ease((t - 28.25) / .8); x = GDOOR - 60 - (GDOOR - 60 - (-4950)) * u
        c.save(); c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0); SD.draw(c, "man", HERO, x, (t - 28.25) * 1.25, "walk", "idle", 1900); c.restore()
    elif t < 34.42:
        act(c, "man", HERO, -4950, 1900, 1.0, t, "shocked" if t < 29.7 else "happy", POSE["PT_UL2"] if t > 29.05 else POSE["IDLE"], 1, look_at=GVEN)
    elif t < 37.55:
        act(c, "man", HERO, -4950, 1900, 1.0, t, "unsure" if t < 35.8 else "smug", POSE["POCKET"] if t > 34.7 else POSE["PT_UL2"], 1, look_at=GVEN)
    elif 51.45 <= t < 52.35:
        act(c, "man", HERO, -4950, 1900, 1.0, t, "shocked", POSE["IDLE"], 1, look_at=GVEN)
        k = ease((t - 51.5) / .3); glow(c, -4950 - 20, 1900 - 700, 260, "#ffe3a0", .45 * k)
        g_ = cairo.LinearGradient(GVEN[0], GVEN[1], -5090, 1120); g_.add_color_stop_rgba(0, 1, .92, .65, .55 * k); g_.add_color_stop_rgba(1, 1, .92, .65, 0); c.set_source(g_); c.set_line_width(14); c.new_path(); c.move_to(*GVEN); c.line_to(-5090, 1120); c.stroke()
    elif 52.35 <= t < 55.1:
        act(c, "man", HERO, -4950, 1900, 1.0, t, "unsure", POSE["CROSS_LOW"] if t < 54.2 else POSE["SHRUG"], 1, look_at=(GVEN[0] - 300, GVEN[1] + 300))
    acting.LIGHT = None

# ------------------------------------------------ planet lineup (heat)
LUP = [("MERCURY", 0, 55, "#a8a39c", .8), ("VENUS", 520, 140, "#e8cf96", 1.0), ("EARTH", 1080, 148, "#4f7fc0", .14), ("MARS", 1600, 82, "#c2623a", .06)]
def lineup(c, v, t):
    space(c, v, t); sun_far(c, LU[0] - 900, LU[1], 1.0)
    for name, dx, r, colr, heat in LUP:
        x, y = LU[0] + dx, LU[1]
        if name == "VENUS": globe(c, x, y, r, t)
        else:
            g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); cc = col_(colr); g.add_color_stop_rgb(0, *[min(1, q * 1.25) for q in cc]); g.add_color_stop_rgb(1, *[q * .55 for q in cc])
            c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
            if name == "EARTH": small_earth(c, x, y, r, t)
            gg = cairo.LinearGradient(x - r, 0, x + r, 0); gg.add_color_stop_rgba(.5, 0, 0, 0, 0); gg.add_color_stop_rgba(1, 0, 0, 0, .65); c.set_source(gg); c.new_path(); c.arc(x, y, r, 0, 6.3); c.fill()
        u = ease((t - 37.8) / .75); hmax = 820; h = hmax * heat * u; bx0, by0 = x - 50, y - 300
        c.set_source_rgba(1, 1, 1, .14); rr(c, bx0, by0 - hmax, bx0 + 100, by0, 40); c.fill()
        hot = mix("#6fb0ff", "#ff4a2a", heat ** .8)
        if h > 4: c.set_source_rgb(*hot); rr(c, bx0, by0 - h, bx0 + 100, by0, 40); c.fill()
        c.set_source_rgb(*hot); c.new_path(); c.arc(x, by0 + 10, 62, 0, 6.3); c.fill()
        if name == "VENUS" and u > .9: glow(c, x, by0 - h, 260, "#ff7a3a", .5)
        wtext(c, name, x, y + r + 110, 88, "#e8e6f0")

# ------------------------------------------------ Venus surface
def surface(c, v, t):
    x0, x1, y0, y1 = vb(v)
    g = cairo.LinearGradient(x0, y0, x0, GY); g.add_color_stop_rgb(0, .55, .38, .18); g.add_color_stop_rgb(.55, .82, .55, .25); g.add_color_stop_rgb(1, .95, .7, .38)
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, GY - y0 + 40); c.fill()
    for i in range(6):                                                                         # acid cloud deck overhead
        yy = 260 + i * 95; c.set_source_rgba(.95, .82, .45, .22 + .04 * i); c.new_path(); c.move_to(x0, yy)
        for k in range(30): xx = x0 + (x1 - x0) * k / 29; c.line_to(xx, yy + 40 * math.sin(xx / 260 + t * .4 + i))
        c.line_to(x1, yy - 140); c.line_to(x0, yy - 140); c.close_path(); c.fill()
    if 40.9 <= t < 43.2:                                                                         # acid drips (falling, vanishing before the ground)
        for i in range(26):
            dx = 70350 + i * 45 + (i * 37) % 30; p = ((t * .9 + i * .137) % 1); yy = 700 + 190 * p
            glow(c, dx, yy + 30, 46 + 40 * p, "#e8ffb0", .25 * p); c.set_source_rgba(.85, 1, .35, .9 * (1 - p) ** 1.5); c.set_line_width(9); c.set_line_cap(1); c.new_path(); c.move_to(dx, yy); c.line_to(dx, yy + 34); c.stroke()
    for vx, h, w in ((70150, 170, 1500), (71350, 240, 1900), (72450, 150, 1300)):              # low shield volcanoes, far away
        c.set_source_rgba(.5, .3, .16, .7); c.new_path(); c.move_to(vx - w / 2, GY); c.curve_to(vx - w * .25, GY - h * .6, vx - w * .12, GY - h, vx - 60, GY - h)
        c.line_to(vx - 25, GY - h + 18); c.line_to(vx + 25, GY - h + 18); c.line_to(vx + 60, GY - h); c.curve_to(vx + w * .12, GY - h, vx + w * .25, GY - h * .6, vx + w / 2, GY); c.close_path(); c.fill()
        glow(c, vx, GY - h, 160, "#ff8a3a", .35)
    c.set_source_rgb(.36, .22, .13); c.rectangle(x0, GY, x1 - x0, 1500); c.fill()                   # cracked basalt plain
    c.set_source_rgba(.15, .08, .04, .55); c.set_line_width(4)
    for i in range(40):
        cx_ = 69900 + i * 75; c.new_path(); c.move_to(cx_, GY + 30 + (i * 31) % 200); c.line_to(cx_ + 60, GY + 70 + (i * 47) % 200); c.line_to(cx_ + 30, GY + 150 + (i * 19) % 150); c.stroke()
    shimmer = 6 * math.sin(t * 8)
    c.set_source_rgba(1, .8, .5, .08); c.rectangle(x0, GY - 120 + shimmer, x1 - x0, 140); c.fill()
    lead(c, t); astronaut(c, t)
    if t >= 42.85: can(c, t)
def lead(c, t):
    x, y = 70800, GY + 10
    A = Art(c, 6, OLC); A.poly([(x - 200, y), (x + 200, y), (x + 170, y - 90), (x - 160, y - 100)], H_("#5a3824"), smooth=False)   # the rock
    u = ease((t - 40.25) / .8) if t < 47 else 0; top = y - 100
    hgt = 70 * (1 - u) + 10; wd = 150 + 150 * u
    if u < .99:
        A.shape(lambda q: (rr(q, x - wd / 2, top - hgt, x + wd / 2, top + 2, 6 + 30 * u)), mix("#9aa0a8", "#c9ccd2", u))
        if u < .3: wtext(c, "Pb", x, top - 22, 38, "#6a7078", 1 - u / .3)
    else:
        A.ell(x, top - 4, wd / 2, 16, H_("#d4d7dc"))
    glow(c, x, top - 20, 260, "#ff9a40", .35 + .4 * u)
    if u > .6:
        d = ease((t - 40.9) / .5) * 70; c.set_source_rgba(.85, .87, .9, 1); c.new_path(); c.move_to(x + wd / 2 - 6, top - 2); c.curve_to(x + wd / 2 + 4, top + 10, x + wd / 2 + 6, top + 20 + d, x + wd / 2 + 2, top + 26 + d); c.line_to(x + wd / 2 - 8, top); c.fill()
    if u > .2:
        c.set_source_rgba(1, 1, 1, .7 * u); c.new_path(); c.arc(x - 30, top - 10, 8, 0, 6.3); c.fill()
AX = 71050
def astronaut(c, t):
    """Someone standing on Venus in a suit: watches the lead melt, looks up at the acid, then the air crushes in."""
    acting.LIGHT = dict(x=AX - 600, shade=.3, rim=(1, .72, .4), rim_a=.55, rim_w=5)
    if t < 41.25: e, p, lk = ("unsure" if t < 40.3 else "shocked"), (POSE["PT_DOWN_L"] if t < 40.3 else POSE["HANDS_UP"]), (70800, GY - 60)
    elif t < 42.85: e, p, lk = "scared", POSE["CHEEKS"], (70700, 700)
    else: e, p, lk = "scared", POSE["CROSS_LOW"], (71180, GY)
    sc = .95; act(c, "man", ASTRO, AX, GY + 20, sc, t, e, p, 6, look_at=lk)
    acting.LIGHT = None
    hx_, hy_ = AX, GY + 20 - 852 * sc + 118 * sc; r = 150 * sc
    c.set_source_rgba(.85, .92, 1, .1); c.new_path(); c.arc(hx_, hy_, r, 0, 6.3); c.fill()                  # helmet glass, kept clear over the face
    c.set_source_rgba(.92, .93, .96, 1); c.set_line_width(12 * sc); c.new_path(); c.arc(hx_, hy_, r, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .55); c.set_line_width(8 * sc); c.new_path(); c.arc(hx_, hy_, r - 18 * sc, 3.6, 4.3); c.stroke()
    A = Art(c, 5, OLC); A.ell(hx_, hy_ + r - 8 * sc, r * .78, 26 * sc, H_("#b8bcc6"))
def can(c, t):
    x, y = 71200, GY + 8; u = (.55 * ease((t - 43.42) / .12) + .45 * ease((t - 43.75) / .12)) if 43.2 < t < 47 else 0
    h = 190 - 120 * u; w = 104 + 18 * u; e = 16
    A = Art(c, 5, OLC)
    A.shape(lambda q: (q.move_to(x - w / 2, y - h), q.line_to(x - w / 2 + 8 * u, y - h * .5), q.line_to(x - w / 2, y), q.curve_to(x - w / 2, y + e, x + w / 2, y + e, x + w / 2, y),
                       q.line_to(x + w / 2 - 8 * u, y - h * .5), q.line_to(x + w / 2, y - h), q.close_path()), H_("#c0392b"))
    c.set_source_rgba(1, 1, 1, .9); c.rectangle(x - w / 2 + 6, y - h * .62, w - 12, h * .2); c.fill()                  # label band
    A.ell(x, y - h, w / 2, e, H_("#d8dbe0")); c.set_source_rgba(.5, .52, .56, 1); c.new_path(); c.arc(x + 8, y - h, 10, 0, 6.3); c.fill()   # top + ring pull
    c.set_source_rgba(1, 1, 1, .25); c.rectangle(x - w / 2 + 14, y - h + 20, 12, h - 40); c.fill()
    if u > 0:
        c.set_source_rgba(.3, .05, .05, .8); c.set_line_width(4); c.new_path()
        for k in range(5): c.move_to(x - w / 2 + 4, y - h * (k + .5) / 5); c.line_to(x + w / 2 - 4, y - h * (k + 1) / 5 + 8)
        c.stroke()
    k = win(t, 43.4, 44.25, .12)
    if k > 0:                                                                                     # pressure arrows squeezing in
        c.set_source_rgba(1, .95, .8, .9 * k)
        for an in (0, math.pi / 2, math.pi, -math.pi / 2, math.pi / 4, 3 * math.pi / 4, -math.pi / 4, -3 * math.pi / 4):
            if an > .1 and an < math.pi - .1: continue                                            # (none from under the ground)
            d = 170 + 20 * math.sin(t * 12); c.save(); c.translate(x + d * math.cos(an), y - 80 + d * math.sin(an)); c.rotate(an + math.pi)
            c.new_path(); c.move_to(30, 0); c.line_to(-10, -18); c.line_to(-10, -7); c.line_to(-40, -7); c.line_to(-40, 7); c.line_to(-10, 7); c.line_to(-10, 18); c.close_path(); c.fill(); c.restore()

# ------------------------------------------------ ocean dive
SNOW = np.column_stack([np.random.default_rng(9).uniform(OC - 700, OC + 700, 700), np.random.default_rng(10).uniform(0, 5600, 700), np.random.default_rng(12).uniform(1.5, 4, 700)])
def ocean(c, v, t):
    x0, x1, y0, y1 = vb(v)
    g = cairo.LinearGradient(x0, y0, x0, y1)
    def oc(y): return mix(mix("#1c5a84", "#0b2a4a", cl(y / 1600)), "#061a30", cl((y - 1600) / 3600))
    for k in range(6): g.add_color_stop_rgb(k / 5, *oc(y0 + (y1 - y0) * k / 5))
    c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    if y0 < 1200:
        for i in range(6):
            c.set_source_rgba(.7, .9, 1, .06); c.new_path(); xx = OC - 600 + i * 230; c.move_to(xx, 0); c.line_to(xx + 120, 0); c.line_to(xx + 300, 1500); c.line_to(xx + 200, 1500); c.close_path(); c.fill()
    for x, y, r in SNOW:
        yy = (y - t * 20) % 5600
        if y0 < yy < y1: c.set_source_rgba(.55, .75, .95, .28); c.new_path(); c.arc(x, yy, r * .8, 0, 6.3); c.fill()
    sub(c, t, v.y)
def sub(c, t, cy):
    x, y = OC - 110, cy + 60 + 30 * math.sin(t * 1.3)
    k = win(t, 46.55, 47.4, .15)
    if k > 0:                                                                                     # the water pressing in on the hull
        c.set_source_rgba(.75, .9, 1, .85 * k)
        for i in range(8):
            an = i * math.pi / 4; d = 470 + 25 * math.sin(t * 12 + i); c.save(); c.translate(x + d * math.cos(an), y + d * .78 * math.sin(an)); c.rotate(an + math.pi)
            c.new_path(); c.move_to(34, 0); c.line_to(-10, -20); c.line_to(-10, -8); c.line_to(-46, -8); c.line_to(-46, 8); c.line_to(-10, 8); c.line_to(-10, 20); c.close_path(); c.fill(); c.restore()
    c.save(); c.translate(x, y); c.scale(1.35, 1.35); c.translate(-x, -y)
    c.save(); g = cairo.LinearGradient(x - 160, y, x - 900, y + 120); g.add_color_stop_rgba(0, 1, .95, .7, .35); g.add_color_stop_rgba(1, 1, .95, .7, 0); c.set_source(g)
    c.new_path(); c.move_to(x - 160, y - 20); c.line_to(x - 900, y - 260); c.line_to(x - 900, y + 320); c.line_to(x - 160, y + 40); c.close_path(); c.fill(); c.restore()
    A = Art(c, 7, OLC); A.ell(x, y, 260, 190, H_("#d9a53a"))
    A.poly([(x - 60, y - 190), (x + 80, y - 190), (x + 60, y - 250), (x - 40, y - 250)], H_("#c4902a"), smooth=False)
    c.set_source_rgba(.2, .15, .05, .5); c.set_line_width(5); c.new_path(); c.arc(x, y, 200, 2.5, 3.9); c.stroke()
    px, py, pr = x - 70, y - 10, 105
    c.set_source_rgb(.85, .85, .88); c.new_path(); c.arc(px, py, pr + 18, 0, 6.3); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    c.save(); c.new_path(); c.arc(px, py, pr, 0, 6.3); c.clip(); c.set_source_rgb(.18, .22, .3); c.paint()
    acting.LIGHT = dict(x=px - 200, shade=.3, rim=(1, .85, .6), rim_a=.5, rim_w=4)
    act(c, "mom", SUBP, px + 8, py + 640 * .78, .78, t, "unsure" if t < 46.6 else "scared", POSE["IDLE"], 5, shadow_w=False, look_at=(px - 300, py - 100))
    acting.LIGHT = None
    c.set_source_rgba(.7, .85, 1, .18); c.new_path(); c.arc(px - 30, py - 40, pr * .7, 3.5, 4.6); c.set_line_width(14); c.stroke(); c.restore(); c.restore()

# ------------------------------------------------ your mate's room
def mate_room(c, t):
    x0 = B2X - 1300; g = cairo.LinearGradient(x0, 300, x0, FY); g.add_color_stop_rgb(0, .2, .19, .27); g.add_color_stop_rgb(1, .26, .23, .3); c.set_source(g); c.rectangle(x0, -600, 2700, FY + 600); c.fill()
    c.set_source_rgb(*H_("#33302e")); c.rectangle(x0, FY, 2700, 1000); c.fill()
    wx, wy = B2X - 800, 1110; poly(c, [(wx - 200, wy - 180), (wx + 200, wy - 180), (wx + 200, wy + 180), (wx - 200, wy + 180)], "#c9c0ae", 6)
    g = cairo.LinearGradient(wx, wy - 160, wx, wy + 160); [g.add_color_stop_rgb(k / 5, *dawn_col(800 + k * 200)) for k in range(6)]; c.set_source(g); c.rectangle(wx - 180, wy - 160, 360, 320); c.fill()
    venus_pt(c, wx - 60, wy - 50, .45, t)
    c.set_source_rgba(.88, .84, .74, 1); c.set_line_width(6); c.new_path(); c.move_to(wx, wy - 160); c.line_to(wx, wy + 160); c.stroke()
    P.picture(c, B2X - 60, 930, .9, frame="#6a5a4a"); bed(c, B2X - 300)
def mate(c, t):
    o = (B2X - 300) - (-2420); hx = -2098 + o
    up = ease((t - 56.0) / .6)
    acting.LIGHT = dict(x=B2X - 800, shade=.3, rim=(1, .82, .62), rim_a=.45, rim_w=4)
    c.save(); c.rectangle(-2440 + o, FY - 900, 760, 660); c.clip(); c.translate(hx + 30 * up, FY + 53 - 40 * up); c.rotate(-.5 + .42 * up)
    person(c, "man", MATE, 0, 0, .64 + .1 * up, "sleep" if t < 55.95 else ("angry" if t > 56.5 else "tired"), "front", None); c.restore()
    acting.LIGHT = None
    pull = ease((t - 55.75) / .35); A = Art(c, 6, OLC); b = 5 * math.sin(t * 1.5) * (1 - pull)
    ex = -1770 + o + 200 * pull; ey = FY - 360 - 60 * pull
    A.shape(lambda q: (q.move_to(-2262 + o + 400 * pull, FY - 292 - 40 * pull), q.curve_to(-2150 + o + 450 * pull, FY - 420 - b - 60 * pull, -1900 + o + 500 * pull, FY - 425 - b - 120 * pull, ex, ey),
                       q.line_to(ex + 10, FY - 175 - 120 * pull), q.line_to(-2268 + o + 420 * pull, FY - 175), q.close_path()), H_("#7a5a8a"))
def hero_mate(c, t):
    acting.LIGHT = dict(x=B2X - 420, shade=.3, rim=(1, .82, .62), rim_a=.45, rim_w=5)
    o = (B2X - 300) - (-2420)
    act(c, "man", HERO, -8470, FY + 40, 1.0, t, "smug" if t < 55.7 or t > 56.3 else "happy", POSE["PULL"] if t > 55.7 else POSE["HIPS"], 1, face="left", jump=(55.72, 14))
    acting.LIGHT = None

# ------------------------------------------------ world
def world(c, t, v):
    x0, x1, y0, y1 = vb(v)
    if t < 4.95 or 20.9 <= t < 26.45 or t >= 57.3:
        sky_frame1(c, v, t); house_front(c, t); hero_window(c, t); lens(c, t); return
    if 4.95 <= t < 7.18 or 17.9 <= t < 20.9 or 47.2 <= t < 51.45:
        globe_scene(c, v, t); return
    if 7.18 <= t < 8.83:
        bedroom(c, t); hero_bedroom(c, t); return
    if 8.83 <= t < 13.75 or 16.4 <= t < 17.9:
        night_sky(c, v, t)
        if t < 13.75: airliner(c, plane_x(t), PLANE0[1], PS, t)
        return
    if 13.75 <= t < 16.4:
        cockpit(c, t); pilots(c, t); panel(c, t); return
    if 26.45 <= t < 28.2:
        bedroom(c, t, night=t < 27.5); return
    if 28.2 <= t < 37.55 or 51.45 <= t < 55.1:
        garden(c, v, t); hero_garden(c, t); return
    if 37.55 <= t < 39.65: lineup(c, v, t); return
    if 39.65 <= t < 44.45: surface(c, v, t); return
    if 44.45 <= t < 47.2: ocean(c, v, t); return
    if 55.1 <= t < 57.3: mate_room(c, t); mate(c, t); hero_mate(c, t); return
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI (screen space)
def w2s(wx, wy, t):
    v = CAM(t); return (wx - v.x) * v.z + 540, (wy - v.y) * v.z + 960
def stamp(c, x, y, txt, u):
    k = ease(u / .18); s = (1.8 - .8 * k) * .8
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(-.12); c.scale(s, s); c.select_font_face("Poppins", 0, 1); c.set_font_size(84); e = c.text_extents(txt)
    rr(c, -e[2] / 2 - 30, -70, e[2] / 2 + 30, 34, 14); c.set_source_rgba(.97, .94, .88, .95 * k); c.fill_preserve(); c.set_source_rgba(.75, .16, .14, .92 * k); c.set_line_width(12); c.stroke()
    c.set_source_rgba(.75, .16, .14, k); c.move_to(-e[2] / 2 - e[0], 6); c.show_text(txt); c.restore()
def bars_card(c, t):
    k = win(t, 9.35, 11.6, .25)
    if k <= 0: return
    X0, X1, Y0 = 110, 970, 500
    c.set_source_rgba(.04, .06, .15, .88 * k); rr(c, X0 - 30, Y0 - 40, X1 + 30, Y0 + 270, 30); c.fill()
    u = ease((t - 9.6) / 1.1)
    for i, (lab, frac, colr) in enumerate((("BRIGHTEST STAR", .085, (.75, .82, 1)), ("VENUS", 1.0, (1, .82, .4)))):
        y = Y0 + 20 + i * 125
        c.select_font_face("Poppins", 0, 1); c.set_font_size(46); c.set_source_rgba(.85, .88, .95, k); c.move_to(X0, y + 34); c.show_text(lab)
        c.set_source_rgba(1, 1, 1, .12 * k); rr(c, X0, y + 52, X1, y + 92, 20); c.fill()
        c.set_source_rgba(*colr, k); rr(c, X0, y + 52, X0 + max(40, (X1 - X0) * frac * (u if i else 1)), y + 92, 20); c.fill()
def phone_pov(c, t):
    """Your phone the night before: alarm 7:00 VENUS switched on; then it rings at dawn."""
    if not 26.45 <= t < 28.2: return
    y = 980 - 60 * back(min(1, (t - 26.45) / .3)) + 1100 * ease((t - 27.88) / .25)
    ring = t >= 27.5; shake = 8 * math.sin(t * 70) if ring else 0
    x = 540 + shake; w, h = 420, 820; sk = (.84, .6, .45); OL_ = (.17, .14, .19)
    c.save(); c.translate(x, y)
    sl = HERO["top"]; c.set_source_rgb(*sl); c.new_path(); c.move_to(-170, h / 2 + 900); c.line_to(-70, h / 2 + 120); c.line_to(170, h / 2 + 100); c.line_to(230, h / 2 + 900); c.close_path(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(4); c.stroke()
    c.set_source_rgb(*sk); c.save(); c.translate(40, h / 2 - 40); c.scale(1, .8); c.new_path(); c.arc(0, 0, 210, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()
    c.set_source_rgba(0, 0, 0, .35); rr(c, -w / 2 + 14, -h / 2 + 20, w / 2 + 14, h / 2 + 20, 60); c.fill()
    rr(c, -w / 2, -h / 2, w / 2, h / 2, 60); c.set_source_rgb(.09, .09, .11); c.fill_preserve(); c.set_source_rgba(.6, .6, .65, 1); c.set_line_width(4); c.stroke()
    c.set_source_rgb(.05, .05, .07); rr(c, -w / 2 + 18, -h / 2 + 18, w / 2 - 18, h / 2 - 18, 46); c.fill()
    c.select_font_face("Poppins", 0, 1)
    if not ring:
        c.set_font_size(40); c.set_source_rgb(.85, .85, .9); e = c.text_extents("ALARM"); c.move_to(-e[2] / 2 - e[0], -h / 2 + 110); c.show_text("ALARM")
        c.set_source_rgb(.13, .13, .16); rr(c, -w / 2 + 40, -140, w / 2 - 40, 120, 30); c.fill()
        c.set_font_size(96); c.set_source_rgb(1, 1, 1); c.move_to(-w / 2 + 60, -20); c.show_text("7:00")
        c.set_font_size(40); c.set_source_rgb(1, .82, .4); c.move_to(-w / 2 + 64, 66); c.show_text("VENUS")
        u = ease((t - 26.85) / .2); rr(c, w / 2 - 136, -82, w / 2 - 50, -36, 23); c.set_source_rgb(*mix((.3, .3, .32), (.3, .78, .4), u)); c.fill()
        c.set_source_rgb(.95, .95, .95); c.new_path(); c.arc(w / 2 - 114 + 42 * u, -59, 20, 0, 6.3); c.fill()
    else:
        p = (t * 2.2) % 1
        for k_ in range(2):
            pp = (p + k_ * .5) % 1; c.set_source_rgba(1, .82, .4, .6 * (1 - pp)); c.set_line_width(6); c.new_path(); c.arc(0, -40, 90 + 160 * pp, 0, 6.3); c.stroke()
        c.set_font_size(120); c.set_source_rgb(1, 1, 1); e = c.text_extents("7:00"); c.move_to(-e[2] / 2 - e[0], -10); c.show_text("7:00")
        c.set_font_size(44); c.set_source_rgb(1, .82, .4); e = c.text_extents("VENUS"); c.move_to(-e[2] / 2 - e[0], 70); c.show_text("VENUS")
        c.set_source_rgb(.85, .25, .2); rr(c, -110, 200, 110, 270, 35); c.fill(); c.set_font_size(36); c.set_source_rgb(1, 1, 1); e = c.text_extents("STOP"); c.move_to(-e[2] / 2 - e[0], 248); c.show_text("STOP")
    c.set_line_width(4)
    for k in range(4):
        c.set_source_rgb(*sk); rr(c, -w / 2 - 30, 30 + k * 74, -w / 2 + 30, 82 + k * 74, 25); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()
    c.set_source_rgb(*sk); c.save(); c.translate(w / 2 - 6, 150); c.rotate(-.45); c.scale(1, 2.2); c.new_path(); c.arc(0, 0, 38, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()
    c.restore()
def fist_pov(c, t):
    """Your fist at arm's length against the sky: Venus just above it, the moon one fist down and to the right."""
    if not 29.95 <= t < 34.42: return
    vx, vy = w2s(*GVEN, t); mx, my = w2s(*GMOON, t)
    rise = back(min(1, (t - 30.0) / .55), 1.3); off = 900 * (1 - rise); sw, sv = 14 * math.sin(t * 2.3), 11 * math.sin(t * 1.7 + 1)
    fx0, fx1 = vx - 150 + sw, vx + 140 + sw; fy0, fy1 = vy + 40 + off + sv, my - 30 + off + sv
    sk = (.84, .6, .45); OL_ = (.17, .14, .19)
    c.save()
    c.set_source_rgb(*mix(HERO["top"], (.15, .1, .1), .35)); c.new_path(); c.move_to(fx0 + 40, fy1 - 20); c.line_to(fx1 + 10, fy1 - 60); c.line_to(1300, 2300); c.line_to(700, 2400); c.close_path(); c.fill_preserve()   # sleeve to the corner
    c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()
    c.set_source_rgba(1, 1, 1, .08); c.new_path(); c.move_to(fx1 - 40, fy1); c.line_to(1100, 2000); c.line_to(1200, 1900); c.line_to(fx1 + 30, fy1 - 50); c.close_path(); c.fill()
    c.set_source_rgb(*mix(HERO["top"], (0, 0, 0), .5)); c.set_line_width(26); c.new_path(); c.move_to(fx0 + 60, fy1 + 30); c.line_to(fx1 + 50, fy1 - 20); c.stroke()      # cuff
    c.set_source_rgb(*sk); rr(c, fx0, fy0, fx1, fy1, 70); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()
    n = 4; hh = (fy1 - fy0) / n
    for k in range(1, n): c.set_source_rgba(.55, .32, .22, .7); c.set_line_width(4); c.new_path(); c.move_to(fx0 + 30, fy0 + hh * k); c.curve_to(fx0 + 110, fy0 + hh * k + 14, fx1 - 120, fy0 + hh * k + 14, fx1 - 30, fy0 + hh * k); c.stroke()
    for k in range(n): c.set_source_rgba(1, .9, .8, .22); c.new_path(); c.arc(fx0 + 60, fy0 + hh * (k + .5), 22, 0, 6.3); c.fill()     # knuckle highlights
    c.set_source_rgb(*mix(sk, (.7, .48, .36), .3)); c.save(); c.translate(fx0 + 10, fy0 + hh * 1.3); c.rotate(.25); c.scale(1, 2.0); c.new_path(); c.arc(0, 0, 44, 0, 6.3); c.restore(); c.fill_preserve()   # thumb
    c.set_source_rgba(*OL_, 1); c.stroke()
    c.restore()
    k = cl((t - 31.65) / .3)
    if k > 0:                                                                                 # bracket: one fist
        bx = fx1 + 50; c.set_source_rgba(1, .85, .45, k); c.set_line_width(7); c.set_line_cap(1); c.new_path()
        c.move_to(bx - 20, vy); c.line_to(bx, vy); c.line_to(bx, my); c.line_to(bx - 20, my); c.stroke()
        tag(c, max(140, fx0 - 120), (vy + my) / 2, "1 FIST", k, 52, "#ffcf6a")
    k2 = cl((t - 33.15) / .3)
    if k2 > 0:
        c.set_source_rgba(1, .85, .45, k2); c.set_line_width(8); c.set_line_cap(1); c.set_dash([18, 14])
        ax0, ay0 = vx + 60, vy + 30; ax1, ay1 = mx - 50, my - 40
        c.new_path(); c.move_to(ax0 + 200, ay0 - 40); c.curve_to(ax0 + 330, ay0 + 60, ax1 + 60, ay1 - 160, ax1 + 10, ay1 - 30); c.stroke(); c.set_dash([])
def depth_gauge(c, t):
    if not 44.55 <= t < 47.2: return
    v = CAM(t); d = max(0, min(900, (v.y - 380) / (4980 - 380) * 900)); k = cl((t - 44.6) / .25)
    X, Y0, Y1 = 850, 620, 1360
    c.set_source_rgba(.02, .05, .1, .8 * k); rr(c, X - 40, Y0 - 60, X + 200, Y1 + 50, 24); c.fill()
    c.set_source_rgba(.6, .85, 1, .5 * k); c.set_line_width(4)
    for i in range(10): yy = Y0 + (Y1 - Y0) * i / 9; c.new_path(); c.move_to(X, yy); c.line_to(X + (40 if i % 3 == 0 else 20), yy); c.stroke()
    yy = Y0 + (Y1 - Y0) * d / 900; c.set_source_rgba(1, .82, .4, k); c.new_path(); c.move_to(X, yy); c.line_to(X + 56, yy - 18); c.line_to(X + 56, yy + 18); c.close_path(); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(40); c.move_to(X + 64, yy + 14); c.show_text(f"{int(round(d, -1))} M")
def days_strip(c, t):
    k = win(t, 52.55, 54.3, .2)
    if k <= 0: return
    days = ["SUN", "MON", "TUE", "WED"]; i = min(3, int((t - 52.55) / .45))
    tag(c, 540, 330, days[i], k, 72, "#ffffff" if i else "#ffcf6a")
def labels(c, t):
    """Key words only (x<930, y<1480)."""
    if 4.2 < t < 4.95: stamp(c, 540, 420, "NOT A STAR", t - 4.22)
    if 5.25 < t < 6.95: tag(c, 540, 330, "VENUS", cl((t - 5.3) / .3), 92, "#ffcf6a")
    if 9.22 < t < 11.62: tag(c, 540, 330, "10× BRIGHTER", cl((t - 9.25) / .3), 72, "#ffcf6a")
    if 15.0 < t < 16.38:
        x, y = w2s(CK - 370, 1640, t); tag(c, min(760, max(300, x + 40)), y + 40, "35,000 FT", cl((t - 15.05) / .25), 56, "#7dffa0")
    if 16.6 < t < 17.85: tag(c, 540, 330, "ANOTHER PLANE?", cl((t - 16.65) / .3), 64, "#ffffff")
    if 21.0 < t < 22.45: tag(c, 540, 330, "SUNDAY 3 JAN", cl((t - 21.05) / .3), 68, "#ffcf6a")
    if 21.1 < t < 24.55:
        sx_, sy_ = w2s(SUNP[0], 1440, t); tag(c, max(110, sx_ + 20), sy_ - 60, "SUN", cl((t - 21.15) / .3), 52, "#ffd28a")
    if 22.9 < t < 24.55: tag(c, 540, 330, "FARTHEST FROM THE SUN", cl((t - 22.95) / .3), 54, "#ffffff")
    if 25.3 < t < 26.4: tag(c, 540, 330, "CRESCENT MOON", cl((t - 25.35) / .3), 62, "#ffffff")
    if 27.55 < t < 28.0: tag(c, 540, 300, "1 HOUR BEFORE SUNRISE", cl((t - 27.6) / .25), 54, "#ffcf6a")
    if 29.2 < t < 29.95: tag(c, 540, 330, "SOUTH-EAST", cl((t - 29.25) / .25), 64, "#ffcf6a")
    if 33.15 < t < 34.4: tag(c, 540, 330, "DOWN & RIGHT", cl((t - 33.2) / .25), 64, "#ffffff")
    if 38.3 < t < 39.63: tag(c, 540, 330, "HOTTEST PLANET", cl((t - 38.35) / .3), 70, "#ff8a5a")
    if 39.85 < t < 41.25:
        lx, ly = w2s(70800, GY - 220, t); tag(c, max(200, lx), ly, "LEAD", cl((t - 39.9) / .3), 76, "#ffffff")
    if 41.9 < t < 42.85: tag(c, 540, 330, "SULFURIC ACID", cl((t - 41.95) / .3), 66, "#d9ff6a")
    if 46.6 < t < 47.2: tag(c, 540, 330, "NEARLY 1 KM", cl((t - 46.62) / .25), 72, "#ffcf6a")
    if 47.65 < t < 49.6: tag(c, 540, 330, "ACID CLOUDS", cl((t - 47.7) / .3), 68, "#d9ff6a")

    if 54.4 < t < 55.08: tag(c, 540, 330, "BACK IN FEBRUARY", cl((t - 54.45) / .25), 60, "#ffcf6a")
def cockpit_frame(c, t):
    """POV out of the windscreen: frame, pillars, glareshield; a ghost plane over Venus."""
    if not 16.4 <= t < 17.9: return
    vx, vy = w2s(*NSV, t); k = win(t, 16.6, 17.78, .2)
    g = cairo.LinearGradient(0, 700, 0, 1290); g.add_color_stop_rgba(0, .1, .14, .32, 0); g.add_color_stop_rgba(.75, .16, .2, .42, .55); g.add_color_stop_rgba(.8, .03, .05, .1, .95); g.add_color_stop_rgba(1, .02, .03, .07, 1)
    c.set_source(g); c.rectangle(0, 700, 1080, 600); c.fill()                                     # horizon + dark sea inside the panes
    for i in range(5): c.set_source_rgba(1, .97, .88, .22 - .03 * i); c.rectangle(vx - 20 - 9 * i + 6 * math.sin(t * 3 + i), 1195 + i * 16, 40 + 18 * i, 2); c.fill()
    if k > 0:
        c.set_source_rgba(.85, .9, 1, .8 * k); c.set_line_width(8)
        c.save(); c.translate(vx, vy); s = 1.0 + .15 * (t - 16.6); c.scale(s, s)
        c.set_source_rgba(.75, .8, .92, .5 * k); c.new_path(); c.move_to(-280, 26); c.line_to(-34, 4); c.line_to(-34, -10); c.line_to(34, -10); c.line_to(34, 4); c.line_to(280, 26); c.line_to(280, 34); c.line_to(-280, 34); c.close_path(); c.fill()
        c.new_path(); c.arc(0, 0, 36, 0, 6.3); c.fill()                                                            # fuselage, head-on
        c.new_path(); c.move_to(-8, -30); c.line_to(-4, -150); c.line_to(4, -150); c.line_to(8, -30); c.close_path(); c.fill()   # tail fin
        for sx in (-1, 1): c.new_path(); c.arc(sx * 120, 52, 20, 0, 6.3); c.fill()                                 # engines
        glow(c, -280, 30, 60, "#ff3030", .9 * k); glow(c, 280, 30, 60, "#30ff60", .9 * k)
        for sx in (-1, 1): glow(c, sx * 60, 20, 80, "#ffffff", .7 * k)
        c.restore()
    c.set_source_rgb(.07, .075, .09); c.new_path(); c.rectangle(0, 0, 1080, 1920)
    c.move_to(70, 380); c.line_to(500, 330); c.line_to(510, 1250); c.line_to(90, 1300); c.close_path()
    c.move_to(580, 330); c.line_to(1010, 380); c.line_to(990, 1300); c.line_to(570, 1250); c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.set_source_rgb(.12, .13, .16); c.rectangle(0, 1290, 1080, 80); c.fill()
    for i, sx in enumerate((160, 420, 660, 920)):
        c.set_source_rgb(.03, .04, .06); rr(c, sx - 110, 1460, sx + 110, 1640, 12); c.fill(); glow(c, sx, 1550, 180, "#7fb2ff", .15)
        c.save(); rr(c, sx - 96, 1474, sx + 96, 1626, 8); c.clip()
        if i in (0, 3):
            c.set_source_rgb(.2, .45, .85); c.rectangle(sx - 96, 1474, 192, 76); c.fill(); c.set_source_rgb(.5, .32, .18); c.rectangle(sx - 96, 1550, 192, 76); c.fill()
            c.set_source_rgb(1, 1, 1); c.rectangle(sx - 96, 1548, 192, 4); c.fill(); c.set_source_rgb(1, .85, .2); c.rectangle(sx - 30, 1546, 60, 8); c.fill()
        else:
            c.set_source_rgb(.02, .03, .05); c.paint(); c.set_source_rgb(.9, .3, .9); c.set_line_width(4); c.new_path(); c.move_to(sx, 1626); c.line_to(sx + 16, 1474); c.stroke()
            c.set_source_rgba(.4, .8, 1, .7); c.set_line_width(2); c.new_path(); c.arc(sx, 1626, 90, math.pi, 2 * math.pi); c.stroke()
        c.restore()
def U_world(c, lt):
    cockpit_frame(c, lt); bars_card(c, lt); phone_pov(c, lt); fist_pov(c, lt); depth_gauge(c, lt); days_strip(c, lt); labels(c, lt)

def title(c):
    rr(c, 60, 110, 1020, 420, 40); c.set_source_rgba(.04, .06, .15, .9); c.fill()
    outline_text(c, "THIS SUNDAY", 540, 186, 50, "#ffcf6a", 8)
    outline_text(c, "THE BRIGHTEST 'STAR'", 540, 268, 66, "#ffffff", 10)
    outline_text(c, "ISN'T A STAR", 540, 380, 104, "#ffffff", 14)

# ------------------------------------------------ captions
PHRASES = ["This Sunday,", "before sunrise,", "the brightest \"star\"", "in the sky", "isn't a star.", "It's Venus.", "A whole planet.", "And all you need", "is a window.",
           "It's over ten times", "brighter than any star", "at night.", "So bright,", "one airline pilot,", "just woken from a nap", "at thirty-five", "thousand feet,", "mistook it",
           "for another plane.", "But what makes it", "shine like that...", "is horrifying.", "Sunday's its big day.", "Its farthest point", "from the sun", "in our sky,",
           "with a crescent moon", "right beside it.", "So set an alarm.", "An hour before sunrise,", "look south-east.", "Hold your fist out", "at arm's length.",
           "The moon's", "one fist away,", "down and to the right.", "Now,", "here's why it shines.", "That pretty little light", "is the hottest planet", "in our solar system.",
           "Hot enough", "to melt lead.", "Clouds made of acid.", "Air so heavy,", "standing there", "would feel like being", "nearly a kilometre", "underwater.",
           "And those acid clouds?", "They're the shine.", "You're looking at", "sunlight bouncing", "off acid.", "After Sunday,", "the moon drifts off", "until February.",
           "So...", "who are you dragging", "out of bed?"]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def cap_y(t):
    if t < 2.75: return 1700
    if 2.75 <= t < 4.95: return 1380
    if t < 4.95 or 24.6 <= t < 26.45: return 1520
    if 26.45 <= t < 28.2: return 1520
    if 44.45 <= t < 47.2: return 1620
    if 39.65 <= t < 41.25: return 1550
    if 13.75 <= t < 16.4: return 1290
    return 1380
def caption(c, t):
    c.save(); c.translate(-40, 0); r = karaoke(c, t, WORDS, CAP, END - .4, y=cap_y(t), maxw=740); c.restore(); return r

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))

_VIG = {}
def grade(img, t):
    bgr = img[:, :, :3]; h, w = bgr.shape[:2]
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
        _VIG[(h, w)] = cv2.resize(np.clip(1 - .3 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1), (w, h)).astype(np.float32)[:, :, None]
    out = img.copy(); b = bgr.copy()
    if 19.9 <= t < 20.9: b = cv2.addWeighted(b, .9, np.full_like(b, (20, 40, 210)), .1 * ease((t - 19.95) / .25), 0)
    if 39.65 <= t < 44.45: b = cv2.addWeighted(b, .92, np.full_like(b, (40, 120, 220)), .08, 0)
    out[:, :, :3] = (b.astype(np.float32) * _VIG[(h, w)]).astype(np.uint8)
    return out
def zoom_blur(img, k):
    acc = img.astype(np.float32); h, w = img.shape[:2]
    for s in (1.03, 1.06, 1.1):
        z = 1 + (s - 1) * k * 2; M_ = np.float32([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]]); acc += cv2.warpAffine(img, M_, (w, h), borderMode=cv2.BORDER_REFLECT)
    return (acc / 4).astype(np.uint8)
def flash(img, t):
    for T in (4.95, 17.9, 37.55, 51.45):
        u = abs(t - T)
        if u < .12: img[:, :, :3] = cv2.addWeighted(img[:, :, :3], 1 - .6 * (1 - u / .12), np.full_like(img[:, :, :3], 255), .6 * (1 - u / .12), 0)
    return img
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
        img = flash(img, t)
        for T in (4.22, 16.5, 19.97, 43.45, 55.78): img = punch(img, t, T)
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/vs.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "venus", "/home/claude/venus_v.mp4", only)
