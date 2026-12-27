"""Tomorrow, you wake up in the body of the last person you texted (owner-approved script, 27 Dec 2026).
LEARNINGS rule 74: NO HARD CUTS. One camera through one world laid side by side:
NIGHT BEDROOM | BATHROOM (mirror hook) | KITCHEN | TOWN | OFFICE | TOWN | SCHOOL CLASS.
Place changes = flights over the town, zoom-throughs (phone avatar, phone grid) and a "???" wipe.
python3 bodyswap.py sheet t.. | board | render [ONLY=a,b]"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import thoughts as T                                   # grown-up switches, cast, helpers
from y3026 import *
import acting, styles
import pieces as P
from readaloud import FY, cl, kf, hearts, blush, held_phone, HOLD
from bro import guy, text, person
from acting import act, POSE, shadow
from depth import glow, punch
from capk import karaoke
from earth import tag
from fx import outline_text
from wardrobe import dress_as
import ctcam as CC
import side as SD
import numpy as np, cv2

JOB = "/home/claude/watchlumo-studio/jobs/2027-01-04-1900-bodyswap"
WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/bodyswap/words.json"))]
END = 33.4
ease, back, rr = T.ease, T.back, T.rr
def win(t, a, b, f=.2): return ease((t - a) / f) * (1 - ease((t - b) / f))
def lerp(a, b, u): return a + (b - a) * u

# ------------------------------------------------ cast (grown-up look from thoughts.py)
HERO = T.HERO; MOM = dict(T.MOM, hair=H_("#4a2e1e"), skin=H_("#d9a07a"))
DAD = T.M(guy(18), moutfit="jumper", top=H_("#5d6b58"), hair=H_("#3b2a20"), beard="short", glasses=True, eye=.13, hsq=1.1)
BOSS = T.M(dress_as(guy(23), "office", "man"), eye=.13, hsq=1.1)
CO1, CO2, CO3 = T.S1, T.S2, T.W2
CRUSH, ST1, ST2, TEACH = T.STU2, T.STU, T.S3, T.TEACH
for _d in (DAD, BOSS): _d.update(arm_u=150, arm_f=128)
SIT = lambda p: dict(p, legs="sit")
def sact(c, kind, st, x, fy, sc, t, exp, pose, seed=0, drop=200, clip=FY, phone=False, thumb=True, **kw):
    """Seated look for the grown-up rig (it has no sit legs): lowered behind the desk/table/blanket and clipped there."""
    c.save(); c.rectangle(x - 700, -6000, 1400, clip + 6000); c.clip()
    act(c, kind, st, x, fy + drop, sc, t, exp, pose, seed, shadow_w=False, **kw)
    if phone:
        if kw.get("face") == "left": c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
        held_phone(c, t, kind, st, x, fy + drop, pose, thumb=thumb, sc=sc)
    c.restore()
POSE["GRAB"] = dict(L=(20, 10, False), R=(42, 25, False))
POSE["WALK_A"] = dict(L=(28, 20, False), R=(8, 0, False)); POSE["WALK_B"] = dict(L=(8, 0, False), R=(28, 20, False))
POSE["PHONE_CHEEK"] = dict(L=(25, 165, True), R=(40, 175, True))     # one hand on the cheek, one holding the phone
POSE["BAG"] = dict(L=(20, 10, False), R=(35, -95, True))             # handbag on the forearm

# ------------------------------------------------ world layout
BN0, BN1 = -1500, 0          # night bedroom
BA0, BA1 = 0, 1300           # bathroom (hook)
KI0, KI1 = 1300, 2700        # kitchen
TW0, TW1 = 2700, 4300        # town 1
OF0, OF1 = 4300, 6000        # office
TX0, TX1 = 6000, 7300        # town 2
CL0, CL1 = 7300, 8900        # school class
CEIL = 250
MIR = (500, 880, 1100, 1490)  # mirror glass (x0, y0, x1, y1)
HX, HFY, HSC = 525, 2400, 1.42
F1 = (765, 1230, 1.5)
BUSX = 3380

# phone UI windows (screen space)
PH1 = (3.82, 6.8); GRID = (-9, -8); PH2 = (24.62, 27.6); SWIRL = (27.55, 29.25); PH3 = (30.82, 32.12)

CAMK = [(0, *F1), (1.6, 800, 1222, 1.56), (2.45, 805, 1215, 1.6), (2.9, 830, 1090, 2.3), (3.72, 832, 1085, 2.4), (4.2, 830, 1120, 2.0),
        (6.6, 830, 1120, 2.0), (8.85, 832, 1100, 2.15), (9.15, 832, 1060, 3.4), (9.16, BUSX, 1250, 1.6), (9.9, BUSX, 1265, .97), (10.95, BUSX + 10, 1265, 1.0),
        (11.3, 1700, 1200, 1.15), (12.1, 1880, 1190, 1.2), (12.5, 2190, 1230, 1.0), (13.35, 2200, 1225, 1.04), (13.5, 1935, 1000, 2.2), (13.92, 1938, 998, 2.25),
        (14.05, 2060, 1180, 1.05), (14.28, 2065, 1175, 1.06), (14.6, 2900, 700, .55), (15.0, 4300, 250, .5), (15.22, 5150, 60, .55), (15.55, 5060, 1230, .95), (16.9, 5090, 1235, .98),
        (17.0, 5440, 1240, .97), (17.7, 5450, 1240, .99), (17.95, 5485, 570, 2.6), (18.3, 5488, 568, 2.65), (18.5, 5250, 1150, 1.7), (19.05, 5255, 1145, 1.75),
        (19.4, 5900, 600, .55), (19.8, 7000, 200, .5), (20.05, 8100, -260, .6), (20.4, 7950, 1250, .95), (21.4, 7980, 1250, .98), (21.65, 8080, 1130, .76),
        (22.6, 8090, 1130, .79), (22.9, 8420, 1300, 1.2), (24.1, 8430, 1300, 1.27), (24.55, 8330, 1420, 1.75), (28.95, 8330, 1420, 1.75),
        (28.96, -700, 1250, 1.05), (29.15, -700, 1250, 1.05), (30.0, -690, 1240, 1.1), (30.8, -680, 1225, 1.2),
        (30.85, -680, 1225, 1.2), (32.1, -700, 1255, 1.04), (32.5, -700, 1250, 1.0), (33.05, *F1), (END, *F1)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.45, z), 0)
CAM = Cam()
def ui_on(t, w, pad=.0): return w[0] + pad <= t < w[1] - pad

# ------------------------------------------------ drawing helpers
def R(c, x0, y0, x1, y1, col, ol=True, w=6):
    A = Art(c, w if ol else 0, OLC); A.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], H_(col) if isinstance(col, str) else col, smooth=False)
def RR(c, x0, y0, x1, y1, r, col, ol=None, lw=6):
    rr(c, x0, y0, x1, y1, r); c.set_source_rgb(*(H_(col) if isinstance(col, str) else col)); c.fill_preserve() if ol else c.fill()
    if ol: c.set_source_rgb(*(H_(ol) if isinstance(ol, str) else ol)); c.set_line_width(lw); c.stroke()
def grad(c, x0, y0, x1, y1, top, bot):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
def font(c, size, bold=True): c.select_font_face("Poppins", 0, 1 if bold else 0); c.set_font_size(size)
def ltxt(c, s, x, y, size, col, bold=True):
    font(c, size, bold); e = c.text_extents(s); c.set_source_rgb(*(H_(col) if isinstance(col, str) else col)); c.move_to(x - e[0], y); c.show_text(s); return e[2]
def ctxt(c, s, x, y, size, col, bold=True):
    font(c, size, bold); e = c.text_extents(s); c.set_source_rgb(*(H_(col) if isinstance(col, str) else col)); c.move_to(x - e[2] / 2 - e[0], y); c.show_text(s)
def head_top(kind, x, fy, sc): return T.head_top(kind, x, fy, sc)
def bubble(c, x, y, txt, k, size=54, tail=(0, 1), col=(1, 1, 1), tcol="#2a2230"):
    """Speech bubble centred at (x, y); tail points toward (x + tail[0]*80, y + h/2 + 60)."""
    if k <= 0: return
    q = max(.01, back(min(1, k / .35))); c.save(); c.translate(x, y); c.scale(q, q); font(c, size); e = c.text_extents(txt)
    w, h = e[2] / 2 + 34, size * .95
    c.new_path(); c.move_to(-30 + tail[0] * 40, h - 4); c.line_to(tail[0] * 90, h + 58); c.line_to(30 + tail[0] * 40, h - 4); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    rr(c, -w, -h, w, h, h * .8); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    c.new_path(); c.move_to(-30 + tail[0] * 40, h - 8); c.line_to(30 + tail[0] * 40, h - 8); c.set_source_rgb(*col); c.set_line_width(10); c.stroke()
    c.set_source_rgb(*H_(tcol)); c.move_to(-e[2] / 2 - e[0], size * .33); c.show_text(txt); c.restore()

AMBER = "#ffcf6a"
def avatar(c, x, y, r, who, ring=None):
    """Round contact picture: a little face drawn with the character's colours."""
    st = {"MOM": MOM, "JAKE": ST1, "GRAN": dict(MOM, hair=H_("#cfcac4"), skin=H_("#e3b493")), "COACH": DAD, "SQ": None}[who]
    c.save(); c.new_path(); c.arc(x, y, r, 0, 6.3); c.clip()
    c.set_source_rgb(*H_({"MOM": "#9db4c9", "JAKE": "#b9cf9e", "GRAN": "#e8c8b0", "COACH": "#c9b6d9", "SQ": "#f2d27a"}[who])); c.paint()
    if st is not None:
        C_ = lambda v, d: H_(v) if isinstance(v, str) else (v if v is not None else H_(d))
        sk, hc, top = C_(st.get("skin"), "#e0a984"), C_(st.get("hair"), "#3a2618"), C_(st.get("top"), "#888888")
        c.set_source_rgb(*top); c.arc(x, y + r * 1.15, r * .85, 0, 6.3); c.fill()
        c.set_source_rgb(*hc); c.arc(x, y - r * .12, r * .52, 0, 6.3); c.fill()
        if who in ("MOM", "GRAN"): c.arc(x, y - r * .62, r * .26, 0, 6.3); c.fill()          # bun
        c.set_source_rgb(*sk); c.arc(x, y - r * .02, r * .42, 0, 6.3); c.fill()
        c.set_source_rgb(*hc); c.arc(x, y - r * .24, r * .43, math.pi * 1.05, math.pi * 1.95); c.fill()
        c.set_source_rgb(.15, .12, .14)
        for dx in (-.16, .16): c.arc(x + dx * r, y - r * .02, r * .055, 0, 6.3); c.fill()
        c.set_line_width(max(2, r * .05)); c.arc(x, y + r * .12, r * .14, .3, math.pi - .3); c.stroke()
    else:
        for j, (dx, dy, col) in enumerate(((-.35, -.15, "#c4622d"), (.0, -.3, "#5f7184"), (.35, -.15, "#4f7a78"), (-.22, .3, "#b08a3a"), (.22, .3, "#7c6a8a"))):
            c.set_source_rgb(*H_(col)); c.arc(x + dx * r, y + dy * r, r * .26, 0, 6.3); c.fill()
    c.restore()
    c.set_source_rgb(*(H_(ring) if ring else OLC)); c.set_line_width(5 if not ring else 9); c.new_path(); c.arc(x, y, r, 0, 6.3); c.stroke()

