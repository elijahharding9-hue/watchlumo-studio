"""Everyone Near You Can Hear Your Thoughts (owner-approved radius script, 23 Dec 2026). Grown-up look (LEARNINGS 65):
thin soft outlines, muted real colours, nose on front faces, two-tone light + rim on every character, filmic grade.
One world: BEDROOM | HALL | STREET | CLASS | SHOP | PARK | LAB, with the overhead MAP floating above the street.
python3 thoughts.py beats | sheet t.. | render [ONLY=a,b]"""
import sys, os, math, json, colorsys
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import styles, acting
import pieces as P
from readaloud import FY, cl, kf, room, MUMK
from bro import guy, text, person
import ctcam as CC
import side as SD
from animals import dog
from acting import act, POSE, shadow
from depth import glow, punch
from capk import karaoke
from earth import tag
from wardrobe import dress_as
import numpy as np, cv2

# ------------------------------------------------ grown-up switches
_AI = styles.Art.__init__
def _init(s, ctx, ol, olc): _AI(s, ctx, ol * .45, (.17, .14, .19))
styles.Art.__init__ = _init; styles.NOSE = True

JOB = "/home/claude/watchlumo-studio/jobs/2026-12-31-1830-thoughts"
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json"))]
END = 74.6

BEATS = [(0.0, "STREET hook: glowing circle round you, everyone inside it turns and stares (frame 1)"),
         (3.37, "MAP from above: the circle grows, ten footsteps to its edge, people inside light up"),
         (8.87, "MAP: an ON switch that won't turn off; then the 24h timer starts"),
         (11.67, "BEDROOM: you asleep at 7am, '6,000+ thoughts a day', thought #1"),
         (17.0, "BEDROOM|HALL cutaway: mom shouts through the wall, you yell 'Yeah!' asleep, she hears the thought"),
         (23.29, "HALL: you at the front door, mom hands on hips: '1-2 lies a day', ALL CAUGHT"),
         (28.57, "STREET bus stop: someone waves, you've forgotten his name: DAN? DAVE? D..."),
         (35.92, "CLASS: you nod along thinking about a burger; pie chart 47% on the board; teacher turns"),
         (45.04, "SHOP: paying; close-up of the card machine, the PIN digits pop out; the queue behind leans in"),
         (50.85, "PARK at lunch: the secret (censored card), you try not to think of it"),
         (56.13, "LAB 1987: the white bear study, bell rings each time, more than once a minute"),
         (61.59, "PARK: everyone around you knows"),
         (63.78, "STREET evening light: everyone has their own circle; they smile, same thoughts"),
         (71.58, "STREET: back to frame 1 for the loop")]

# ------------------------------------------------ palette + cast
def _mute(col, s=.6, v=.93):
    if col is None: return None
    if isinstance(col, str): col = H_(col)
    h, sa, va = colorsys.rgb_to_hsv(*col[:3]); return colorsys.hsv_to_rgb(h, sa * s, va * v)
def M(d, **k):
    d = dict(d); d.update(k)
    for key in ("top", "top2", "pants", "shoe"):
        if key in d and d[key] is not None and key not in k: d[key] = _mute(d[key])
    return d
HERO = guy(3, moutfit="hoodie", top=H_("#c4622d"), top2=H_("#e9dccb"), hair=H_("#3a2618"), hstyle="short", beard=None, stubble=False, glasses=False,
           pants=H_("#2f3b52"), shoe=H_("#e8e6e1"), skin=H_("#e0a984"), eye=.13, hsq=1.1)
MOM = dict(MUMK, top=H_("#5f7184"), top2=H_("#d9d2c4"), woutfit="jacket", pants=H_("#3a3a44"), whair="bun", hair=H_("#6b625c"), skin=H_("#c98e6a"), shoe=H_("#4a3f3a"), eye=.14, hsq=1.12)
DAN = M(guy(12), moutfit="jacket", top=H_("#3e5570"), top2=H_("#d9d2c4"), beard=None, eye=.13, hsq=1.1)
TEACH = M(dress_as(dict(MUMK, whair="bun", hair=H_("#4a3324"), skin=H_("#c98e6a")), "teacher", "woman"), eye=.14, hsq=1.1)
STU = M(guy(15), moutfit="tee", top=H_("#4f7a78"), eye=.13, hsq=1.1)
STU2 = M(dict(MUMK, whair="ponytail", hair=H_("#6a4a2a"), skin=H_("#f0c7a4")), top=H_("#b08a3a"), eye=.14, hsq=1.1)
CASH = M(dress_as(guy(21), "shop worker", "man"), eye=.13, hsq=1.1)
Q1 = M(dict(MUMK, whair="long", hair=H_("#1d1715"), skin=H_("#8d5a3b")), top=H_("#5f7d62"), eye=.14, hsq=1.1)
Q2 = M(guy(25), moutfit="jacket", top=H_("#7a5a3e"), eye=.13, hsq=1.1)
Q3 = M(guy(27), moutfit="jumper", top=H_("#6b6f78"), eye=.13, hsq=1.1)
PW = M(dict(MUMK, whair="ponytail", hair=H_("#3a2a20"), skin=H_("#e8b893")), top=H_("#a0574a"), eye=.14, hsq=1.1)
PM = M(guy(31), moutfit="jacket", top=H_("#4a5a7a"), eye=.13, hsq=1.1)
PJ = M(guy(33), moutfit="tee", top=H_("#5a7d9a"), eye=.13, hsq=1.1)
SCI = M(dress_as(guy(40), "scientist", "man"), eye=.13, hsq=1.1)
SUBJ = M(guy(44), moutfit="jumper", top=H_("#7a6a5a"), eye=.13, hsq=1.1)
S1 = M(dict(MUMK, whair="shoulder", hair=H_("#5a3a28"), skin=H_("#f1c9a5")), top=H_("#6a7f99"), eye=.14, hsq=1.1)
S2 = M(guy(51), moutfit="shirt", top=H_("#8a7a5a"), eye=.13, hsq=1.1)
S3 = M(guy(53), moutfit="jumper", top=H_("#5a6b4a"), eye=.13, hsq=1.1)
S4 = M(dict(MUMK, whair="bun", hair=H_("#1f1814"), skin=H_("#7a4a33")), top=H_("#9a5a6a"), eye=.14, hsq=1.1)
W1 = M(guy(55), moutfit="jacket", top=H_("#3f4a5a"), eye=.13, hsq=1.1)
W2 = M(dict(MUMK, whair="long", hair=H_("#7a5030"), skin=H_("#efc39c")), top=H_("#7c6a8a"), eye=.14, hsq=1.1)
DOGST = dict(coat="#8a6a4a", patch="#e8dcc8", collar="#3a4a6a", size=.9)
for _d in (HERO, DAN, STU, CASH, Q2, Q3, PM, PJ, SCI, SUBJ, S2, S3, W1): _d.update(arm_u=150, arm_f=128)       # grown-up arms (no knee-length noodles)
for _d in (MOM, TEACH, STU2, Q1, PW, S1, S4, W2): _d.update(arm_u=140, arm_f=122)
POSE["POCKET"] = dict(L=(10, -80, True), R=(10, -80, True))       # hands at the hoodie pocket
POSE["CROSS_LOW"] = dict(L=(5, -120, True), R=(5, -120, True))    # arms folded low
POSE["STIFF"] = dict(L=(6, 3, False), R=(6, 3, False))            # frozen, arms by the sides

# ------------------------------------------------ world layout
BED0, WALLX, HALL1 = 0, 1260, 2500
ST0, ST1 = 2500, 5300
CL0, CL1 = 5300, 6700
SH0, SH1 = 6700, 8400
PK0, PK1 = 8400, 9900
LB0, LB1 = 9900, 11200
MAPX, MAPY = 3300, -1700              # overhead map, floating above the street
HX, HFY = 3300, 1960                  # you, on the street (hook / twist / loop)
BUSX = 4520; DANX = 4900              # bus stop scene
DESKY = 1640                          # top of desks / counter fronts
F1 = (HX, 1250, 1.07)