# ------------------------------------------------ sets
def sky(c, v):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z; top, bot = v.y - 1100 / v.z, v.y + 1100 / v.z
    night = v.x < -100
    grad(c, lo, min(top, -3000), hi, FY + 50, "#1b2238" if night else "#8fb6d6", "#3a4560" if night else "#f3dcc0")
    c.set_source_rgb(*H_("#6f6a60")); c.rectangle(lo, FY, hi - lo, 4000); c.fill()
def room2(c, x0, x1, top, bot, floor, ceil=CEIL):
    grad(c, x0, ceil, x1, FY, top, bot)
    c.set_source_rgb(*H_(floor)); c.rectangle(x0, FY, x1 - x0, 4000); c.fill()
    c.set_source_rgba(1, 1, 1, .5); c.rectangle(x0, FY - 12, x1 - x0, 14); c.fill()
    R(c, x0 - 30, ceil - 60, x1 + 30, ceil, "#e9e1d3")
def ext_house(c, x0, x1, col="#b98a6e", roof="#5a4036"):
    """Outside of the house above the cutaway rooms (seen on the flights)."""
    R(c, x0 - 40, -350, x1 + 40, CEIL - 60, col)
    for wx in range(x0 + 200, x1 - 100, 420):
        R(c, wx - 70, -230, wx + 70, -10, "#c7d3d8"); R(c, wx - 82, -10, wx + 82, 6, "#e6e0d6")
    A = Art(c, 6, OLC); A.poly([(x0 - 120, -350), (x1 + 120, -350), (x1 - 300, -900), (x0 + 300, -900)], H_(roof), smooth=False)
    R(c, x1 - 700, -1050, x1 - 590, -650, "#8a5a46")

def bedroom_n(c, t):
    room2(c, BN0, BN1, "#36405c", "#283049", "#3a3346")
    lamp = 1.0 if t < 32.35 else .0
    P.window(c, -1180, 1000, 1.25, "night", "#3e4a66")
    c.set_source_rgb(.96, .95, .86); c.arc(-1215, 905, 34, 0, 6.3); c.fill()
    for i, (sx, sy) in enumerate(((-1320, 860), (-1100, 840), (-1260, 1090), (-1060, 1050))): c.set_source_rgba(1, 1, .9, .7 + .3 * math.sin(t * 3 + i)); c.arc(sx, sy, 5, 0, 6.3); c.fill()
    P.picture(c, -560, 820, .9, "landscape", "#5a4636"); P.picture(c, -330, 900, .7, "abstract", "#3a3a4a")
    R(c, -260, 1560, -60, 1590, "#6a5040"); R(c, -250, 1590, -70, FY, "#5a4234")                                   # nightstand
    if lamp: glow(c, -160, 1430, 380, "#ffd9a0", .55)
    R(c, -175, 1470, -145, 1560, "#8a7a6a"); A = Art(c, 6, OLC); A.poly([(-215, 1400), (-105, 1400), (-130, 1470), (-190, 1470)], H_("#f2d6a0" if lamp else "#8a7a66"), smooth=False)
    c.save(); c.translate(-1280 + 0, 0); P.bed(c, 640, FY + 20, 2.0, "#4a5872", "#dcd6ca", "#5d6f8f", "#5a4030", made=False); c.restore()
    R(c, -1450, 1720, -1250, FY, "#5a6a7a")                                                                            # rug edge
def bedroom_dark(c, t):
    k = cl((t - 32.35) / .15)
    if k > 0: c.set_source_rgba(.02, .03, .08, .45 * k); c.rectangle(BN0, CEIL - 60, BN1 - BN0, FY + 4000); c.fill()
def bathroom(c, t):
    room2(c, BA0, BA1, "#dfe8e8", "#c9d6d7", "#8f9ea3")
    for y in range(1450, FY, 70):                                                                                      # tiles
        c.set_source_rgba(.55, .62, .64, .35); c.set_line_width(2); c.move_to(BA0, y); c.line_to(BA1, y); c.stroke()
    for x in range(BA0, BA1, 70): c.move_to(x, 1450); c.line_to(x, FY); c.stroke()
    R(c, BA0, 1440, BA1, 1452, "#b9c6c8", ol=False)
    glow(c, 170, 950, 380, "#fff1cc", .5); P.window(c, 170, 960, .9, "day", "#7f9aa6")
    R(c, 1150, 1100, 1290, 1116, "#9aa0a6"); R(c, 1165, 1116, 1275, 1330, "#d77f5f")                                    # towel rail + towel
    R(c, 1165, 1290, 1275, 1305, "#e9a07f", ol=False)
    P.plant(c, 1180, FY, .8, "#6f8a86")
    x0, y0, x1, y1 = MIR
    R(c, x0 - 24, y0 - 24, x1 + 24, y1 + 24, "#c9a46a")                                                                 # mirror frame
    R(c, 440, 1520, 1160, 1570, "#ece6da"); R(c, 470, 1570, 1130, FY, "#7f9a9c")                                         # sink counter + cabinet
    for hx in (640, 960): c.set_source_rgb(*H_("#d9d2c4")); c.arc(hx, 1690, 12, 0, 6.3); c.fill()
    R(c, 770, 1480, 830, 1520, "#9aa0a6"); R(c, 785, 1462, 850, 1480, "#9aa0a6")                                         # tap
    R(c, 520, 1440, 580, 1520, "#7fa7c9"); R(c, 538, 1370, 546, 1442, "#e85d5d", ol=False); R(c, 555, 1380, 563, 1442, "#5dbf8a", ol=False)
    phone_prop(c, 1040, 1520, t)
def phone_prop(c, x, by, t):
    """Your phone leaning on the mirror, open on the chat with Mom."""
    c.save(); c.translate(x, by); c.rotate(-.06)
    RR(c, -62, -230, 62, 0, 18, "#22252f", ol=OLC, lw=5); RR(c, -52, -218, 52, -10, 10, "#f2f6fa")
    R(c, -52, -205, 52, -165, "#e8edf2", ol=False); avatar(c, -28, -185, 15, "MOM"); ltxt(c, "Mom", -8, -176, 24, "#1e2430")
    RR(c, -44, -150, 38, -110, 16, "#e6e8ec"); ltxt(c, "6pm?", -34, -122, 18, "#2a2f3a", False); c.restore()
MOM_H = dict(MOM, woutfit="hoodie", top=HERO["top"], top2=HERO["top2"], pants=HERO["pants"])       # mom's body in YOUR hoodie (the reflection)
def hoodie_bits(c, x, fy, sc):
    hy = fy - 640 * sc
    c.set_source_rgb(*H_("#f2ece2")); c.set_line_width(7 * sc)
    for dx in (-18, 18): c.move_to(x + dx * sc, hy); c.line_to(x + dx * sc * 1.1, hy + 70 * sc); c.stroke()
    A = Art(c, 5, OLC); A.poly([(x - 62 * sc, fy - 520 * sc), (x + 62 * sc, fy - 520 * sc), (x + 70 * sc, fy - 450 * sc), (x - 70 * sc, fy - 450 * sc)], tuple(v * .82 for v in HERO["top"]), smooth=False)
def mirror_img(c, t):
    x0, y0, x1, y1 = MIR
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    grad(c, x0, y0, x1, y1, "#c3d2d6", "#aebfc4")
    R(c, x0, 1300, x1, y1, "#9fb3b8", ol=False)                                                                         # reflected tiles band
    glow(c, x1 - 60, y0 + 80, 220, "#ffffff", .25)
    # the reflection: MOM's face on YOUR hoodie
    early = t < 3.8 or t > 32.3
    pose = POSE["PHONE_CHEEK"] if early else (POSE["IDLE"] if (int(t * 1.4) % 2 == 0) else POSE["HIPS"])
    exp = ("shocked" if not (1.95 < t < 2.12) else "sleep") if early else ("shocked" if t < 7.6 else "unsure")
    fy = 1985 + 6 * math.sin(t * 2); act(c, "mom", MOM_H, 860, fy, 1.25, t, exp, pose, 3, shadow_w=False, face="left" if early else None); hoodie_bits(c, 860, fy, 1.25)
    c.set_source_rgba(1, 1, 1, .22); c.move_to(x0 + 40, y1); c.line_to(x0 + 200, y0); c.line_to(x0 + 270, y0); c.line_to(x0 + 110, y1); c.fill()
    c.restore()
def kitchen(c, t):
    room2(c, KI0, KI1, "#ead9bd", "#d9c3a0", "#8a6a4a")
    glow(c, 1900, 980, 420, "#fff0c8", .5); P.window(c, 1900, 990, 1.2, "day", "#7a8a8a")
    P.fridge(c, 1450, FY, 1.55, "#dfe5e8")
    P.kitchen_unit(c, 1900, FY, 1.55, col="#6f8a86", top="#e9e4da", width=520, hob=False, sink=True)
    R(c, 1640, 760, 2160, 800, "#8a6a4a")                                                                               # shelf
    for i, col in enumerate(("#c96a4a", "#e0c070", "#6a8aa0", "#9a7a5a", "#5f7d62")): R(c, 1660 + i * 95, 690, 1730 + i * 95, 760, col)
    P.wall_clock(c, 2480, 760, 1.0, 7, 45)
    P.picture(c, 2300, 900, .8, "landscape", "#6a4a36")
    if t < 14.2: handbag(c, 2120, 1440, 1.2)                                                                             # handbag on the counter
def handbag(c, x, by, s=1.0):
    A = Art(c, 6, OLC); c.set_source_rgb(*OLC); c.set_line_width(9 * s); c.new_path(); c.arc(x, by - 90 * s, 42 * s, math.pi, 0); c.stroke()
    A.poly([(x - 75 * s, by - 95 * s), (x + 75 * s, by - 95 * s), (x + 85 * s, by), (x - 85 * s, by)], H_("#8a3a32"), smooth=False)
    A.poly([(x - 12 * s, by - 70 * s), (x + 12 * s, by - 70 * s), (x + 12 * s, by - 52 * s), (x - 12 * s, by - 52 * s)], H_("#e0c070"), smooth=False)
def kitchen_front(c, t):
    P.table(c, 2330, FY, 1.6, "#9a6a45", w=440, h=150)
    R(c, 2200, 1590, 2260, 1650, "#f2f2ee"); R(c, 2380, 1600, 2520, 1640, "#e9e4d4")                                   # mug + newspaper