CAMK = [(0, *F1), (3.0, HX, 1245, 1.11),
        (3.32, HX, -900, .9), (3.6, MAPX, -1650, 1.0), (8.5, MAPX, -1650, 1.13), (8.82, HX, 1180, 1.7), (11.25, HX, 1185, 1.78),   # crane up to the map, back down to you
        (11.55, 640, 1300, 1.2), (14.3, 680, 1310, 1.28), (14.6, 800, 1380, 1.55), (16.75, 820, 1390, 1.63),                         # bedroom
        (17.0, 1130, 1280, .98), (20.3, 1140, 1290, 1.09), (20.55, 1150, 1300, 1.1), (23.05, 1155, 1300, 1.14),                       # cutaway, mom
        (23.3, 2080, 1280, 1.1), (26.4, 2090, 1280, 1.14), (26.65, 2110, 1300, 1.26), (28.3, 2130, 1300, 1.3),                         # hall door
        (28.55, 4700, 1290, 1.12), (31.9, 4710, 1290, 1.16), (32.1, 4700, 1290, 1.3), (35.7, 4710, 1290, 1.36),                         # bus stop
        (35.95, 5980, 1270, .95), (39.3, 5990, 1270, .99), (39.55, 6140, 1140, 1.35), (42.0, 6140, 1140, 1.39), (42.25, 5980, 1280, .97), (44.8, 5960, 1295, 1.05),   # class
        (45.05, 7420, 1290, 1.0), (46.45, 7410, 1290, 1.03), (46.7, 7330, 1540, 3.6), (48.45, 7330, 1540, 3.75), (48.75, 7800, 1300, .95), (50.6, 7805, 1300, .98),   # shop
        (50.85, 8960, 1300, 1.2), (53.1, 8960, 1300, 1.26), (53.35, 8930, 1320, 1.6), (55.9, 8930, 1320, 1.66),                         # park, the secret
        (56.15, 10470, 1240, 1.08), (58.0, 10470, 1240, 1.12), (58.2, 10460, 1210, 1.17), (61.35, 10465, 1210, 1.21),                    # lab
        (61.6, 9150, 1290, .95), (63.5, 9155, 1290, .98),                                                                              # park, everyone knows
        (63.8, HX, 1300, .8), (65.9, HX, 1300, .84), (66.15, HX, 1270, .98), (71.3, HX, 1265, 1.02), (73.6, *F1), (END, *F1)]
UIS = ()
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
def box(c, x0, y0, x1, y1, col, ol=True):
    A = Art(c, 6 if ol else 0, OLC); A.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], H_(col) if isinstance(col, str) else col, smooth=False)
def head_top(kind, x, fy, sc): return (x, fy - acting.HEAD.get(kind, 852) * sc)

AMBER = "#ffcf6a"
TWC = ["#9fb8c8", "#a9bf96", "#c9a3b0", "#b4a8c8"]
def rings(c, x, y, t, t0, col=AMBER, rate=1.0, r0=60, grow=150, w=12, n=3, k=1.0, span=17, ang=-90):
    """Thought broadcast: arcs rising from above a head (x, y = head top)."""
    if k <= 0 or t < t0: return
    rr_, gg, bb = H_(col); ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); ox, oy = x - 40 * ca, y - 40 * sa
    glow(c, x + (r0 + 40) * ca, y + (r0 + 40) * sa, 120, col, .22 * k)
    for j in range(n):
        p = ((t - t0) / rate + j / n) % 1; R_ = r0 + grow * p; al = k * (1 - .6 * p); lw = w * (1.3 - .5 * p)
        c.set_line_cap(1); c.new_path(); c.arc(ox, oy, R_ + 40, math.radians(ang - span), math.radians(ang + span))
        c.set_source_rgba(.12, .1, .16, al * .7); c.set_line_width(lw + 6); c.stroke_preserve(); c.set_source_rgba(rr_, gg, bb, al); c.set_line_width(lw); c.stroke()

def floor_circle(c, x, y, rx, ry, t, k=1.0, col=AMBER, core=False):
    """The hearing radius on the ground: soft glowing ellipse with a slow pulse."""
    if k <= 0: return
    r, g, b = H_(col); c.save(); c.translate(x, y); c.scale(1, ry / rx)
    gr = cairo.RadialGradient(0, 0, rx * .2, 0, 0, rx); gr.add_color_stop_rgba(0, r, g, b, 0); gr.add_color_stop_rgba(.82, r, g, b, .10 * k); gr.add_color_stop_rgba(1, r, g, b, .22 * k)
    c.set_source(gr); c.arc(0, 0, rx, 0, 2 * math.pi); c.fill()
    for lw, a in ((26, .16), (12, .35), (5, .9)):
        c.set_source_rgba(r, g, b, min(1, a * k)); c.set_line_width((lw * rx / ry * .35 + lw * .3) * (1.5 if core else 1)); c.new_path(); c.arc(0, 0, rx, 0, 2 * math.pi); c.stroke()
    if core: c.set_source_rgba(1, .97, .85, .85 * k); c.set_line_width(3 * rx / ry * .35 + 2); c.new_path(); c.arc(0, 0, rx, 0, 2 * math.pi); c.stroke()
    p = (t * .6) % 1                                                                    # pulse travelling outwards
    c.set_source_rgba(r, g, b, .45 * k * (1 - p)); c.set_line_width(8); c.new_path(); c.arc(0, 0, rx * (.35 + .65 * p), 0, 2 * math.pi); c.stroke()
    c.restore()

def card(c, x, y, k, w=200, h=150, fn=None, bg=(.98, .96, .92)):
    """Thought card (an image of what you're thinking), floating above a head."""
    if k <= 0: return
    q = back(min(1, k / .4)); c.save(); c.translate(x, y); c.scale(q, q)
    rr(c, -w / 2, -h / 2, w / 2, h / 2, 26); c.set_source_rgba(*bg, .97); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    if fn: fn(c)
    c.restore()
def burger(c, s=1.0):
    A = Art(c, 5, OLC); c.save(); c.scale(s, s)
    A.shape(lambda q: (q.move_to(-62, 0), q.curve_to(-62, -58, 62, -58, 62, 0), q.close_path()), H_("#d79a4a"))
    A.poly([(-66, 4), (66, 4), (60, 18), (-60, 18)], H_("#6f9a3a")); A.poly([(-62, 18), (62, 18), (62, 34), (-62, 34)], H_("#6a3a22"))
    A.shape(lambda q: (q.move_to(-60, 36), q.line_to(60, 36), q.curve_to(60, 58, -60, 58, -60, 36), q.close_path()), H_("#d79a4a"))
    for sx, sy in ((-26, -28), (6, -36), (30, -24)): c.set_source_rgb(1, .95, .8); c.arc(sx, sy, 4, 0, 6.3); c.fill()
    c.restore()
def closed_eyes(c):
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(7); c.set_line_cap(1)
    for sx in (-48, 48):
        c.new_path(); c.arc(sx, -8, 32, .25, math.pi - .25); c.stroke()
        for a in (.7, 1.57, 2.44): c.move_to(sx + 32 * math.cos(a), -8 + 32 * math.sin(a)); c.line_to(sx + 44 * math.cos(a), -8 + 44 * math.sin(a)); c.stroke()
def secret(c, s=1.0):
    c.save(); c.scale(s, s)
    for i, w in enumerate((130, 96, 120)): c.set_source_rgb(.12, .1, .14); rr(c, -70, -44 + i * 30, -70 + w, -26 + i * 30, 6); c.fill()
    A = Art(c, 5, OLC); A.poly([(52, -6), (84, -6), (84, 22), (52, 22)], H_("#c9a23a"), smooth=False)
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(6); c.new_path(); c.arc(68, -8, 12, math.pi, 0); c.stroke()
    c.restore()
def bear(c, s=1.0):
    """Polar bear, side view: heavy body, thick legs, long head with a snout, small round ears."""
    A = Art(c, 5, OLC); c.save(); c.scale(s, s); w_ = H_("#f3f1ea"); sh = H_("#d9d5c8")
    for lx in (-48, 22): A.poly([(lx, 14), (lx + 26, 14), (lx + 24, 52), (lx + 2, 52)], sh, smooth=False)       # far legs
    A.shape(lambda q: (q.move_to(-66, 10), q.curve_to(-70, -30, -20, -40, 20, -30), q.curve_to(40, -26, 52, -18, 56, -6), q.line_to(50, 26), q.curve_to(10, 36, -40, 36, -66, 10), q.close_path()), w_)   # body
    for lx in (-36, 34): A.poly([(lx, 14), (lx + 28, 14), (lx + 26, 56), (lx + 2, 56)], w_, smooth=False)      # near legs
    A.shape(lambda q: (q.move_to(40, -20), q.curve_to(52, -40, 74, -38, 86, -26), q.curve_to(98, -22, 100, -10, 92, -6), q.curve_to(78, -2, 60, 2, 48, 4), q.close_path()), w_)   # head + snout
    A.ell(56, -36, 7, 7, w_)                                                                                   # ear
    c.set_source_rgb(.1, .1, .12); c.arc(96, -14, 4.5, 0, 6.3); c.fill(); c.arc(70, -26, 3.2, 0, 6.3); c.fill()
    c.restore()

# ------------------------------------------------ sets
def sky(c, x0, x1, y0, y1, top, bot):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()