def town(c, t, x0, x1, n):
    P.road(c, x0, x1, FY, 1.0)
    for i, hx in enumerate(range(x0 + 200, x1 - 100, 480)):
        P.house(c, hx, FY, 1.6, ["#b98a6e", "#9aa7a8", "#c2a67f", "#8f7a6a"][(i + n) % 4], "#5a4036", "#3f5d7a", storeys=2, width=380)
        P.tree(c, hx + 250, FY, 1.6, "round", "#5f8a5a")
    for j in range(3 if not (9.0 < t < 11.4) else 0):
        cx = x0 + ((t * 420 * (1 if j % 2 == 0 else -1) + j * 600) % (x1 - x0)); P.car(c, cx, FY + 120, 1.3, ["#c0603a", "#3f5d7a", "#e0c070"][j], 1 if j % 2 == 0 else -1)
    for lx in range(x0 + 100, x1, 700): P.street_light(c, lx, FY, 1.5)
def ext_office(c):
    R(c, OF0 - 40, -1500, OF1 + 40, CEIL - 60, "#8a9aa8")
    for y in range(-1400, CEIL - 120, 170):
        for x in range(OF0 + 40, OF1 - 60, 160): R(c, x, y, x + 120, y + 120, "#c8dbe6", ol=False)
    R(c, OF0 + 400, -1660, OF1 - 400, -1500, "#2f3b52"); ctxt(c, "CITY OFFICES", (OF0 + OF1) / 2, -1545, 90, "#f1e7d3")
def office(c, t):
    room2(c, OF0, OF1, "#e3e6e7", "#d2d7d9", "#6a7078")
    R(c, OF0 + 120, 560, OF1 - 120, 1250, "#9fb8c8")                                                                     # big window, city behind
    rnd = __import__("random").Random(4)
    for i in range(14):
        bx = OF0 + 140 + i * 110; bh = rnd.randint(200, 520); R(c, bx, 1250 - bh, bx + 96, 1250, rnd.choice(["#7d8fa0", "#8f9fae", "#6f8292"]), ol=False)
        for wy in range(1250 - bh + 30, 1230, 60): R(c, bx + 16, wy, bx + 36, wy + 26, "#dfe8ee", ol=False); R(c, bx + 58, wy, bx + 78, wy + 26, "#dfe8ee", ol=False)
    for xx in range(OF0 + 120, OF1 - 100, 290): R(c, xx - 8, 560, xx + 8, 1250, "#e9eef2")
    R(c, OF0 + 100, 1250, OF1 - 100, 1270, "#e9eef2")
    R(c, 5380, 500, 5590, 640, "#20242e"); dig = "8:58" if t < 18.1 else "8:59"                                           # digital clock
    ctxt(c, dig, 5485, 605, 92, "#ff4d3d")
    P.plant(c, OF0 + 80, FY, 1.1, "#5f7d62"); P.plant(c, OF1 - 80, FY, 1.1, "#5f7d62")
def office_desks(c, t):
    for dx in (4700, 5250, 5760): P.desk(c, dx, FY, 1.5, "#d9cdb8", drawers=False, laptop=True)
    if t >= 17.35:                                                                                                       # the report stack
        h = 200 * min(1, back(min(1, (t - 17.35) / .25))); R(c, 5420, 1470 - h, 5590, 1470, "#f4f1ea")
        for y in range(int(1470 - h) + 14, 1470, 18): c.set_source_rgba(.6, .58, .52, .8); c.set_line_width(2); c.move_to(5425, y); c.line_to(5585, y); c.stroke()
        R(c, 5445, 1470 - h - 4, 5560, 1470 - h + 70, "#ffe36a"); ctxt(c, "BY 9:00", 5502, 1470 - h + 46, 30, "#a02a2a")
        if t < 17.6:
            u = (t - 17.35) / .25; c.set_source_rgba(.2, .2, .25, 1 - u); c.set_line_width(6)
            for a in (-1, 1):
                for j in range(3): c.move_to(5505 + a * (100 + 40 * u), 1440 - j * 30); c.line_to(5505 + a * (150 + 60 * u), 1430 - j * 40); c.stroke()
def ext_school(c):
    R(c, CL0 - 40, -500, CL1 + 40, CEIL - 60, "#b5684e")
    for x in range(CL0 + 120, CL1 - 100, 300): R(c, x, -330, x + 160, -110, "#c7d3d8")
    R(c, CL0 + 380, -760, CL1 - 380, -560, "#2f3b52"); ctxt(c, "SCHOOL", (CL0 + CL1) / 2, -620, 120, "#ffcf6a")
    A = Art(c, 6, OLC); A.poly([(CL0 - 100, -500), (CL1 + 100, -500), (CL1 - 200, -560), (CL0 + 200, -560)], H_("#4a3a36"), smooth=False)
def classroom(c, t):
    room2(c, CL0, CL1, "#d7dbd3", "#c3c8bf", "#7a6f62")
    R(c, 7360, 700, 7860, 1100, "#f4f4f0"); R(c, 7340, 1100, 7880, 1124, "#9aa0a6")
    ctxt(c, "ALGEBRA", 7610, 800, 58, "#2a3a6a"); ctxt(c, "x + 4 = 9", 7610, 940, 70, "#2a3a6a")
    glow(c, 8500, 950, 420, "#fff2cc", .45); P.window(c, 8500, 960, 1.15, "day", "#7a8a8a")
    for i, col in enumerate(("#c96a4a", "#e0c070", "#5f7d62", "#6a8aa0")): R(c, 7990 + i * 70, 780, 8050 + i * 70, 900, col)    # posters
    P.wall_clock(c, 8130, 1010, .9, 9, 5)
    for lx in (8720, 8800): R(c, lx, 1100, lx + 70, FY, "#5a7a9a")                                                      # lockers
def class_desks(c, t):
    for dx in (7650, 7980, 8270, 8600): P.desk(c, dx, FY, 1.35, "#c9a77a", drawers=False, laptop=False)

def world(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    sky(c, v)
    def vis(a, b): return hi > a - 200 and lo < b + 200
    if vis(TW0, TW1): town(c, t, TW0, TW1, 0)
    if vis(TX0, TX1): town(c, t, TX0, TX1, 2)
    if v.z < 1.2:
        if vis(BN0, KI1): ext_house(c, BN0, KI1)
        if vis(OF0, OF1): ext_office(c)
        if vis(CL0, CL1): ext_school(c)
    if vis(BN0, BN1): bedroom_n(c, t)
    if vis(BA0, BA1): bathroom(c, t)
    if vis(KI0, KI1): kitchen(c, t)
    if vis(OF0, OF1): office(c, t)
    if vis(CL0, CL1): classroom(c, t)
    for xw in (BN1, BA1, KI1, OF0, OF1, CL0, CL1):                                                                    # walls between places
        if vis(xw, xw): R(c, xw - 28, CEIL - 60, xw + 28, FY + 20, "#e9e1d3")

# ------------------------------------------------ people
def LIGHT_(v):
    if v.x < 0: return dict(x=-160, shade=.24, rim=(1, .82, .55), rim_a=.45, rim_w=4)
    if v.x < KI1: return dict(x=200 if v.x < BA1 else 1900, shade=.2, rim=(1, .9, .72), rim_a=.38, rim_w=4)
    if v.x < OF1: return dict(x=5000, shade=.2, rim=(.95, .96, 1), rim_a=.3, rim_w=4)
    return dict(x=8500, shade=.2, rim=(1, .9, .72), rim_a=.38, rim_w=4)
def hero_back(c, t):
    """Frame 1: you (3/4, facing the mirror) holding your phone open on Mom's chat; the reflection is mom."""
    act(c, "man", HERO, HX, HFY, HSC, t, "shocked", POSE["PHONE_CHEEK"], 1, face="right")
    phone_up(c, HX + 215, 1640 + 4 * math.sin(t * 2.2), 1.15, t)
def phone_up(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(.08); c.scale(s, s)
    A = Art(c, 6, OLC)
    RR(c, -95, -180, 95, 180, 26, "#22252f", ol=OLC, lw=6); RR(c, -82, -164, 82, 164, 16, "#f2f6fa")
    R(c, -82, -150, 82, -96, "#e8edf2", ol=False); avatar(c, -50, -123, 20, "MOM"); ltxt(c, "Mom", -22, -110, 30, "#1e2430")
    RR(c, -70, -70, 50, -10, 22, "#e6e8ec"); ltxt(c, "Dinner at 6?", -60, -32, 20, "#2a2f3a", False)
    RR(c, -20, 10, 72, 60, 22, "#4f8ef7"); ltxt(c, "ok", 10, 44, 22, "#ffffff")
    A.ell(-10, 150, 70, 60, HERO["skin"]); A.limb([(-60, 120), (-88, 20)], 30, HERO["skin"])                                # hand
    c.restore()

def people(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    acting.LIGHT = LIGHT_(v)
    def vis(a, b): return hi > a - 300 and lo < b + 300
    # ---- night bedroom: you in bed, the ending
    if vis(BN0, BN1) and t > 24.6:
        pose = POSE["SHRUG"] if 29.5 < t < 30.3 else (HOLD if t < 32.15 else POSE["IDLE"])
        sact(c, "man", HERO, -760, 1800, .95, t, ("happy" if t > 30.1 else "smug") if t < 32.4 else "sleep", pose, 4, drop=260, clip=1640, phone=pose is HOLD)
        A = Art(c, 6, OLC); b = 3 * math.sin(t * 1.5)                                                                      # blanket
        A.shape(lambda q: (q.move_to(-1020, 1560 - b), q.curve_to(-860, 1530 - b, -700, 1560, -600, 1600), q.line_to(-560, 1700), q.line_to(-1060, 1700), q.close_path()), H_("#5d6f8f"))
    if vis(BN0, BN1): bedroom_dark(c, t)
    # ---- bathroom: hook + loop
    if vis(BA0, BA1):
        mirror_img(c, t)
        if t < 3.0 or t > 32.3: hero_back(c, t)
    # ---- bus stop: lots of people are now their mom
    if vis(BUSX - 700, BUSX + 700) and 9.0 < t < 11.4:
        T.bus_stop(c, BUSX + 120)
        for i, (dx, col, hair, hst, sk) in enumerate(((-330, "#4f7a78", "#6b625c", "bun", "#c98e6a"), (-165, "#c4622d", "#3a2a20", "short", "#e8b893"),
                                                     (0, "#5a6a9a", "#9a8a7a", "bun", "#f0c7a4"), (165, "#7a5a8a", "#1f1814", "long", "#8d5a3b"), (330, "#b08a3a", "#5a3a28", "shoulder", "#efc39c"))):
            st = dict(MOM, woutfit="hoodie", top=H_(col), top2=H_("#e9dccb"), hair=H_(hair), whair=hst, skin=H_(sk), pants=H_("#2f3b52"))
            x = BUSX + dx; ph = i % 2 == 0
            ex = "shocked" if (t * 1.3 + i) % 2.4 > .2 else "sleep"
            act(c, "mom", st, x, 1800, .95, t, ex, HOLD if ph else POSE["CHEEKS"], 30 + i, jump=(9.55 + .15 * i, 30))
            if ph: held_phone(c, t, "mom", st, x, 1800, HOLD, thumb=False, sc=.95)
            hoodie_bits(c, x, 1800, .95)
            hx, hy = head_top("mom", x, 1800, .95); tag(c, x, hy - 50, "MOM", cl((t - 9.55 - .15 * i) / .25), 40, AMBER)
    # ---- kitchen
    if vis(KI0, KI1) and 11.0 < t < 15.2:
        sact(c, "man", DAD, 2440, 1800, 1.12, t, "happy" if t < 13.8 else "unsure", POSE["IDLE"] if not (12.3 < t < 13.6) else POSE["POINT_R"], 7, drop=170, face="left")
        kitchen_front(c, t)
        if t < 12.1:
            u = ease(cl((t - 11.2) / .9)); x = lerp(1560, 1930, u)
            act(c, "mom", MOM, x, 1800, 1.0, t, "unsure", (POSE["WALK_A"] if int(t * 4) % 2 else POSE["WALK_B"]) if u < 1 else POSE["IDLE"], 8, face="right", bounce=22 if u < 1 else 0)
            mx = x
        else:
            pose = POSE["NERVOUS"] if t < 13.9 else (POSE["GRAB"] if t < 14.2 else POSE["BAG"])
            mx = 1930 + (60 if t > 13.95 else 0)
            act(c, "mom", MOM, mx, 1800, 1.0, t, "unsure" if t < 13.0 else "scared", pose, 8, face="right" if t < 13.9 else None, look_at=(2440, 1100) if t < 13.0 else None)
            if t >= 14.2: handbag(c, mx + 120, 1500, 1.0)
        hx, hy = head_top("mom", mx, 1800, 1.0); tag(c, mx, hy - 70, "YOU", cl((t - 11.2) / .3), 46, AMBER)
        if 12.4 < t < 13.42: bubble(c, 2340, 860, "What's for dinner?", cl((t - 12.4) / .3), 50, tail=(.6, 1))
        if 13.2 < t < 13.9:
            c.set_source_rgba(.55, .8, 1, .9); c.arc(mx + 95, hy + 150 + 30 * ((t * 1.5) % 1), 16, 0, 6.3); c.fill()           # sweat drop
    # ---- office
    if vis(OF0, OF1) and 14.8 < t < 19.7:
        sact(c, "mom", CO1, 4700, 1800, 1.0, t, "happy", POSE["WAVE_BIG_R"] if 15.5 < t < 16.9 else POSE["IDLE"], 11, face="right")
        sact(c, "man", CO2, 5760, 1800, 1.0, t, "happy", POSE["WAVE_BIG_R"] if 15.8 < t < 17.0 else POSE["IDLE"], 12, face="left")
        act(c, "mom", CO3, 4960, 1800, 1.0, t, "happy", POSE["WAVE_BIG_R"] if 16.0 < t < 17.0 else HOLD, 13, face="right")
        office_desks(c, t)
        ex = "unsure" if t < 17.3 else ("shocked" if t < 18.6 else "scared")
        pose = POSE["WAVE_BIG_R"] if 16.2 < t < 16.9 else (POSE["CHEEKS"] if t > 18.4 else POSE["NERVOUS"])
        sact(c, "mom", MOM, 5250, 1800, 1.0, t, ex, pose, 14)
        P.desk(c, 5250, FY, 1.5, "#d9cdb8", drawers=False, laptop=False)
        if t >= 17.35: office_desks(c, t)
        hx, hy = head_top("mom", 5250, 2000, 1.0); tag(c, 5250, hy - 70, "YOU", 1, 46, AMBER)
        for i, (qx, who, kind) in enumerate(((4700, CO1, "mom"), (4960, CO3, "mom"), (5760, CO2, "man"))):
            qy = head_top(kind, qx, 1800 + (0 if qx == 4960 else 200), 1.0)[1]; tag(c, qx, qy - 110, "???", cl((t - 15.6 - .25 * i) / .3) * (t < 17.2), 50, "#ffffff")
        if 16.9 < t < 19.2:                                                                                              # boss
            u = ease(cl((t - 16.9) / .4)); bx = lerp(6050, 5800, u)
            act(c, "man", BOSS, bx, 1800, 1.0, t, "angry", POSE["HIPS"] if t > 17.15 else POSE["NERVOUS"], 15, face="left", bounce=16 if u < 1 else 0)
            if t < 17.35:
                fu = cl((t - 17.15) / .2); sx0 = lerp(bx - 170, 5420, fu); sy0 = lerp(1250, 1270, fu) + 0 * fu
                R(c, sx0, sy0, sx0 + 170, sy0 + 200, "#f4f1ea")
    # ---- class: mom in your body
    if vis(CL0, CL1) and 19.6 < t < 24.7:
        act(c, "mom", TEACH, 7440, 1800, 1.0, t, "shocked" if t > 21.6 else "idle", POSE["IDLE"] if t < 21.5 else POSE["CHEEKS"], 21, face="right")
        sact(c, "man", ST1, 7650, 1800, 1.0, t, "shocked" if t > 21.6 else "idle", POSE["IDLE"], 22, face="right" if t > 21.5 else None)
        sact(c, "man", ST2, 7900, 1800, 1.0, t, "smug" if t > 21.6 else "idle", POSE["IDLE"], 23, face="right" if t > 21.5 else None)
        cpose = POSE["CHEEKS"] if 23.5 < t < 24.6 else POSE["IDLE"]
        sact(c, "mom", CRUSH, 8600, 1800, 1.0, t, "shocked" if t > 23.3 else "happy", cpose, 24, face="left")
        if t < 21.45:
            u = ease(cl((t - 20.2) / 1.1)); x = lerp(7700, 8130, u); px = x
            act(c, "man", HERO, x, 1800, 1.0, t, "smug", POSE["BAG"], 25, face="right", bounce=18 if u < 1 else 0)
            handbag(c, x + 130, 1500, 1.0)
        elif t < 22.75:
            px = 8170; act(c, "man", HERO, px, 1800, 1.0, t, "happy", POSE["WAVE_BIG_R"], 25, jump=(21.5, 40))
            handbag(c, px - 120, 1500, 1.0)
        else:
            px = 8270; sp = POSE["HEART"] if t < 24.25 else HOLD
            sact(c, "man", HERO, px, 1800, 1.0, t, "happy" if t < 24.25 else "smug", sp, 25, face="right" if t < 24.25 else "left", phone=t >= 24.25)
        class_desks(c, t)
        hx, hy = head_top("man", px, 1800, 1.0); tag(c, px, hy - 70 + (200 if t > 22.75 else 0), "MOM", cl((t - 20.4) / .3), 46, AMBER)
        if 23.0 < t < 24.3: bubble(c, 8420, 960, "You're SO pretty!", cl((t - 23.0) / .3), 50, tail=(-.6, 1))
        if t > 23.4: blush(c, 8600, head_top("mom", 8600, 2000, 1.0)[1] + 330, cl((t - 23.4) / .3))
        if 22.0 < t < 22.75:
            for i, sx in enumerate((7650, 7900)): tag(c, sx, 1050, "?!", cl((t - 22.0 - .1 * i) / .25), 50, "#ffffff")

def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)

# ------------------------------------------------ UI (screen space): phone, grid, swirl
def phone_body(c, k=1.0):
    RR(c, -330, -590, 330, 590, 70, "#23262f", ol=OLC, lw=12); RR(c, -296, -550, 296, 550, 46, "#f4f7fb")
    R(c, -296, -550, 296, -430, "#f4f7fb", ol=False); RR(c, -70, -540, 70, -508, 16, "#23262f")
ROWS = [("MOM", "Mom", "Dinner at 6?"), ("JAKE", "Jake", "bro you up"), ("SQ", "The Squad (6)", "LOL no way"), ("GRAN", "Grandma", "Proud of you"), ("COACH", "Coach Davis", "Practice moved to 4")]
def msg_list(c, t, top_glow=0.0, rows=ROWS, glow_i=0):
    ltxt(c, "Messages", -250, -400, 64, "#1e2430")
    RR(c, -260, -360, 260, -300, 30, "#e6e9ee"); ltxt(c, "Search", -200, -318, 30, "#8a93a3", False)
    for i, (av, nm, pv) in enumerate(rows):
        y = -230 + i * 150
        if i == glow_i and top_glow > 0:
            RR(c, -284, y - 66, 284, y + 66, 30, (1, .86 - .1 * top_glow, .45 + .2 * (1 - top_glow)));
        avatar(c, -200, y, 52, av, ring=AMBER if (i == glow_i and top_glow > 0) else None)
        ltxt(c, nm, -125, y - 6, 44, "#1e2430"); ltxt(c, pv, -125, y + 40, 30, "#6a7383", False)
        ltxt(c, ["9:41", "9:12", "8:55", "Tue", "Mon"][i], 170, y - 6, 26, "#8a93a3", False)
        if i < len(rows) - 1: c.set_source_rgba(.85, .87, .9, 1); c.set_line_width(2); c.move_to(-120, y + 75); c.line_to(284, y + 75); c.stroke()
def finger(c, x, y, press=0.0): c.save(); c.translate(x, y - 12 * press); c.scale(.62, .62); c.translate(-x, -y); T_thumb(c, x, y); c.restore()
from readaloud import thumb_at as T_thumb
def timer_pill(c, x, y, k, txt="24:00:00"):
    if k <= 0: return
    q = back(min(1, k / .35)); c.save(); c.translate(x, y); c.scale(q, q); rr(c, -200, -56, 200, 56, 56); c.set_source_rgba(.04, .06, .15, .95); c.fill()
    ltxt(c, txt, -150, 22, 64, AMBER); c.restore()
def pov_hands(c, sx, sy):
    """Your two hands gripping the sides of the phone (thumbs on the edge, rows left clear)."""
    A = Art(c, 10, OLC); sk = HERO["skin"]
    for sd in (-1, 1):
        A.limb([(sd * 640, 1150), (sd * 470, 520), (sd * 360, 330)], 160, HERO["top"])
        A.shape(lambda q, sd=sd: (q.move_to(sd * 300, 160), q.curve_to(sd * 410, 170, sd * 420, 420, sd * 330, 450), q.curve_to(sd * 300, 450, sd * 290, 300, sd * 300, 160), q.close_path()), sk)
        A.limb([(sd * 312, 200), (sd * 282, 120)], 40, sk)
def ph1(c, t):
    a, b = PH1; rise = ease((t - a) / .35) * (1 - ease((t - 6.45) / .32)); dim = .8 * rise
    c.set_source_rgba(.03, .04, .09, dim); c.paint()
    c.save(); c.translate(540, 880 + 1300 * (1 - rise)); c.scale(.82, .82)
    phone_body(c)
    c.save(); c.rectangle(-296, -550, 592, 1100); c.clip()
    g = (.5 + .5 * math.sin((t - 5.0) * 9)) * cl((t - 5.0) / .3) if t > 5.0 else 0
    msg_list(c, t, top_glow=max(g, cl((t - 6.0) / .2)), glow_i=0)
    if 6.15 < t < 6.4: c.set_source_rgba(0, 0, 0, .12); rr(c, -284, -296, 284, -164, 30); c.fill()
    c.restore(); pov_hands(c, 0, 0); c.restore()
def mirror_timer(c, t):
    if 7.8 < t < 9.0: timer_pill(c, 540, 330, cl((t - 7.85) / .3))
    if 8.95 < t < 9.35: c.set_source_rgba(1, .98, .94, win(t, 9.0, 9.3, .12)); c.paint()
def grid(c, t):
    a, b = GRID; c.set_source_rgb(*H_("#121726")); c.paint()
    zt = ease((t - 10.72) / .43); cx, cy = 540, 645
    c.save()
    if zt > 0: sc = 1 + 9 * zt ** 2.2; c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx, -cy)
    names = [["Jake", "Gym", "Work"], ["Sam", "Leo", "Ana"], ["Uncle T", "Kai", "Zoe"], ["Max", "Ivy", "Ben"], ["Ella", "Mo", "Raj"], ["Tia", "Dev", "Lu"]]
    for i in range(6):
        col_, row_ = i % 3, i // 3; x = 200 + col_ * 340; y = 760 + row_ * 560; k = cl((t - 9.1 - .16 * i) / .25)
        if k <= 0: continue
        q = back(min(1, k / .4)) * .5; c.save(); c.translate(x, y); c.scale(q, q)
        phone_body(c); c.save(); c.rectangle(-296, -550, 592, 1100); c.clip()
        hl = cl((t - 9.5 - .16 * i) / .2)
        msg_list(c, t, top_glow=hl, rows=[ROWS[0]] + [("JAKE" if j % 2 else "COACH", names[i][j], "...") for j in range(3)])
        c.restore(); c.restore()
    c.restore()
    if 10.0 < t < 10.72: tag(c, 540, 300, "IT'S MOM", cl((t - 10.05) / .3), 84, AMBER)
    if zt > .5: c.set_source_rgba(1, .97, .9, cl((zt - .5) / .5) * (1 - cl((t - 11.05) / .1))); c.paint()
def chat(c, t, who, name, msgs, k_in, hl=None, big=False):
    """A chat screen inside the phone: header + bubbles. msgs = [(side, text, t_show)]"""
    c.set_source_rgb(.96, .97, .99); c.paint()
    R(c, -296, -550, 296, -410, "#eef1f5", ol=False); avatar(c, -200, -478, 44, who); ltxt(c, name, -140, -462, 46, "#1e2430")
    y = -330
    for side, txt, ts in msgs:
        if t < ts: continue
        fs = 50 if big else 38; k = back(min(1, (t - ts) / .25)); font(c, fs, False); e = c.text_extents(txt); w = min(560, e[2] + 60)
        x0 = -270 if side == "L" else 270 - w; col = "#e4e7ec" if side == "L" else "#4f8ef7"
        c.save(); c.translate(x0 + w / 2, y + 40); c.scale(k, k); c.translate(-(x0 + w / 2), -(y + 40))
        bh = 104 if big else 86; RR(c, x0, y, x0 + w, y + bh, 44, col, ol=AMBER if hl == txt else None, lw=10)
        ltxt(c, txt, x0 + 30, y + bh * .66, fs, "#1e2430" if side == "L" else "#ffffff", False); c.restore()
        y += bh + 40
def ph2(c, t):
    a, b = PH2; rise = ease((t - a) / .3); c.set_source_rgba(.03, .04, .09, .82 * rise); c.paint()
    c.save(); c.translate(540, 880 + 1300 * (1 - rise)); c.scale(.82, .82); phone_body(c)
    c.save(); c.rectangle(-296, -550, 592, 1100); c.clip()
    if t < 25.6:
        chat(c, t, "JAKE", "Jake", [("L", "what did u do", 24.72), ("R", "nothing lol", 24.9), ("R", "don't tell my mom", 25.08)], 1, hl="don't tell my mom" if t > 25.2 else None, big=True)
    else:
        rows = [ROWS[2], ROWS[0], ROWS[1], ROWS[3], ROWS[4]]
        g = (.5 + .5 * math.sin((t - 26.0) * 9)) if t > 26.0 else 0
        msg_list(c, t, top_glow=max(g, cl((t - 27.0) / .15)), rows=rows, glow_i=0)
        if 26.6 < t < 27.5: finger(c, 60, -230, press=cl((t - 27.0) / .12))
    c.restore(); c.restore()
def swirl(c, t):
    a, b = SWIRL; c.set_source_rgba(.05, .07, .14, .78); c.paint()
    u = cl((t - a) / 1.0); cx, cy = 540, 980
    whos = ["MOM", "JAKE", "GRAN", "COACH", "MOM", "JAKE"]; tints = [None, None, None, None, "#e8c8b0", "#b9cf9e"]
    for i in range(6):
        ang = i * math.pi / 3 + t * 5 * (.4 + u); rad = 360 * (1 - .75 * ease(cl((t - 28.0) / .5))) * min(1, (t - a) / .25 + .1)
        x, y = cx + rad * math.cos(ang), cy + rad * math.sin(ang) * .8
        avatar(c, x, y, 130, whos[i])
    k = cl((t - 28.35) / .3)
    if k > 0:
        s = (1.4 + back(min(1, k / .5))) * (1 + 14 * ease(cl((t - 28.8) / .4)) ** 2.5)
        c.save(); c.translate(cx, cy); c.scale(s, s); outline_text(c, "???", 0, 60, 220, AMBER, 18); c.restore()
    if t > 28.95: c.set_source_rgba(*H_("#121726"), cl((t - 28.95) / .2)); c.paint()
def iris(c, t):
    """Opening circle from the ??? wipe into the night bedroom."""
    k = ease((t - 29.2) / .45)
    if k >= 1: return
    c.save(); c.set_source_rgb(*H_("#121726")); c.rectangle(0, 0, 1080, 1920); c.new_sub_path(); c.arc_negative(540, 960, 1150 * k, 0, -6.3); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.fill(); c.restore()
def ph3(c, t):
    a, b = PH3; rise = ease((t - a) / .3) * (1 - ease((t - (b - .3)) / .3)); c.set_source_rgba(.03, .04, .09, .75 * rise); c.paint()
    c.save(); c.translate(540, 880 + 1300 * (1 - rise)); c.scale(.82, .82); phone_body(c)
    c.save(); c.rectangle(-296, -550, 592, 1100); c.clip()
    sent = t > 31.55
    chat(c, t, "MOM", "Mom", [("L", "Dinner at 6?", 30.0)] + ([("R", "love you mom", 31.55)] if sent else []), 1, big=True)
    R(c, -296, 400, 296, 550, "#eef1f5", ol=False); RR(c, -270, 430, 170, 510, 40, "#ffffff", ol="#d0d5dc", lw=3)
    if not sent:
        typed = "love you mom"[:int(cl((t - 30.95) / .5) * 12)]; ltxt(c, typed + ("|" if int(t * 4) % 2 else ""), -240, 484, 36, "#1e2430", False)
    c.set_source_rgb(*H_("#4f8ef7")); c.arc(230, 470, 46, 0, 6.3); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(212, 448); c.line_to(256, 470); c.line_to(212, 492); c.close_path(); c.fill()
    if sent: hearts(c, 120, 150, cl((t - 31.6) / .5))
    c.restore()
    if 31.2 < t < 31.6: finger(c, 230, 470, press=cl((t - 31.45) / .1))
    c.restore()
def comment_card(c, t):
    k = cl((t - 30.1) / .3) * (1 - cl((t - 30.8) / .1))
    if k <= 0: return
    q = back(min(1, k / .4)) * .95; c.save(); c.translate(540, 520); c.scale(q, q)
    rr(c, -370, -90, 370, 90, 50); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    c.translate(-30, 0); c.set_source_rgb(*H_("#4f8ef7")); rr(c, -300, -50, -200, 40, 22); c.fill(); c.move_to(-280, 40); c.line_to(-280, 70); c.line_to(-250, 40); c.fill()
    for dx in (-275, -250, -225): c.set_source_rgb(1, 1, 1); c.arc(dx, -5, 8, 0, 6.3); c.fill()
    ltxt(c, "WHO DID YOU GET?", -175, 22, 54, "#1e2430"); c.restore()
def meanwhile(c, t):
    k = cl((t - 19.2) / .25) * (1 - cl((t - 20.35) / .2))
    if k > 0: tag(c, 540, 420, "MEANWHILE...", k, 80, "#ffffff")
def U_world(c, lt):
    t = lt
    if t < PH1[0] + .01 and 3.0 < t: pass
    if ui_on(t, (29.15, 29.7)): iris(c, t)
    mirror_timer(c, t)
    if ui_on(t, PH1): ph1(c, t)
    if ui_on(t, GRID): grid(c, t)
    if 11.05 <= t < 11.25: c.set_source_rgba(1, .97, .9, 1 - cl((t - 11.05) / .2)); c.paint()
    if ui_on(t, PH2): ph2(c, t)
    if ui_on(t, SWIRL): swirl(c, t)
    if ui_on(t, PH3): ph3(c, t)

def title(c):
    rr(c, 30, 200, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, "YOU WAKE UP AS THE", 540, 312, 74, "#ffffff", 12); outline_text(c, "LAST PERSON YOU TEXTED", 540, 420, 74, AMBER, 14)

# ------------------------------------------------ captions
PHRASES = ["Tomorrow, you wake up", "in the body", "of the last person", "you texted.", "Check your phone", "right now.", "Whoever's at the top", "of your messages...",
           "that's who you are", "for twenty-four hours.", "For a lot of people,", "it's mom.", "You walk into the kitchen,", "and your dad asks you", "what's for dinner.",
           "You have to go", "to her job.", "You don't know", "anyone's name.", "And your boss wants", "a report by nine.", "Meanwhile,", "mom is in YOUR body.", "At YOUR school.",
           "Sitting next", "to your crush.", "Reading your messages.", "And if your last text", "was a group chat...", "nobody knows", "what happens.", "So who did you get?",
           "Comment it.", "And maybe text", "someone nice tonight...", "because"]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = T._n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def cap_y(t):
    if any(ui_on(t, w) for w in (PH1, PH2, PH3)): return 1470
    return 1420
def caption(c, t):
    return karaoke(c, t, WORDS, CAP, END, y=cap_y(t), maxw=820)

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z; dz = abs(b.z - a.z) / max(.4, b.z)
        if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
        if dz > .03: k = int(min(31, dz * 160)) | 1; img = cv2.GaussianBlur(img, (k, k), 0)
    img = T.cinematic(np.ascontiguousarray(img), 0.0)
    if t < END - .35:
        for TT in (17.35,): img = punch(img, t, TT)
    img = np.ascontiguousarray(img)
    if t < END - .35 and t >= TITLE_UNTIL:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s); comment_card(c, t); caption(c, t); s.flush()
    return img