SIGNS = [("CAFE", "#4f6b5a"), ("PHARMACY", "#3f5d7a"), ("BAKERY", "#8a5a3a"), ("BOOKS", "#5a4a6a"), ("BARBER", "#6a3a3a"), ("DELI", "#4a5a4a")]
FAC = ["#a8735a", "#bfa588", "#8f9a9c", "#b08a6a", "#9a7a66", "#a99a86"]
def facade(c, x0, x1, top, i):
    A = Art(c, 6, OLC); col = H_(FAC[i % len(FAC)])
    A.poly([(x0, top), (x1, top), (x1, FY), (x0, FY)], col, smooth=False)
    A.poly([(x0 - 6, top - 26), (x1 + 6, top - 26), (x1 + 6, top), (x0 - 6, top)], tuple(v * .8 for v in col), smooth=False)
    nw = max(2, int((x1 - x0) // 170)); gap = (x1 - x0) / nw
    y = top + 70
    while y < FY - 700:
        for j in range(nw):
            wx = x0 + gap * (j + .5); A.poly([(wx - 46, y), (wx + 46, y), (wx + 46, y + 130), (wx - 46, y + 130)], H_("#c7d3d8"), smooth=False)
            c.set_source_rgba(1, 1, 1, .25); c.move_to(wx - 30, y + 110); c.line_to(wx + 10, y + 16); c.line_to(wx + 26, y + 16); c.line_to(wx - 14, y + 110); c.fill()
            A.poly([(wx - 54, y + 130), (wx + 54, y + 130), (wx + 54, y + 142), (wx - 54, y + 142)], H_("#e6e0d6"), smooth=False)
        y += 210
    nm, sc_ = SIGNS[i % len(SIGNS)]
    A.poly([(x0 + 20, FY - 640), (x1 - 20, FY - 640), (x1 - 20, FY - 540), (x0 + 20, FY - 540)], H_(sc_), smooth=False)
    text(c, nm, (x0 + x1) / 2, FY - 572, 58, H_("#f1e7d3"))
    A.poly([(x0 + 30, FY - 520), (x1 - 160, FY - 520), (x1 - 160, FY - 40), (x0 + 30, FY - 40)], H_("#9fb4bd"), smooth=False)
    c.set_source_rgba(1, 1, 1, .18); c.move_to(x0 + 60, FY - 60); c.line_to(x0 + 200, FY - 500); c.line_to(x0 + 260, FY - 500); c.line_to(x0 + 120, FY - 60); c.fill()
    A.poly([(x1 - 140, FY - 470), (x1 - 40, FY - 470), (x1 - 40, FY), (x1 - 140, FY)], tuple(v * .7 for v in H_(sc_)), smooth=False)
    A.poly([(x0 + 20, FY - 40), (x1 - 160, FY - 40), (x1 - 160, FY), (x0 + 20, FY)], tuple(v * .75 for v in col), smooth=False)

def street(c, t, x0, x1, evening=False):
    sky(c, x0, x1, -800, FY, "#9fb9cc", "#e2e4df")
    for i in range(0, 6):
        xa = ST0 + 40 + i * 560
        if xa + 560 > x0 - 10 and xa < x1 + 10: facade(c, xa, xa + 560, 520 + (i * 137) % 260, i)
    c.set_source_rgb(*H_("#c6c0b5")); c.rectangle(x0, FY, x1 - x0, 230); c.fill()             # pavement
    c.set_source_rgba(.4, .38, .35, .35); c.set_line_width(3)
    for xx in range(int(x0), int(x1), 160): c.move_to(xx, FY); c.line_to(xx - 60, FY + 230)
    c.move_to(x0, FY + 115); c.line_to(x1, FY + 115); c.stroke()
    c.set_source_rgb(*H_("#e1ddd4")); c.rectangle(x0, FY + 230, x1 - x0, 22); c.fill()
    c.set_source_rgb(*H_("#4a4d55")); c.rectangle(x0, FY + 252, x1 - x0, 700); c.fill()
    for xx in range(int(x0) + 40, int(x1), 260): c.set_source_rgb(.86, .84, .78); c.rectangle(xx, FY + 420, 130, 14); c.fill()
    for lx in (2780, 3900, 5150):
        if x0 - 200 < lx < x1 + 200: P.street_light(c, lx, FY + 40, 2.4, on=evening)
    if evening:
        c.set_source_rgba(.95, .55, .25, .12); c.rectangle(x0, -800, x1 - x0, 3000); c.fill()

def bus_stop(c, x):
    A = Art(c, 6, OLC)
    A.poly([(x - 260, FY - 990), (x + 260, FY - 990), (x + 260, FY - 950), (x - 260, FY - 950)], H_("#3a4048"), smooth=False)
    for px in (x - 240, x + 240): A.poly([(px - 10, FY - 950), (px + 10, FY - 950), (px + 10, FY + 40), (px - 10, FY + 40)], H_("#3a4048"), smooth=False)
    c.set_source_rgba(.75, .85, .9, .22); c.rectangle(x - 230, FY - 950, 460, 870); c.fill()
    A.poly([(x + 60, FY - 880), (x + 220, FY - 880), (x + 220, FY - 420), (x + 60, FY - 420)], H_("#d9d2c2"), smooth=False)   # ad panel
    text(c, "CITY", x + 140, FY - 700, 46, H_("#3f5d7a")); text(c, "MUSEUM", x + 140, FY - 640, 34, H_("#3f5d7a"))
    P.bench(c, x + 40, FY + 10, 1.6, "#5a5a60")
    text(c, "BUS", x + 140, FY - 560, 46, H_("#c0453a"))

def map_view(c, t):
    """Overhead map of the street with you in the middle and the circle of everyone who can hear you."""
    x0, y0, x1, y1 = MAPX - 700, MAPY - 1200, MAPX + 700, MAPY + 1200
    c.set_source_rgb(*H_("#cbc6bc")); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    for i, (yy, h) in enumerate(((y0, 520), (MAPY + 560, 640))):
        c.set_source_rgb(*H_("#4d5058" if i else "#8d6a58")); c.rectangle(x0, yy, x1 - x0, h); c.fill()
    for k, xx in enumerate(range(int(x0), int(x1), 230)):
        c.set_source_rgb(*H_(["#9a6e5a", "#7f8a8c", "#a88a6e", "#8a6a5e"][k % 4])); c.rectangle(xx + 10, y0, 210, 500); c.fill()
        c.set_source_rgba(0, 0, 0, .12); c.rectangle(xx + 10, y0 + 470, 210, 30); c.fill()
    for xx in range(int(x0) + 30, int(x1), 260): c.set_source_rgb(.86, .84, .78); c.rectangle(xx, MAPY + 860, 130, 16); c.fill()
    for k, (y_, v_, col) in enumerate(((MAPY + 760, 420, "#6a7f99"), (MAPY + 990, -360, "#a0574a"))):          # cars driving past, from above
        cx_ = x0 + ((t * v_ + k * 700) % 1800) - 200
        c.set_source_rgba(0, 0, 0, .25); rr(c, cx_ - 112, y_ - 44, cx_ + 118, y_ + 54, 30); c.fill()
        c.set_source_rgb(*H_(col)); rr(c, cx_ - 120, y_ - 52, cx_ + 110, y_ + 46, 30); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(4); c.stroke()
        c.set_source_rgb(.72, .82, .88); rr(c, cx_ - 50, y_ - 40, cx_ + 40, y_ + 34, 14); c.fill()
    for tx, ty in ((MAPX - 560, MAPY - 520), (MAPX + 540, MAPY + 440)):
        c.set_source_rgba(0, 0, 0, .15); c.arc(tx + 16, ty + 16, 80, 0, 6.3); c.fill(); c.set_source_rgb(*H_("#5d7f55")); c.arc(tx, ty, 80, 0, 6.3); c.fill()
    lt = t - 3.37; R = 430 * ease((t - 3.6) / 1.4)
    if R > 4:
        r, g, b = H_(AMBER); c.set_source_rgba(r, g, b, .14); c.arc(MAPX, MAPY, R, 0, 6.3); c.fill()
        for lw, a in ((26, .2), (12, .45), (5, 1)): c.set_source_rgba(r, g, b, a); c.set_line_width(lw); c.new_path(); c.arc(MAPX, MAPY, R, 0, 6.3); c.stroke()
        if t > 5.0:
            for j in range(3):
                p = ((t - 5.0) / 1.1 + j / 3) % 1; c.set_source_rgba(r, g, b, .5 * (1 - p)); c.set_line_width(7); c.new_path(); c.arc(MAPX, MAPY, 70 + (R - 70) * p, 0, 6.3); c.stroke()
    for i in range(10):                                                            # ten footsteps to the edge
        k = cl((t - 5.55 - i * .1) / .12)
        if k <= 0: continue
        fx = MAPX + 70 + i * 37; fy = MAPY + (14 if i % 2 else -14)
        c.save(); c.translate(fx, fy); c.scale(k, k); c.set_source_rgba(.2, .17, .22, .85); c.save(); c.scale(1, .55); c.arc(0, 0, 15, 0, 6.3); c.restore(); c.fill(); c.arc(11, 0, 6, 0, 6.3); c.fill(); c.restore()
    for (px, py, vx, vy, col) in MAPPEOPLE:                                      # people walking about
        x = MAPX + px + 2 * vx * lt; y = MAPY + py + 2 * vy * lt; d = math.hypot(x - MAPX, y - MAPY); inside = d < R - 10
        cc = H_(col) if inside else (.66, .66, .67); hcol = (.24, .18, .14) if inside else (.46, .46, .48)
        a = math.atan2(MAPY - y, MAPX - x) if inside else math.atan2(vy, vx)          # people inside turn to face you
        if inside:
            g = cairo.RadialGradient(x, y, 10, x, y, 70); g.add_color_stop_rgba(0, *H_(AMBER), .55); g.add_color_stop_rgba(1, *H_(AMBER), 0); c.set_source(g); c.arc(x, y, 70, 0, 6.3); c.fill()
        topdown(c, x, y, a, cc, hcol, t + px, 1.25)
    topdown(c, MAPX, MAPY, -math.pi / 2, HERO["top"], HERO["hair"], 0, 1.8)                                        # you
MAPPEOPLE = [(-600, -260, 22, 0, "#6a7f99"), (-330, 220, 14, -2, "#9a5a6a"), (260, -330, -8, 3, "#5a7d6a"), (380, 210, -14, -1, "#8a7a5a"),
             (-120, 250, 6, -3, "#5a6b8a"), (640, 40, -24, 0, "#7a5a8a"), (-700, 60, 28, 0, "#4a6a7a"), (20, -300, -6, 2, "#a0574a"), (560, -460, -18, 6, "#6b6f78")]

def topdown(c, x, y, a, cc, hcol, ph, s=1.0, skin=(.88, .66, .52)):
    """A person seen from straight above: shoulders, two arms with hands, a little of the feet, head with a hair parting."""
    c.save(); c.translate(x, y); c.rotate(a + math.pi / 2); c.scale(s, s); OL_ = (.17, .14, .19)
    c.set_source_rgba(0, 0, 0, .18); rr(c, -40, -12, 52, 34, 22); c.fill()
    sw = 9 * math.sin(ph * 7)
    for sg in (-1, 1):                                                         # feet peeking out in front / behind
        c.set_source_rgb(.25, .25, .28); rr(c, sg * 14 - 8, -30 + sg * sw * .6, sg * 14 + 8, -16 + sg * sw * .6, 6); c.fill()
    for sg in (-1, 1):                                                         # arms + hands
        c.set_source_rgb(*tuple(v * .86 for v in cc)); rr(c, sg * 40 - 10, -10 - sg * sw, sg * 40 + 10, 22 - sg * sw, 9); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(2.5); c.stroke()
        c.set_source_rgb(*skin); c.arc(sg * 40, -14 - sg * sw, 7, 0, 6.3); c.fill_preserve(); c.stroke()
    c.set_source_rgb(*cc); rr(c, -36, -14, 36, 18, 15); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(3); c.stroke()      # shoulders
    c.set_source_rgb(*hcol); c.arc(0, 0, 17, 0, 6.3); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(2.5); c.stroke()     # head
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(3); c.move_to(-2, -14); c.line_to(2, 12); c.stroke()                              # hair parting
    c.restore()
def on_switch(c, x, y, t, t0):
    k = ease((t - t0) / .3)
    if k <= 0 or t > 10.15: return
    wig = .18 * math.sin((t - t0) * 30) * win(t, t0 + .3, t0 + .9, .15)            # tries to flip, can't
    c.save(); c.translate(x, y); c.scale(k, k)
    rr(c, -170, -84, 170, 84, 84); c.set_source_rgb(*H_("#3f8f5a")); c.fill_preserve(); c.set_source_rgba(.12, .1, .15, 1); c.set_line_width(8); c.stroke()
    kx = 86 - 60 * max(0, wig) * 3
    c.set_source_rgb(.97, .96, .93); c.arc(kx, 0, 66, 0, 6.3); c.fill_preserve(); c.set_source_rgba(.12, .1, .15, 1); c.set_line_width(6); c.stroke()
    text(c, "ON", -70, 22, 64, (1, 1, 1))
    A = Art(c, 5, OLC); A.poly([(150, 40), (210, 40), (210, 92), (150, 92)], H_("#c9a23a"), smooth=False)
    c.set_source_rgba(.12, .1, .15, 1); c.set_line_width(9); c.new_path(); c.arc(180, 40, 22, math.pi, 0); c.stroke()
    c.restore()

def bedroom(c, t):
    room(c, BED0 - 200, WALLX, "#d8c6ad", "#c3ab8c", "#7a5a43")
    glow(c, 340, 1100, 520, "#ffe3b0", .45)
    P.window(c, 340, 1110, 1.25, "day", "#6d7f8f")
    pass
    c.save(); c.translate(1280, 0); c.scale(-1, 1); P.bed(c, 640, FY + 20, 2.0, "#5a6b7d", "#ece6da", "#8a9aa6", "#6a4a36", made=False); c.restore()

def lying_hero(c, t, exp):
    """You in bed: head on the pillow (left), blanket up to the chest."""
    c.save(); c.translate(1280, 0); c.scale(-1, 1)                                  # mirrored: head on the right, by the wall
    c.save(); c.translate(1000, FY - 340); c.rotate(-math.pi / 2 + .06)
    person(c, "man", HERO, 0, 0, .78, exp, "front", None); c.restore()
    A = Art(c, 6, OLC); b = 4 * math.sin(t * 1.6)
    A.shape(lambda q: (q.move_to(500, FY - 418 - b), q.curve_to(740, FY - 452 - b, 980, FY - 436, 1120, FY - 400), q.line_to(1140, FY - 110), q.line_to(490, FY - 110), q.close_path()), H_("#8a9aa6"))
    A.shape(lambda q: (q.move_to(500, FY - 418 - b), q.line_to(590, FY - 426 - b), q.line_to(590, FY - 110), q.line_to(490, FY - 110), q.close_path()), H_("#ece6da"))
    c.restore()

def hall(c, t):
    room(c, WALLX, HALL1 + 40, "#cfc0a6", "#b9a586", "#6e5a48")
    P.door(c, 2330, FY, 2.0, "#4a5a6a", "open" if 27.6 < t < 28.6 else "closed")
    A = Art(c, 6, OLC)
    A.poly([(1700, 900), (2010, 900), (2010, 920), (1700, 920)], H_("#5a4636"), smooth=False)                      # coat hooks
    for i, col in enumerate(("#4a5a4a", "#7a5a4a", "#3f4a5a")):
        hx = 1750 + i * 110; A.shape(lambda q, hx=hx: (q.move_to(hx - 40, 930), q.line_to(hx + 40, 930), q.line_to(hx + 56, 1180), q.line_to(hx - 56, 1180), q.close_path()), H_(col))
    A.poly([(1830, 1560), (2060, 1560), (2060, 1580), (1830, 1580)], H_("#6a4a36"), smooth=False); A.poly([(1850, 1580), (1870, 1580), (1870, FY), (1850, FY)], H_("#6a4a36"), smooth=False)
    A.poly([(2020, 1580), (2040, 1580), (2040, FY), (2020, FY)], H_("#6a4a36"), smooth=False)
    P.picture(c, 1945, 1260, .9, "landscape", "#5a4636"); P.plant(c, 1480, FY, .9, "#7a5a4a")

def shout(c, x, y, t):
    """Shout lines from a mouth, pointing left (toward the wall)."""
    for j, a in enumerate((-22, 0, 22)):
        p = ((t * 2.2) + j * .15) % 1; r0 = 30 + 40 * p; ca, sa = math.cos(math.radians(180 + a)), math.sin(math.radians(180 + a))
        c.set_source_rgba(.17, .14, .19, .9 * (1 - p * .5)); c.set_line_width(7); c.set_line_cap(1); c.new_path()
        c.move_to(x + r0 * ca, y + r0 * sa); c.line_to(x + (r0 + 46) * ca, y + (r0 + 46) * sa); c.stroke()
def wall_slab(c):
    A = Art(c, 6, OLC); A.poly([(WALLX - 34, -600), (WALLX + 34, -600), (WALLX + 34, FY + 30), (WALLX - 34, FY + 30)], H_("#e9e1d3"), smooth=False)

def classroom(c, t):
    room(c, CL0 - 300, CL1 + 40, "#d3d7d0", "#bfc4bc", "#6f6a62")
    A = Art(c, 6, OLC)
    A.poly([(5790, 850), (6240, 850), (6240, 1340), (5790, 1340)], H_("#f4f4f0"), smooth=False); A.poly([(5770, 1340), (6260, 1340), (6260, 1366), (5770, 1366)], H_("#9aa0a6"), smooth=False)
    text(c, "MINDS WANDER", 6015, 940, 50, H_("#2a3a6a"))
    k = ease((t - 40.0) / .8); cx, cy, R = 5905, 1135, 100
    c.set_source_rgb(*H_("#dfe3e8")); c.arc(cx, cy, R, 0, 6.3); c.fill()
    if k > 0: c.set_source_rgb(*H_("#d0803a")); c.move_to(cx, cy); c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * .469 * k); c.close_path(); c.fill()
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.arc(cx, cy, R, 0, 6.3); c.stroke()
    if k > 0: text(c, "%d%%" % round(46.9 * k), 6120, 1160, 80, H_("#c0602a"))
    text(c, "OF WAKING HOURS", 6015, 1295, 46, H_("#2a3a6a"))
    P.wall_clock(c, 6200, 740, 1.0, 10, 40)

def class_desk(c):
    A = Art(c, 6, OLC); A.poly([(5440, DESKY - 22), (5830, DESKY - 22), (5830, DESKY), (5440, DESKY)], H_("#9a7a5a"), smooth=False)
    A.poly([(5460, DESKY), (5810, DESKY), (5810, 2140), (5460, 2140)], H_("#7a5e44"), smooth=False)
    for px, col in ((5740, "#e8e2d4"),): A.poly([(px - 60, DESKY - 30), (px + 60, DESKY - 30), (px + 66, DESKY - 22), (px - 66, DESKY - 22)], H_(col), smooth=False)

def shop(c, t):
    room(c, SH0 - 40, SH1 + 40, "#dcd3c2", "#c9bda8", "#6a6258")
    A = Art(c, 6, OLC); rnd = __import__("random").Random(9); cols = ["#9a5a4a", "#c9a23a", "#4f6b7a", "#5f7d62", "#8a6a8a", "#b0703a"]
    for x0 in (6780, 7130):
        A.poly([(x0, 800), (x0 + 320, 800), (x0 + 320, 1480), (x0, 1480)], H_("#b8ab94"), smooth=False)
        for sh in range(4):
            y = 920 + sh * 170; A.poly([(x0, y), (x0 + 320, y), (x0 + 320, y + 14), (x0, y + 14)], H_("#8a7d68"), smooth=False); xx = x0 + 12
            while xx < x0 + 300:
                bw = rnd.uniform(40, 62); bh = rnd.uniform(70, 120); A.poly([(xx, y - bh), (xx + bw, y - bh), (xx + bw, y), (xx, y)], H_(rnd.choice(cols)), smooth=False); xx += bw + 6
    A.poly([(7560, 880), (8360, 880), (8360, 1480), (7560, 1480)], H_("#c8d4d6"), smooth=False)                    # shop window
    c.set_source_rgba(1, 1, 1, .2); c.move_to(7620, 1460); c.line_to(7800, 900); c.line_to(7880, 900); c.line_to(7700, 1460); c.fill()
    text(c, "OPEN", 7760, 1000, 52, H_("#3f8f5a"))

def counter(c, t):
    A = Art(c, 6, OLC); A.poly([(6830, DESKY - 24), (7420, DESKY - 24), (7420, DESKY), (6830, DESKY)], H_("#b8b0a2"), smooth=False)
    A.poly([(6850, DESKY), (7400, DESKY), (7400, 1880), (6850, 1880)], H_("#5a6a72"), smooth=False)
    # card machine
    mx, my = 7330, 1560; c.save(); c.translate(mx, my); c.rotate(-.06)
    A.poly([(-56, -110), (56, -110), (56, 70), (-56, 70)], H_("#2a2c32"), smooth=False); A.poly([(-42, -96), (42, -96), (42, -40), (-42, -40)], H_("#9fc6b0"), smooth=False)
    n = sum(1 for d in PIN_T if t >= d); text(c, "*" * n if n else "PIN", 0, -58, 26, H_("#1d2a22"))
    for r_ in range(4):
        for k in range(3):
            kx, ky = -30 + k * 30, -22 + r_ * 22; lit = any(abs(t - d) < .12 for d, kk in zip(PIN_T, PIN_K) if kk == (r_, k))
            c.set_source_rgb(*(H_("#ffcf6a") if lit else (.8, .8, .82))); rr(c, kx - 11, ky - 8, kx + 11, ky + 8, 4); c.fill()
    c.restore()
    if 46.6 < t < 48.6:                                                             # your finger pressing the keys
        d = [x for x in PIN_T if x <= t]; kk = PIN_K[len(d) - 1] if d else (0, 0); fx, fy = mx - 30 + kk[1] * 30, my - 22 + kk[0] * 22
        press = 1 - min(1, abs(t - (d[-1] if d else 0)) / .15) if d else 0
        sk = HERO["skin"]; A2 = Art(c, 4, OLC); py = -6 * press
        A2.shape(lambda q: (q.move_to(fx + 70, fy + 150), q.curve_to(fx + 150, fy + 110, fx + 230, fy + 150, fx + 250, fy + 280), q.line_to(fx + 100, fy + 300), q.close_path()), HERO["top"])   # sleeve
        A2.ell(fx + 62, fy + 92 + py, 46, 40, sk)                                                    # palm / back of the hand
        for j in range(3): A2.ell(fx + 40 + j * 22, fy + 122 + py + j * 4, 13, 11, sk)               # curled fingers
        A2.ell(fx + 22, fy + 104 + py, 11, 18, sk)                                                    # thumb
        A2.limb([(fx + 44, fy + 64 + py), (fx + 20, fy + 30 + py), (fx + 4, fy + 6 + py)], 17, sk)  # index finger on the key
        c.set_source_rgba(1, .92, .86, .9); c.save(); c.translate(fx + 8, fy + 12 + py); c.rotate(-.9); c.scale(1, .6); c.arc(0, 0, 6, 0, 6.3); c.restore(); c.fill()
PIN_T = [46.85, 47.25, 47.65, 48.05]; PIN_K = [(1, 0), (2, 0), (0, 0), (2, 2)]; PIN_D = ["4", "7", "1", "9"]

def park(c, t):
    sky(c, PK0 - 40, PK1 + 40, -800, FY, "#a7c4d6", "#e6eadf")
    c.set_source_rgb(*H_("#8aa37a")); c.move_to(PK0 - 40, 1500); c.curve_to(8800, 1380, 9300, 1470, PK1 + 40, 1400); c.line_to(PK1 + 40, FY + 40); c.line_to(PK0 - 40, FY + 40); c.fill()
    for tx, s_ in ((8560, 2.4), (9720, 2.8), (9300, 1.7)): P.tree(c, tx, FY - 60, s_, "round", "#5d7f55")
    c.set_source_rgb(*H_("#7d9a6c")); c.rectangle(PK0 - 40, FY, PK1 - PK0 + 80, 600); c.fill()
    c.set_source_rgb(*H_("#d6ccb6")); c.rectangle(PK0 - 40, FY + 60, PK1 - PK0 + 80, 150); c.fill()
    P.bench(c, 9350, FY + 40, 2.2, "#6a4a36")

def lab(c, t):
    room(c, LB0 - 40, LB1 + 40, "#d4cfbc", "#bdb6a0", "#6e675a")
    A = Art(c, 6, OLC)
    A.poly([(10080, 760), (10330, 760), (10330, 980), (10080, 980)], H_("#e9e5d8"), smooth=False)
    text(c, "DON'T THINK", 10205, 840, 46, H_("#3a3a4a")); text(c, "OF A WHITE", 10205, 900, 46, H_("#3a3a4a")); text(c, "BEAR", 10205, 958, 50, H_("#3a3a4a"))
    A.poly([(10820, 1300), (11120, 1300), (11120, 1600), (10820, 1600)], H_("#9a9484"), smooth=False)          # old tape recorder on a shelf
    A.ell(10900, 1420, 50, 50, H_("#3a3a40")); A.ell(11040, 1420, 50, 50, H_("#3a3a40"))
    P.wall_clock(c, 10205, 690, .9, 2, 10)

LDESK = 1480
def lab_desk(c, t):
    A = Art(c, 6, OLC); A.poly([(10180, LDESK - 22), (10700, LDESK - 22), (10700, LDESK), (10180, LDESK)], H_("#8a7a5e"), smooth=False)
    A.poly([(10200, LDESK), (10680, LDESK), (10680, 2000), (10200, 2000)], H_("#6e5e46"), smooth=False)
    ring = any(0 <= t - d < .25 for d in BELL_T); y = LDESK - 22 - (6 if ring else 0)
    A.shape(lambda q: (q.move_to(10560, y - 70), q.curve_to(10520, y - 70, 10510, y - 10, 10500, y), q.line_to(10620, y), q.curve_to(10610, y - 10, 10600, y - 70, 10560, y - 70), q.close_path()), H_("#c9a23a"))
    A.ell(10560, y - 76, 12, 8, H_("#8a6a2a"))
    if ring:
        for a in (-1, 1): c.set_source_rgba(.95, .8, .3, .9); c.set_line_width(7); c.new_path(); c.arc(10560, y - 40, 80, math.radians(-90 + a * 40 - 15), math.radians(-90 + a * 40 + 15)); c.stroke()
    # his hand, coming down on the bell each time
    press = max([1 - min(1, abs(t - d) / .18) for d in BELL_T] + [0]); hy_ = LDESK - 120 + 40 * press
    sk = SUBJ["skin"]; A2 = Art(c, 5, OLC)
    A2.limb([(10470, LDESK - 30), (10520, hy_ + 20)], 34, SUBJ["top"]); A2.ell(10552, hy_ + 6, 30, 22, sk)
BELL_T = [58.15, 58.85, 59.5, 60.15, 60.8]

def world(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    if v.y < 300 and t < 8.9: map_view(c, t)
    if v.y > -1200:
        if hi > BED0 - 200 and lo < WALLX: bedroom(c, t)
        if hi > WALLX and lo < HALL1 + 40: hall(c, t)
        if hi > ST0 and lo < ST1: street(c, t, max(ST0, lo - 100), min(ST1, hi + 100), evening=63.6 < t < 71.6)
        if hi > CL0 and lo < CL1: classroom(c, t)
        if hi > SH0 and lo < SH1: shop(c, t)
        if hi > PK0 and lo < PK1: park(c, t)
        if hi > LB0 and lo < LB1: lab(c, t)
        if lo < HALL1 + 80 and hi > HALL1 - 80:
            A = Art(c, 6, OLC); A.poly([(HALL1 - 10, -600), (HALL1 + 60, -600), (HALL1 + 60, FY + 40), (HALL1 - 10, FY + 40)], H_("#d9cfbf"), smooth=False)

# ------------------------------------------------ people
LIGHTS = [(0, None), (11.4, dict(x=200, shade=.22, rim=(1, .86, .6), rim_a=.4, rim_w=4)), (23.2, dict(x=1300, shade=.2, rim=(1, .86, .6), rim_a=.35, rim_w=4)),
          (28.4, dict(x=6000, shade=.2, rim=(1, .9, .7), rim_a=.38, rim_w=4)), (35.8, dict(x=6500, shade=.2, rim=(.95, .95, 1), rim_a=.3, rim_w=4)),
          (44.9, dict(x=8200, shade=.2, rim=(1, .92, .75), rim_a=.35, rim_w=4)), (50.7, dict(x=10000, shade=.2, rim=(1, .9, .7), rim_a=.38, rim_w=4)),
          (56.0, dict(x=9900, shade=.22, rim=(1, .88, .7), rim_a=.3, rim_w=4)), (61.5, dict(x=10000, shade=.2, rim=(1, .9, .7), rim_a=.38, rim_w=4)),
          (63.7, dict(x=5300, shade=.24, rim=(1, .72, .45), rim_a=.5, rim_w=5)), (71.5, None)]
def street_light_(t):
    L = [l for a, l in LIGHTS if a <= t][-1]
    return L if L else dict(x=6000, shade=.2, rim=(1, .9, .7), rim_a=.38, rim_w=4)

CROWD = [  # (kind, st, x, fy, sc, face_when_staring, seed)
    ("mom", S1, 2900, 1930, .95, "right", 1), ("man", S2, 3075, 1800, .82, "right", 2), ("man", S3, 3525, 1800, .82, "left", 3), ("mom", S4, 3700, 1930, .95, "left", 4)]
WALKERS = [("man", W1, 2560, 1845, .85, 1), ("woman", W2, 4040, 1845, .85, -1)]
def stare_k(t):      # 1 = everyone in the circle turned to you
    if t < 63.78: return 1.0
    if t < 73.0: return 0.0
    return 1.0
def street_people(c, t, twist):
    """Hook / twist / loop crowd round you on the street."""
    if 63.78 <= t < 73.0:                                                          # everyone has their own circle
        for i, (kind, st, x, fy, sc, fdir, seed) in enumerate(CROWD):
            floor_circle(c, x, fy - 8, 240 * sc, 54 * sc, t + i * .4, 1.6 * ease((t - 63.9 - i * .25) / .5), TWC[i], core=True)
    floor_circle(c, HX, HFY - 20, 600, 124, t, 1.6, AMBER, core=True)
    for i, (kind, st, x, fy, sc, fdir, seed) in enumerate(CROWD):
        if 8.6 < t < 11.7 and i in (0, 3): continue                               # close-up: only the two behind you
        turn_at = 73.0 + i * .12
        staring = (t < 63.78) or (t >= turn_at)
        if staring:
            exp = ["shocked", "unsure", "shocked", "unsure"][i]; pose = [POSE["CHEEKS"], POSE["STIFF"], POSE["IDLE"], POSE["POCKET"]][i]
            act(c, kind, st, x, fy, sc, t, exp, pose, seed, face=fdir, look_at=(HX, 1200))
        else:
            if t < 66.0: exp, pose = "idle", POSE["IDLE"]
            elif t < 68.9: exp, pose = "happy", [POSE["POCKET"], POSE["IDLE"], POSE["CROSS_LOW"], POSE["IDLE"]][i]
            elif t < 71.4: exp, pose = "happy", [POSE["IDLE"], POSE["POCKET"], POSE["IDLE"], POSE["CROSS_LOW"]][i]
            else: exp, pose = "idle", POSE["IDLE"]
            act(c, kind, st, x, fy, sc, t, exp, pose, seed, face=fdir if t > 66.0 else None)
            hx, hy = head_top(kind, x, fy, sc)
            rings(c, hx, hy, t, 64.2 + i * .3, TWC[i], k=ease((t - 64.2 - i * .3) / .4) * .7, r0=40, grow=100, w=8)
            if 68.9 < t < 72.3:
                fn = [lambda q: burger(q, .75), lambda q: text(q, "D...?", 0, 20, 54, H_("#2a3a6a")), lambda q: burger(q, .75), lambda q: secret(q, .75)][i]
                card(c, hx, hy - 140, cl((t - 69.0 - i * .2) / .3) * (1 - cl((t - 72.0) / .3)), 150, 112, fn)
    if t < 3.37 or t >= 73.2: exp, pose = "scared", POSE["STIFF"]
    elif 8.6 < t < 11.7: exp, pose = ("unsure", POSE["STIFF"]) if t < 9.96 else ("scared", POSE["IDLE"])
    elif t < 66.0: exp, pose = "unsure", POSE["IDLE"]
    elif t < 68.9: exp, pose = "happy", POSE["HEART"]
    elif t < 71.4: exp, pose = "happy", POSE["IDLE"]
    else: exp, pose = "idle", POSE["IDLE"]
    act(c, "man", HERO, HX, HFY, 1.0, t, exp, pose, 0)
    hx, hy = head_top("man", HX, HFY, 1.0); rings(c, hx, hy, t, 0, AMBER, k=1.0, r0=50, grow=150)
    hk = 1.0 if t < 3.37 else (cl((t - 73.05) / .25) if t > 73.0 else 0)
    if hk > 0: card(c, hx, hy - 190, hk, 430, 150, lambda q: (text(q, "wait... can they", 0, -12, 48, H_("#2a2230")), text(q, "hear this?", 0, 46, 48, H_("#2a2230"))), bg=(1, .88, .45))

def people(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    acting.LIGHT = street_light_(t)
    if v.y < 300 and not (8.6 < t < 11.7): acting.LIGHT = None; return
    if hi > BED0 and lo < HALL1 + 40 and 11.3 < t < 28.6:
        # bedroom: you in bed
        if t < 23.3:
            ex = "sleep" if not (19.55 < t < 20.3) else "tired"
            lying_hero(c, t, ex)
            if t > 15.0: rings(c, 950, FY - 382, t, 15.0, AMBER, k=ease((t - 15.0) / .4), r0=30, grow=170 if t > 20.6 else 110, ang=-8)
            if t > 21.2: card(c, 800, FY - 690, cl((t - 21.2) / .25), 230, 140, closed_eyes, bg=(1, .88, .45))
        wall_slab(c)
        # mom in the hall
        if t < 23.3:
            mpose = POSE["STIFF"] if t < 18.7 else (POSE["IDLE"] if t < 20.6 else POSE["HIPS"]); mexp = "shocked" if t < 18.7 else ("idle" if t < 20.6 else "smug")
            act(c, "mom", MOM, 1460, 1900, 1.0, t, mexp, mpose, 5, face="left", jump=(17.3, 22) if t < 18.2 else ((19.0, 14) if t < 19.8 else None))
            if 17.25 < t < 18.75: shout(c, 1460 - 95, 1900 - 690, t)
        else:
            act(c, "mom", MOM, 1850, 1880, .98, t, "smug" if t < 26.6 else "angry", POSE["POINT_R"] if t < 25.0 else POSE["HIPS"], 5, face="right")
            if t < 27.6:
                act(c, "man", HERO, 2200, 1930, 1.0, t, "unsure" if t < 26.6 else "scared", (POSE["IDLE"] if t < 25.0 else POSE["POCKET"]) if t < 26.6 else POSE["STIFF"], 6, face="left" if t < 26.6 else None)
                hx, hy = head_top("man", 2200, 1930, 1.0); rings(c, hx, hy, t, 23.3, AMBER, k=1, r0=40, grow=120)
            else:
                u = cl((t - 27.6) / .9); x = 2200 + 180 * u; SD.draw(c, "man", HERO, x, (t - 27.6) * 1.2, "walk", "unsure", 1930)
    if hi > ST0 and lo < ST1:
        if t < 3.4 or 8.6 < t < 11.7 or t >= 63.6: street_people(c, t, t >= 63.6)
        elif 28.3 < t < 36.2:                                                          # bus stop
            bus_stop(c, BUSX)
            u = ease((t - 28.4) / 1.2); dx = DANX + 160 * (1 - u)
            dexp = "happy" if t < 32.3 else ("unsure" if t < 34.3 else "angry"); dpose = POSE["WAVE_BIG_R"] if t < 31.0 else (POSE["IDLE"] if t < 34.3 else POSE["HIPS"])
            act(c, "man", DAN, dx, 1900, .98, t, dexp, dpose, 7, face="left")
            hexp = "happy" if t < 30.0 else ("unsure" if t < 34.3 else "scared"); hpose = POSE["IDLE"] if t < 29.6 else (POSE["STIFF"] if t < 32.4 else (POSE["IDLE"] if t < 34.3 else POSE["STIFF"]))
            act(c, "man", HERO, 4500, 1930, 1.0, t, hexp, hpose, 8, face="right")
            hx, hy = head_top("man", 4500, 1930, 1.0)
            if t > 30.9: rings(c, hx, hy, t, 30.9, AMBER, k=ease((t - 30.9) / .4), r0=40, grow=120)
            if t > 32.95:
                gs = [g for g, t0 in (("Dan?", 33.05), ("Dave?", 33.68), ("D...?", 34.36)) if t >= t0]
                card(c, hx + 235, hy - 120, cl((t - 32.95) / .25), 220, 180, lambda q, gs=gs: [text(q, g, 0, -46 + 50 * j, 46, H_("#c0602a") if j == 2 else H_("#2a2230")) for j, g in enumerate(gs)], bg=(1, .88, .45))
    if hi > CL0 and lo < CL1 and 35.6 < t < 45.3:
        tpose = POSE["IDLE"] if t < 42.2 else POSE["HIPS"]; texp = "happy" if t < 38.0 else ("idle" if t < 40.2 else ("happy" if t < 42.2 else "smug"))
        act(c, "mom", TEACH, 6330, 1880, .98, t, texp, tpose, 9, face="left")
        nod = 6 * max(0, math.sin((t - 36) * 5)) if 37.3 < t < 42.2 else 0
        act(c, "man", HERO, 5640, 2070 + nod + 45 * ease((t - 42.4) / 2.0), 1.0, t, "idle" if t < 42.4 else "scared", POSE["IDLE"] if t < 42.4 else POSE["STIFF"], 11, face="right" if t < 42.4 else None)
        class_desk(c)
        hx, hy = head_top("man", 5640, 2070, 1.0)
        if t > 37.3: rings(c, hx, hy, t, 37.3, AMBER, k=ease((t - 37.3) / .4), r0=40, grow=110)
        card(c, hx + 10, hy - 200, max(cl((t - 37.6) / .3) * (1 - cl((t - 39.2) / .25)), cl((t - 42.35) / .3) * (1 - cl((t - 44.4) / .25))), 210, 150, lambda q: burger(q, 1.1))
    if hi > SH0 and lo < SH1 and 44.8 < t < 51.1:
        cexp = "happy" if t < 48.7 else "shocked"
        act(c, "man", CASH, 7000, 1880, .98, t, cexp, POSE["IDLE"], 12, face="right")
        counter(c, t)
        q_exp = "idle" if t < 48.7 else "smug"
        act(c, "mom", Q1, 7830, 1880, .93, t, q_exp if t < 48.7 else "shocked", POSE["IDLE"] if t < 48.7 else POSE["CHEEKS"], 13, face="left")
        act(c, "man", Q2, 8080, 1860, .9, t, q_exp if t < 48.7 else "shocked", POSE["IDLE"] if t < 48.7 else POSE["STIFF"], 14, face="left")
        act(c, "man", Q3, 8250, 1845, .88, t, "idle" if t < 48.9 else "smug", POSE["IDLE"] if t < 48.9 else POSE["POCKET"], 15, face="left")
        act(c, "man", HERO, 7640, 1930, 1.0, t, "idle" if t < 48.7 else "scared", POSE["IDLE"] if t < 48.7 else POSE["CROSS_LOW"], 16, face="left")
        hx, hy = head_top("man", 7640, 1930, 1.0); rings(c, hx, hy, t, 45.2, AMBER, k=1, r0=40, grow=120)
        if t > 48.72: card(c, hx, hy - 200, cl((t - 48.8) / .25), 300, 120, lambda q: text(q, "PIN: 4719", 0, 20, 58, H_("#2a2230")), bg=(1, .88, .45))
    if hi > PK0 and lo < PK1 and (50.6 < t < 56.4 or 61.3 < t < 64.0):
        knows = t > 61.59
        if knows: act(c, "mom", PW, 9330, 1890, .95, t, "shocked" if knows else "idle", POSE["CHEEKS"] if knows else POSE["IDLE"], 17, face="left" if knows else None)
        if knows: act(c, "man", PM, 9520, 1860, .9, t, "shocked" if knows else "happy", POSE["IDLE"], 18, face="left" if knows else "right")
        if knows: act(c, "man", PJ, 8700, 1870, .92, t, "unsure", POSE["HIPS"], 19, face="right")
        hexp = "unsure" if t < 53.3 else "scared"; hpose = POSE["IDLE"] if t < 53.3 else (POSE["CROSS_LOW"] if t < 55.0 else POSE["STIFF"])
        act(c, "man", HERO, 9000, 1930, 1.0, t, hexp, hpose, 20, face=("left" if 51.6 < t < 53.3 else None))
        hx, hy = head_top("man", 9000, 1930, 1.0)
        rings(c, hx, hy, t, 50.9, "#ff9a6a" if t > 55.0 else AMBER, k=1, r0=40, grow=130, rate=1.0 if t < 55 else .5)
        card(c, hx + 6, hy - 210, cl((t - 51.4) / .3), 230, 150, lambda q: secret(q, 1.0))
    if hi > LB0 and lo < LB1 and 55.9 < t < 61.8:
        act(c, "man", SCI, 10770, 1880, .98, t, "smug" if 58.1 < t < 60.2 else "idle", POSE["IDLE"], 21, face="left")
        A = Art(c, 5, OLC); A.poly([(10670, 1330), (10750, 1330), (10750, 1440), (10670, 1440)], H_("#c9b48a"), smooth=False)   # clipboard
        for i in range(sum(1 for d in BELL_T if t >= d)): c.set_source_rgb(.15, .15, .2); c.rectangle(10682 + i * 12, 1360, 5, 50); c.fill()
        act(c, "man", SUBJ, 10400, 1900, .96, t, "unsure" if t < 58.1 else "scared", POSE["IDLE"], 22)
        lab_desk(c, t)
        hx, hy = head_top("man", 10400, 1900, .96)
        for j, d in enumerate(BELL_T):                                                 # a white bear pops into his head each time
            k = cl((t - d) / .2) * (1 - cl((t - d - .55) / .2))
            if k > 0: card(c, hx + 160, hy - 200, k, 330, 200, lambda q, j=j: (bear(q, 1.45), text(q, "x%d" % (j + 1), 118, -54, 60, H_("#2a3a6a"))), bg=(.74, .86, .94))

def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)

# ------------------------------------------------ UI (screen space)
def timer_txt(t):
    base = [(8.87, 24 * 3600), (11.6, 24 * 3600), (17.0, 24 * 3600 - 74), (23.29, 24 * 3600 - 1200), (28.5, 22 * 3600 + 2440), (35.9, 20 * 3600 + 1000),
            (45.0, 19 * 3600 + 130), (50.8, 17 * 3600 + 2700), (61.5, 17 * 3600 + 2610), (63.7, 9 * 3600 + 720)]
    t0, s0 = [b for b in base if b[0] <= t][-1]; s = max(0, int(s0 - max(0, t - max(t0, 11.67))))
    return "%02d:%02d:%02d" % (s // 3600, s // 60 % 60, s % 60)
def stopwatch(c, x, y, r):
    c.set_source_rgb(.97, .96, .93); c.set_line_width(5); c.new_path(); c.arc(x, y, r, 0, 6.3); c.stroke(); c.rectangle(x - 6, y - r - 12, 12, 10); c.fill()
    c.move_to(x, y); c.line_to(x + r * .5, y - r * .5); c.stroke()
def timer(c, t):
    if t < 9.96 or 56.1 <= t < 61.59 or t >= 71.58: return
    u = ease((t - 10.8) / .5); x = 540 + (215 - 540) * u; y = 470 + (300 - 470) * u; s = 1.7 + (1 - 1.7) * u
    k = back(min(1, (t - 9.96) / .35))
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    rr(c, -175, -46, 175, 46, 46); c.set_source_rgba(.04, .06, .15, .9); c.fill()
    stopwatch(c, -128, 4, 22); c.select_font_face("Poppins", 0, 1); c.set_font_size(54); txt = timer_txt(t); e = c.text_extents("00:00:00")
    c.set_source_rgb(*H_("#ffcf6a")); c.move_to(-96, 20); c.show_text(txt); c.restore()
def labels(c, t):
    """Key words only (rule 59: x<930, y<1480)."""
    if 3.7 < t < 8.6: tag(c, 540, 1100, "YOU", cl((t - 3.8) / .3), 50, AMBER)
    if 5.9 < t < 8.6: tag(c, 760, 760, "10 STEPS", cl((t - 6.3) / .3), 56, AMBER)
    if 8.87 < t < 10.6:
        c.save(); c.translate(250, 640); c.scale(.85, .85); on_switch(c, 0, 0, t, 8.95); c.restore()
    if 11.9 < t < 15.0: tag(c, 600, 420, "6,000+ THOUGHTS A DAY", cl((t - 12.2) / .3), 56, "#ffffff")
    if 15.1 < t < 17.0: tag(c, 600, 420, "THOUGHT #1", cl((t - 15.2) / .3), 64, AMBER)
    if 23.6 < t < 28.5: tag(c, 540, 470, "MOST PEOPLE: 1-2 LIES A DAY", cl((t - 24.0) / .3), 52, "#ffffff")
    if 26.62 < t < 28.5: stamp(c, 300, 600, "ALL CAUGHT", t - 26.62)
    if 46.9 < t < 48.7:
        n = sum(1 for d in PIN_T if t >= d); txt = "PIN: " + " ".join(PIN_D[i] if i < n else "_" for i in range(4))
        card(c, 470, 470, cl((t - 46.9) / .25), 520, 150, lambda q: text(q, txt, 0, 26, 76, H_("#2a2230")), bg=(1, .88, .45))
    if 56.13 < t < 61.59: tag(c, 540, 200, "1987 STUDY", cl((t - 56.3) / .3), 56, "#ffffff")
def stamp(c, x, y, txt, u):
    k = ease(u / .18); s = (1.8 - .8 * k) * .8
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(-.12); c.scale(s, s); c.select_font_face("Poppins", 0, 1); c.set_font_size(84); e = c.text_extents(txt)
    rr(c, -e[2] / 2 - 30, -70, e[2] / 2 + 30, 34, 14); c.set_source_rgba(.97, .94, .88, .95 * k); c.fill_preserve(); c.set_source_rgba(.75, .16, .14, .92 * k); c.set_line_width(12); c.stroke()
    c.set_source_rgba(.75, .16, .14, k); c.move_to(-e[2] / 2 - e[0], 6); c.show_text(txt); c.restore()
def U_world(c, lt): labels(c, lt); timer(c, lt)

def title(c):
    rr(c, 30, 210, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, "EVERYONE NEAR YOU", 540, 322, 72, "#ffffff", 12); outline_text(c, "HEARS YOUR THOUGHTS", 540, 430, 76, AMBER, 14)

# ------------------------------------------------ captions
PHRASES = ["Whatever you just thought...", "everyone near you", "heard it.", "For the next", "twenty-four hours,", "anyone within", "ten steps of you", "can hear", "every thought you have.",
           "No off switch.", "So let's see", "how long you last.", "Scientists think", "you have over", "six thousand", "thoughts a day.", "And the first one", "gets you in trouble.",
           "Your mom shouts,", "\"Are you up?\"", "You yell back,", "\"Yeah!\"", "And she hears,", "\"I haven't even", "opened my eyes.\"", "Studies found", "most people tell", "one or two", "lies a day.",
           "Today, all of them", "get caught.", "Someone waves at you,", "and you've completely", "forgotten their name.", "They hear you guessing.", "\"Dan?", "Dave?", "It's definitely a D.\"",
           "In class", "or at work,", "you nod along", "while thinking about food.", "Our minds wander", "almost half the time", "we're awake.", "Now the person talking", "knows exactly which half.",
           "Then you pay", "for something.", "You can't type", "your PIN", "without thinking it.", "Now the whole queue", "behind you knows it.", "And that one secret", "you've never told anyone?",
           "You tell yourself,", "don't think about it.", "Bad idea.", "In one famous study,", "people told", "not to think", "of a white bear", "thought of it", "more than", "once a minute.",
           "By lunch,", "everyone around you knows.", "But here's", "the strange part.", "After a day", "inside your head,", "most people", "wouldn't think you're weird.", "They'd realise", "they think", "the exact same things.",
           "So be careful", "what you think next.", "Because..."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def cap_y(t):
    if 23.6 < t < 28.5 or 46.6 < t < 48.7: return 1360
    return 1360
def caption(c, t):
    c.save(); c.translate(-40, 0); r = karaoke(c, t, WORDS, CAP, END, y=cap_y(t), maxw=740); c.restore(); return r

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))

_VIG = {}
def cinematic(img, warm=0.0):
    """Muted filmic grade on BGRA: a little less saturation, cool shadows / warm highlights, soft vignette."""
    bgr = img[:, :, :3]; hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = (hsv[:, :, 1] * .88).astype(np.uint8); bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    x = np.arange(256, dtype=np.float32) / 255; lum = x * 255
    L = [np.clip(lum + 9 * (1 - x) - (5 + 8 * warm) * x, 0, 255), np.clip(lum + 2 * (1 - x) + 2 * warm * x, 0, 255), np.clip(lum - 3 * (1 - x) + (7 + 10 * warm) * x, 0, 255)]
    for ch in range(3): bgr[:, :, ch] = cv2.LUT(bgr[:, :, ch], L[ch].astype(np.uint8))
    h, w = bgr.shape[:2]
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
        _VIG[(h, w)] = cv2.resize(np.clip(1 - .34 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1), (w, h)).astype(np.float32)[:, :, None]
    out = img.copy(); out[:, :, :3] = (bgr.astype(np.float32) * _VIG[(h, w)]).astype(np.uint8); return out

def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
        if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
    img = cinematic(np.ascontiguousarray(img), .6 if 63.78 <= t < 71.58 else 0.0)
    if 56.13 <= t < 61.59:                                                       # 1987 study: sepia + white frame
        g_ = cv2.cvtColor(img[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
        sep = np.dstack([g_ * .78, g_ * .93, np.minimum(255, g_ * 1.1 + 12)]).clip(0, 255).astype(np.uint8)
        img = img.copy(); img[:, :, :3] = cv2.addWeighted(img[:, :, :3], .45, sep, .55, 0)
    if t < END - .35:
        for T in (26.62, 48.72, 61.59): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if 56.13 <= t < 61.59: c.set_source_rgba(1, 1, 1, .9); c.set_line_width(28); rr(c, 22, 22, 1058, 1898, 46); c.stroke()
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/sp.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "thoughts", "/home/claude/thoughts_v.mp4", only)