BOARD = [(0.6, "Tomorrow, you wake up in the body of the last person you texted."), (2.2, "(mom's face, your hoodie)"), (3.3, "(push into the mirror)"),
         (4.8, "Check your phone right now."), (5.9, "Whoever's at the top of your messages..."), (7.5, "...that's who you are"), (8.4, "for twenty-four hours."),
         (9.1, "(dive into the mirror)"), (9.8, "For a lot of people,"), (10.6, "it's mom."), (11.15, "(whip to the kitchen)"), (11.7, "You walk into the kitchen,"),
         (12.9, "and your dad asks you what's for dinner."), (13.7, "(close-up: panic)"), (14.1, "You have to go to her job. (grabs bag)"), (14.8, "(fly over town)"),
         (15.2, "(her office tower)"), (16.2, "You don't know anyone's name."), (17.4, "And your boss wants..."), (18.1, "...a report by nine."), (18.8, "(her face)"),
         (19.6, "Meanwhile, (fly across town)"), (20.05, "(the school)"), (20.9, "mom is in YOUR body."), (22.2, "At YOUR school."), (23.6, "Sitting next to your crush."),
         (24.4, "Reading your messages."), (25.4, "(your messages)"), (26.5, "And if your last text was a group chat..."), (28.0, "nobody knows..."), (28.7, "...what happens."),
         (29.45, "(??? opens on your bedroom)"), (29.8, "So who did you get?"), (30.45, "Comment it."), (31.3, "And maybe text someone nice tonight..."), (32.4, "(lamp off)"),
         (32.8, "because... (glide to the bathroom)"), (33.3, "(loop = frame 1)")]

def make_board(board, frame_fn, out):
    from PIL import Image, ImageDraw, ImageFont
    fnt = ImageFont.truetype(next(p for p in ("/usr/share/fonts/truetype/poppins/Poppins-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") if os.path.exists(p)), 19)
    tiles = []
    for i, (tt, line) in enumerate(board):
        im = cv2.cvtColor(cv2.resize(frame_fn(int(tt * CC.FPS))[:, :, :3], (300, 533), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
        pim = Image.new("RGB", (300, 533 + 74), (250, 248, 242)); pim.paste(Image.fromarray(im), (0, 0)); d = ImageDraw.Draw(pim)
        words, lines, cur = line.split(), [], ""
        for w in words:
            if d.textlength(cur + " " + w, font=fnt) > 284: lines.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        lines.append(cur); d.text((8, 538), f"{i + 1}. {tt:.1f}s", fill=(160, 60, 40), font=fnt)
        for j, l in enumerate(lines[:2]): d.text((8, 560 + j * 22), l, fill=(30, 30, 40), font=fnt)
        tiles.append(np.array(pim))
    while len(tiles) % 6: tiles.append(np.full_like(tiles[0], 250))
    Image.fromarray(np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)])).save(out)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/bs.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board": make_board(BOARD, frame, os.environ.get("OUT", "/tmp/board.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "bodyswap", "/home/claude/bodyswap_v.mp4", only)
