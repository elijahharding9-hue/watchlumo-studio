"""Tonight, you have to eat the last thing you Googled (owner-approved script, 27 Dec 2026). Rule 74: NO HARD CUTS.
One world: DINING ROOM (night) | TOWN at night | OTHER FLAT. Moves: glides along the table, phone rises/slides away,
a flight out of the window over the town, a dive into one lit window, a whip back home.
python3 googled.py sheet t.. | board | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import bodyswap as B
from bodyswap import (T, H_, Art, OLC, cairo, act, POSE, held_phone, HOLD, P, R, RR, grad, font, ltxt, ctxt, bubble, sact, phone_body, pov_hands,
                      tag, outline_text, glow, punch, karaoke, cl, kf, FY, CC, np, cv2, ease, back, rr, win, lerp, AMBER, hoodie_bits)
from readaloud import KIDS
import acting

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/googled/words.json"))]
END = 38.0
HERO, MOM = T.HERO, B.MOM
BRO = T.M(dict(KIDS[2]), eye=.14, hsq=1.1)
SAT = T.M(T.guy(61), moutfit="jumper", top=H_("#6a5a7a"), beard=None, skin=H_("#c98e6a"), eye=.13, hsq=1.1); SAT.update(arm_u=150, arm_f=128)

# world
DN0, DN1 = 0, 2000           # dining room
TN0, TN1 = 2000, 4600        # town at night
OT0, OT1 = 4600, 5800        # other flat
TABLE_Y = 1520               # table top
YX, MX, BX, SX = 700, 1130, 1540, 5250
F1 = (700, 1330, 1.8)
PHA = (3.5, 4.95); PHB = (35.3, 37.45)
CEIL = 250

CAMK = [(0, *F1), (1.5, 715, 1320, 1.95), (2.85, 690, 1335, 2.05), (3.4, 700, 1380, 1.45),
        (4.9, 1120, 1380, 1.0), (5.55, 1122, 1380, 1.02), (6.0, 700, 1390, 1.5), (8.5, 705, 1390, 1.55), (9.0, 700, 1392, 1.55), (12.1, 702, 1390, 1.6),
        (12.5, 1130, 1390, 1.45), (15.3, 1135, 1390, 1.5), (15.6, 1140, 1370, 1.7), (17.45, 1142, 1368, 1.76),
        (17.85, 1540, 1400, 1.45), (20.6, 1545, 1400, 1.5), (21.0, 1545, 1370, 1.7), (22.4, 1547, 1368, 1.76),
        (22.85, 1300, 1200, 1.0), (23.6, 2300, 700, .55), (24.5, 3300, 500, .5), (28.8, 3500, 480, .52), (29.3, 3550, 470, .5),
        (30.1, 4300, 700, .6), (30.75, 5240, 1380, 1.5), (33.5, 5250, 1370, 1.62), (33.95, 700, 1380, 1.3), (35.25, 705, 1375, 1.5),
        (37.4, 700, 1340, 1.7), (37.65, *F1), (END, *F1)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 7 * math.sin(t * 1.7), y + 6 * math.sin(t * 2.3), max(.45, z), 0)
CAM = Cam()
def ui_on(t, w): return w[0] <= t < w[1]

# ------------------------------------------------ props
def search_pill(c, x, y, txt, k, size=40, typed=1.0, col=(1, 1, 1), glow_=False):
    """A search bar with a magnifier, text typed in (typed 0..1)."""
    if k <= 0: return
    q = max(.01, back(min(1, k / .35))); s = txt[:max(0, int(round(len(txt) * typed)))]
    c.save(); c.translate(x, y); c.scale(q, q); font(c, size, False); e = c.text_extents(txt); w = e[2] / 2 + 70; h = size * .95
    if glow_: glow(c, 0, 0, w + 60, "#ffcf6a", .55)
    rr(c, -w, -h, w, h, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(5); c.stroke()
    c.set_source_rgb(.45, .48, .55); c.set_line_width(5); c.new_path(); c.arc(-w + 42, -4, 13, 0, 6.3); c.stroke(); c.move_to(-w + 51, 5); c.line_to(-w + 62, 16); c.stroke()
    c.set_source_rgb(.12, .13, .17); c.move_to(-w + 78, size * .34); c.show_text(s); c.restore()
def plate(c, x, y, s=1.0):
    A = Art(c, 5, OLC); A.ell(x, y, 150 * s, 34 * s, H_("#f4f2ee")); A.ell(x, y - 3 * s, 105 * s, 22 * s, H_("#e6e3dd"))
def cloche(c, x, y, s=1.0, lift=0.0):
    if lift >= 1: return
    u = ease(lift); yy = y - 30 * s - 90 * s * math.sin(u * math.pi); A = Art(c, 5, OLC)
    c.save(); c.translate(x + 420 * s * u, yy); c.rotate(.6 * u); c.push_group()
    A.shape(lambda q: (q.move_to(-130 * s, 0), q.curve_to(-130 * s, -150 * s, 130 * s, -150 * s, 130 * s, 0), q.close_path()), H_("#c9ced6"))
    c.set_source_rgba(1, 1, 1, .5); c.move_to(-80 * s, -30 * s); c.curve_to(-70 * s, -90 * s, -20 * s, -105 * s, 10 * s, -108 * s); c.set_line_width(10 * s); c.stroke()
    A.ell(0, -118 * s, 18 * s, 12 * s, H_("#aeb4bd")); c.pop_group_to_source(); c.paint_with_alpha(max(0, 1 - 1.5 * u)); c.restore()
def pizza(c, x, y, s=1.0):
    A = Art(c, 5, OLC); A.ell(x, y - 8 * s, 120 * s, 28 * s, H_("#e3a64e")); A.ell(x, y - 12 * s, 100 * s, 20 * s, H_("#e9c46a"))
    for dx, dy in ((-50, -14), (10, -18), (55, -10), (-15, -6), (35, -22)): A.ell(x + dx * s, y + dy * s, 14 * s, 6 * s, H_("#c0392b"))
def plunger(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); A = Art(c, 5, OLC)
    A.poly([(-110 * s, -14 * s), (120 * s, -10 * s), (120 * s, 6 * s), (-110 * s, 10 * s)], H_("#c58b52"), smooth=False)
    A.shape(lambda q: (q.move_to(-110 * s, -60 * s), q.curve_to(-180 * s, -60 * s, -200 * s, 60 * s, -110 * s, 60 * s), q.close_path()), H_("#c0392b"))
    c.restore()
def plunger_up(c, x, by, s=1.0):
    """Plunger standing up on the plate, cup down, handle leaning right (clear of the face)."""
    c.save(); c.translate(x, by); c.rotate(.62); A = Art(c, 6, OLC)
    A.poly([(-12 * s, -400 * s), (12 * s, -400 * s), (12 * s, -60 * s), (-12 * s, -60 * s)], H_("#c58b52"), smooth=False)
    A.shape(lambda q: (q.move_to(-95 * s, 0), q.curve_to(-95 * s, -95 * s, 95 * s, -95 * s, 95 * s, 0), q.close_path()), H_("#d0362a"))
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(9 * s); c.new_path(); c.arc(-20 * s, -30 * s, 40 * s, 3.6, 4.6); c.stroke()
    c.restore()
def phone_flat(c, x, y, s=1.0, txt=None):
    A = Art(c, 5, OLC); A.poly([(x - 80 * s, y - 16 * s), (x + 80 * s, y - 16 * s), (x + 92 * s, y), (x - 92 * s, y)], H_("#22252f"), smooth=False)
def spider(c, x, y, s=1.0, t=0.0, wave=False):
    """Big cartoon spider sitting on the plate (cute-ish, not gory)."""
    A = Art(c, 6, OLC); col = H_("#3b2f33")
    for side in (-1, 1):
        for j in range(4):
            a0 = .35 + j * .32; lift = (.5 + .5 * math.sin(t * 9)) * .5 if (wave and side == 1 and j == 0) else 0
            kx, ky = x + side * (95 + 30 * j) * s, y - (95 - 10 * j + 120 * lift) * s; fx_, fy_ = x + side * (170 + 40 * j) * s, y + (5 - 220 * lift) * s
            A.limb([(x + side * 40 * s, y - 70 * s), (kx, ky - 40 * s), (fx_, fy_)], 16 * s, col)
    A.ell(x, y - 60 * s, 95 * s, 70 * s, col); A.ell(x, y - 140 * s, 60 * s, 50 * s, H_("#4a3a3f"))
    for dx in (-22, 22):
        A.ell(x + dx * s, y - 150 * s, 20 * s, 22 * s, (1, 1, 1)); c.set_source_rgb(.08, .08, .1); c.arc(x + dx * s + 4 * s, y - 146 * s, 9 * s, 0, 6.3); c.fill()
def saturn(c, x, y, s=1.0, t=0.0, bite=False):
    glow(c, x, y - 80 * s, 200 * s, "#ffe2a0", .55); cx, cy = x, y - 80 * s
    def ring(front):
        c.save(); c.translate(cx, cy); c.rotate(-.3); c.scale(1, .3)
        for rad, col, w in ((150 * s, "#f3e6c4", 22 * s), (118 * s, "#d8c08a", 12 * s)):
            c.new_path(); c.arc(0, 0, rad, 0 if front else math.pi, math.pi if front else 2 * math.pi); c.set_source_rgb(*H_(col)); c.set_line_width(w); c.stroke()
        c.restore()
    ring(False)
    c.save(); c.new_path(); c.arc(cx, cy, 72 * s, 0, 6.3); c.clip()
    c.set_source_rgb(*H_("#f2b84b")); c.paint()
    for dy, col in ((-42, "#d9902e"), (-12, "#c97a22"), (18, "#e8a640"), (44, "#c4741e")): c.set_source_rgb(*H_(col)); c.rectangle(cx - 80 * s, cy + (dy - 8) * s, 160 * s, 16 * s); c.fill()
    c.restore(); c.set_source_rgb(*OLC); c.set_line_width(5); c.new_path(); c.arc(cx, cy, 72 * s, 0, 6.3); c.stroke()
    if bite:
        for dx, dy in ((52, -50), (66, -24)): c.set_source_rgb(*H_("#5a6478")); c.new_path(); c.arc(cx + dx * s, cy + dy * s, 20 * s, 0, 6.3); c.fill()
    ring(True)
    for i, (dx, dy) in enumerate(((-130, -110), (140, -60))):
        k = .5 + .5 * math.sin(t * 6 + i * 2); c.set_source_rgba(1, 1, .85, k); c.set_line_width(5)
        for a in range(4): c.move_to(cx + dx * s, cy + dy * s); c.line_to(cx + dx * s + 22 * math.cos(a * 1.57), cy + dy * s + 22 * math.sin(a * 1.57)); c.stroke()

# ------------------------------------------------ sets
def sky(c, v):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z; top = v.y - 1100 / v.z
    grad(c, lo, min(top, -3200), hi, FY + 50, "#141b30", "#33405e")
    for i in range(60):
        sx = lo + ((i * 977) % 1000) / 1000 * (hi - lo); sy = min(top, -3200) + ((i * 613) % 1000) / 1000 * 3600
        c.set_source_rgba(1, 1, .9, .5 + .4 * math.sin(i + v.x * .001)); c.arc(sx, sy, 3, 0, 6.3); c.fill()
    c.set_source_rgb(*H_("#2e2c33")); c.rectangle(lo, FY, hi - lo, 4000); c.fill()
def room2(c, x0, x1, top, bot, floor): B.room2(c, x0, x1, top, bot, floor)
def ext_house(c, x0, x1): B.ext_house(c, x0, x1, "#7a6a64", "#3a2e2c")
def dining(c, t):
    room2(c, DN0, DN1, "#c9a47e", "#b08a66", "#6e5440")
    P.window(c, 300, 980, 1.3, "night", "#4a3a34")
    for i in range(5): c.set_source_rgba(1, .85, .5, .9); c.rectangle(230 + i * 30, 1060 + (i % 2) * 40, 12, 18); c.fill()
    P.picture(c, 1130, 820, 1.0, "landscape", "#3a2e28"); P.picture(c, 1500, 860, .8, "abstract", "#3a2e28")
    R(c, 1760, 1100, 1960, 1500, "#6a4f3e"); P.plant(c, 1860, FY, 1.0, "#5a4a3e")
    for lx in (800, 1400):                                                                               # pendant lamps
        c.set_source_rgb(*OLC); c.set_line_width(4); c.move_to(lx, CEIL); c.line_to(lx, 620); c.stroke()
        glow(c, lx, 900, 520, "#ffcf8a", .55); A = Art(c, 5, OLC); A.poly([(lx - 70, 690), (lx + 70, 690), (lx + 40, 620), (lx - 40, 620)], H_("#e8b860"), smooth=False)
def table_front(c, t):
    R(c, 300, TABLE_Y, 1900, TABLE_Y + 40, "#7a4e34"); R(c, 340, TABLE_Y + 40, 1860, TABLE_Y + 90, "#5e3c28")
    for lx in (380, 1820): R(c, lx - 18, TABLE_Y + 90, lx + 18, FY, "#5e3c28")
def town(c, t):
    P.road(c, TN0, TN1, FY, 1.0)
    for i, hx in enumerate(range(TN0 + 250, TN1 - 100, 430)):
        P.house(c, hx, FY, 1.6, ["#6a5a54", "#5a6470", "#7a6a5a", "#5e5048"][i % 4], "#2e2422", "#2a3a5a", night=True, lights=(True, i % 2 == 0, True), storeys=2, width=380)
    for lx in range(TN0 + 150, TN1, 650): P.street_light(c, lx, FY, 1.5, on=True)
def other(c, t):
    room2(c, OT0, OT1, "#5a6478", "#465062", "#3e3a40")
    P.window(c, 4900, 980, 1.1, "night", "#3a3440"); glow(c, 5250, 900, 480, "#ffd59a", .45)
    c.set_source_rgb(*OLC); c.set_line_width(4); c.move_to(5250, CEIL); c.line_to(5250, 640); c.stroke(); A = Art(c, 5, OLC); A.poly([(5180, 700), (5320, 700), (5290, 640), (5210, 640)], H_("#e8b860"), smooth=False)
    P.bookshelf(c, 5650, FY, 1.2) if hasattr(P, "bookshelf") else None
def world(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    def vis(a, b): return hi > a - 200 and lo < b + 200
    sky(c, v)
    if vis(TN0, TN1): town(c, t); floaters(c, t)
    if v.z < 1.1:
        if vis(DN0, DN1): ext_house(c, DN0, DN1)
        if vis(OT0, OT1): B.R(c, OT0 - 40, -600, OT1 + 40, CEIL - 60, "#5a5250")
    if vis(DN0, DN1): dining(c, t)
    if vis(OT0, OT1): other(c, t)
    for xw in (DN1, OT0, OT1):
        if vis(xw, xw): R(c, xw - 28, CEIL - 60, xw + 28, FY + 20, "#3e3430")

# ------------------------------------------------ the 15%: search bars rising from the houses
import random as _rnd
_R = _rnd.Random(7); FL = [(_R.random(), _R.random()) for i in range(26)]
def floaters(c, t):
    if not (22.6 < t < 30.5): return
    for i, (a, b2) in enumerate(FL):
        t0 = 23.2 + a * 3.6; u = (t - t0) / 3.0
        if u <= 0: continue
        x = 2750 + b2 * 1250; y = 1350 - 2600 * u; new = i % 6 == 0
        k = cl(u * 4) * (1 - cl((u - 1.3) * 3))
        txt = ["is cereal soup", "why do cats knead", "can fish blink", "how tall is a giraffe", "do bees sleep", "is the moon hollow", "why is the sky blue", "best pizza near me"][i % 8]
        if new: txt = ["can a goose eat soup", "is my cat a liquid", "why does my toaster hum", "what does saturn taste like", "can i marry a sandwich"][(i // 6) % 5]
        search_pill(c, x, y, "NEW: " + txt if new else txt, k, 64, col=(1, .9, .55) if new else (1, 1, 1), glow_=new and t > 28.84)

# ------------------------------------------------ people
def LIGHT_(v):
    if v.x < DN1: return dict(x=1100, shade=.24, rim=(1, .82, .55), rim_a=.45, rim_w=4)
    return dict(x=5250, shade=.24, rim=(1, .85, .6), rim_a=.42, rim_w=4)
def you_plate(t):
    """What's on your plate: cloche -> pizza -> plunger (frame 1 = plunger)."""
    if 2.9 < t < 5.75: return "none", 1.0
    if t < 5.75 or t > 37.4: return "plunger", 1.0
    if t < 6.5: return "pizza", cl((t - 5.75) / .5)
    if t < 8.6: return "pizza", 1.0
    if t < 10.2: return "pizza", 1 - cl((t - 8.6) / .3)
    if t < 10.55: return "plunger", cl((t - 10.2) / .35)
    if t < 33.9: return "plunger", 1.0
    return "empty", 1.0
def people(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    acting.LIGHT = LIGHT_(v)
    def vis(a, b): return hi > a - 300 and lo < b + 300
    if vis(DN0, DN1) and not (24.2 < t < 33.2):
        # you
        what, lift = you_plate(t)
        if t < 2.9 or t > 37.4: yp, ye = POSE["CHEEKS"], "shocked"
        elif t < 3.5: yp, ye = dict(L=(20, 10, False), R=(50, 100, True)), "smug"
        elif t < 5.6: yp, ye = HOLD, "unsure"
        elif t < 7.6: yp, ye = POSE["IDLE"], "happy"
        elif t < 8.6: yp, ye = POSE["FISTS_UP"], "happy"
        elif t < 10.9: yp, ye = POSE["CHEEKS"], "shocked"
        elif t < 12.2: yp, ye = POSE["NERVOUS"], "sad"
        elif t < 33.9: yp, ye = POSE["IDLE"], "unsure"
        elif t < 35.3: yp, ye = POSE["SHRUG"], "happy"
        else: yp, ye = HOLD, "scared"
        hk = t < 2.9 or t > 37.4
        sact(c, "man", HERO, YX + (5 * math.sin(t * 38) if hk else 0), 1800, 1.0, t, ye, yp, 1, drop=210, clip=TABLE_Y + 10, phone=yp is HOLD, jump=(7.65, 30) if 7.6 < t < 8.4 else None, bounce=10 if 7.6 < t < 8.6 else 0)
        # mom
        mp = POSE["HEART"] if 10.9 < t < 12.1 else (HOLD if 12.2 < t < 15.4 else (POSE["CHEEKS"] if 15.6 < t < 17.6 else POSE["IDLE"]))
        me = "sad" if 10.9 < t < 12.1 else ("unsure" if t < 15.4 else ("happy" if t < 17.6 else "idle"))
        sact(c, "mom", MOM, MX, 1800, 1.0, t, me, mp, 2, bounce=8 if 16.6 < t < 17.6 else 0, drop=210, clip=TABLE_Y + 10, phone=mp is HOLD, face="left" if 10.9 < t < 12.1 else None)
        # brother
        quiet = 20.66 < t < 24.0
        be = "happy" if t < 18.9 else ("shocked" if t < 20.66 else "unsure")
        sact(c, "kid", BRO, BX + (4 * math.sin(t * 45) if quiet else 0), 1800, .98, t, be, POSE["STIFF"] if quiet else (POSE["CHEEKS"] if 19.0 < t < 20.66 else POSE["IDLE"]), 3, drop=70, clip=TABLE_Y + 10)
        table_front(c, t)
        # plates
        plate(c, YX, TABLE_Y - 4); plate(c, MX, TABLE_Y - 4); plate(c, BX, TABLE_Y - 4)
        if what == "pizza":
            pizza(c, YX, TABLE_Y - 6); cloche(c, YX, TABLE_Y, 1.0, lift)
            for j in range(3):                                                                                   # steam
                ph = (t * 1.1 + j * .33) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - ph)); c.set_line_width(6); c.new_path()
                bx_, by_ = YX - 60 + j * 60, TABLE_Y - 40 - 140 * ph; c.move_to(bx_, by_); c.curve_to(bx_ + 20, by_ - 30, bx_ - 20, by_ - 60, bx_, by_ - 80); c.stroke()
        elif what == "plunger":
            plunger_up(c, YX + 10, TABLE_Y - 18, 1.0)
            for j in range(3):                                                                                   # stink lines
                ph = (t * .9 + j * .33) % 1; c.set_source_rgba(.55, .7, .35, .8 * (1 - ph)); c.set_line_width(7); c.new_path()
                bx_, by_ = YX + 120 + j * 55, TABLE_Y - 90 - 160 * ph
                c.move_to(bx_, by_); c.curve_to(bx_ + 25, by_ - 30, bx_ - 25, by_ - 60, bx_, by_ - 90); c.stroke()
            if 10.2 < t < 10.55: cloche(c, YX, TABLE_Y, 1.0, lift)
        elif what == "empty": outline_text(c, "?", YX, TABLE_Y - 14, 110, AMBER, 10)
        if 4.8 < t < 5.75: cloche(c, YX, TABLE_Y, 1.0, 0.0)
        # mom's plate: her phone (she eats it)
        if t < 15.9: phone_flat(c, MX, TABLE_Y - 12, 1.0)
        if 15.9 <= t < 17.6:
            k = cl((t - 15.9) / .3); bitten = t > 16.6
            mtop = T.head_top("mom", MX, 2010, 1.0)[1]
            c.save(); c.translate(lerp(MX + 60, MX + 70, k), lerp(TABLE_Y - 20, mtop + 215, k)); c.rotate(-.55); c.scale(.8, .8); c.push_group()
            RR(c, -55, -100, 55, 100, 16, "#22252f", ol=OLC, lw=5); RR(c, -45, -88, 45, 88, 10, "#3a5a8a")
            if bitten:
                c.set_operator(cairo.OPERATOR_CLEAR)
                for dx in (-30, 0, 30): c.new_path(); c.arc(dx, -104, 22, 0, 6.3); c.fill()
                c.set_operator(cairo.OPERATOR_OVER)
            c.pop_group_to_source(); c.paint(); c.restore()
            if 16.6 < t < 17.2:
                for j in range(6): uu = (t - 16.6) / .6; c.set_source_rgb(.15, .16, .2); c.rectangle(MX + 90 + j * 16 * uu, mtop + 250 + 260 * uu * uu + j * 14, 11, 11); c.fill()
                c.set_source_rgba(1, .9, .4, 1 - (t - 16.6) / .6); c.set_line_width(5)
                for a in range(5): c.move_to(MX + 120, mtop + 200); c.line_to(MX + 120 + 60 * math.cos(a * 1.25), mtop + 200 + 60 * math.sin(a * 1.25)); c.stroke()
        # brother's plate: cloche lifts on the spider
        if t < 19.0: cloche(c, BX, TABLE_Y, 1.0, 0.0)
        else:
            spider(c, BX, TABLE_Y - 10, .8, t, wave=t > 20.9); cloche(c, BX, TABLE_Y, 1.0, cl((t - 19.0) / .45))
        if 21.1 < t < 22.4:                                                                                     # fork drops
            u = cl((t - 21.1) / .35); c.save(); c.translate(BX - 170, TABLE_Y - 200 + 180 * u * u); c.rotate(2.5 * u); R(c, -6, -60, 6, 60, "#b8bec8"); c.restore()
        # search tags above heads
        hy = T.head_top("man", YX, 2010, 1.0)[1]
        if 5.65 < t < 8.55: search_pill(c, YX, hy - 70, "pizza near me", cl((t - 5.65) / .3), 40, typed=cl((t - 5.75) / .6))
        if 8.6 < t < 12.15: search_pill(c, YX, hy - 60, "how to unblock a toilet", cl((t - 8.6) / .25), 34, typed=cl((t - 8.75) / .9))
        if t < 2.9 or t > 37.45: search_pill(c, YX, hy - 50, "how to unblock a toilet", 1, 30)
        mh = T.head_top("mom", MX, 2010, 1.0)[1]
        if 12.25 < t < 17.5: search_pill(c, MX, mh - 60, "why is my phone so slow", cl((t - 12.25) / .3), 33, typed=cl((t - 12.9) / 1.2))
        bh = T.head_top("kid", BX, 1870, .98)[1]
        if 17.6 < t < 22.45: search_pill(c, BX, bh - 60, "biggest spider in the world", cl((t - 17.6) / .3), 29, typed=cl((t - 18.0) / 1.3))
        if quiet:
            c.set_source_rgba(.55, .8, 1, .95); c.arc(BX + 70, bh + 150 + 25 * ((t * 1.3) % 1), 13, 0, 6.3); c.fill()
            for j in range(3): c.set_source_rgba(1, 1, 1, .8 * cl((t - 21.0 - .3 * j) / .2)); c.arc(BX + 120 + 30 * j, bh + 60 - 30 * j, 6, 0, 6.3); c.fill()
    # the other flat: someone eating Saturn
    if vis(OT0, OT1) and 29.4 < t < 34.0:
        sact(c, "man", SAT, SX, 1800, 1.0, t, "happy" if t < 32.3 else "shocked", dict(L=(40, 115, True), R=(40, 115, True)), 41, drop=210, clip=TABLE_Y + 10)
        for sd in (-1, 1): R(c, SX + sd * 150 - 5, TABLE_Y - 150, SX + sd * 150 + 5, TABLE_Y - 40, "#b8bec8")
        R(c, SX - 420, TABLE_Y, SX + 420, TABLE_Y + 40, "#6a4e3a"); R(c, SX - 380, TABLE_Y + 40, SX + 380, TABLE_Y + 90, "#4e3828")
        plate(c, SX, TABLE_Y - 4); saturn(c, SX, TABLE_Y - 20, .9, t, bite=t > 32.2)
        sh = T.head_top("man", SX, 2010, 1.0)[1]; search_pill(c, SX, sh - 70, "what does saturn taste like", cl((t - 30.8) / .3), 38, typed=cl((t - 31.0) / 1.0))
def poof(c, x, y, u):
    for j in range(7):
        a = j * .9; r = 40 + 90 * u; c.set_source_rgba(1, 1, 1, .85 * (1 - u)); c.arc(x + r * math.cos(a), y + r * .6 * math.sin(a), 46 * (1 - .4 * u), 0, 6.3); c.fill()
def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)

# ------------------------------------------------ UI
RECENT = ["how to unblock a toilet", "pizza near me", "why do cats knead", "is cereal a soup"]
def search_ui(c, t, glow_top, typing=None):
    c.set_source_rgb(.97, .97, .99); c.paint()
    RR(c, -260, -470, 260, -380, 45, "#ffffff", ol="#c9ced8", lw=4); c.set_source_rgb(.45, .48, .55); c.set_line_width(5); c.new_path(); c.arc(-215, -428, 14, 0, 6.3); c.stroke()
    if typing is not None:
        ltxt(c, typing + ("|" if int(t * 4) % 2 else ""), -180, -412, 40, "#1e2430", False)
        if len(typing) >= 4:
            RR(c, -282, -350, 282, -250, 26, (1, .9, .6)); ltxt(c, "how to unblock a toilet", -240, -287, 36, "#1e2430", False)
    else: ltxt(c, "Search", -180, -412, 40, "#9aa0ab", False)
    if typing is None: ltxt(c, "Recent", -250, -300, 40, "#1e2430")
    if typing is None:
        for i, s_ in enumerate(RECENT):
            y = -210 + i * 120
            if i == 0 and glow_top > 0: RR(c, -282, y - 52, 282, y + 52, 26, (1, .86, .5))
            c.set_source_rgb(.5, .53, .6); c.set_line_width(4); c.new_path(); c.arc(-235, y - 2, 18, 0, 6.3); c.stroke(); c.move_to(-235, y - 12); c.line_to(-235, y - 2); c.line_to(-226, y + 4); c.stroke()
            ltxt(c, s_, -195, y + 12, 36, "#1e2430", False)
def pha(c, t):
    a, b = PHA; rise = ease((t - a) / .3) * (1 - ease((t - (b - .32)) / .32)); c.set_source_rgba(.03, .04, .09, .78 * rise); c.paint()
    c.save(); c.translate(540, 880 + 1300 * (1 - rise)); c.scale(.82, .82); phone_body(c)
    c.save(); c.rectangle(-296, -550, 592, 1100); c.clip()
    g = (.5 + .5 * math.sin((t - 4.2) * 9)) if t > 4.2 else 0
    search_ui(c, t, max(g, cl((t - 4.55) / .15)))
    c.restore(); pov_hands(c, 0, 0); c.restore()
def phb(c, t):
    a, b = PHB; rise = ease((t - a) / .3) * (1 - ease((t - (b - .3)) / .3)); c.set_source_rgba(.03, .04, .09, .72 * rise); c.paint()
    c.save(); c.translate(540, 880 + 1300 * (1 - rise)); c.scale(.82, .82); phone_body(c)
    c.save(); c.rectangle(-296, -550, 592, 1100); c.clip()
    full = "how to "; n = int(cl((t - 35.5) / .6) * len(full)); n = n if t < 36.5 else max(0, len(full) - int((t - 36.5) / .08))
    search_ui(c, t, 0, typing=full[:n])
    c.restore(); pov_hands(c, 0, 0); c.restore()
def big15(c, t):
    k = cl((t - 24.85) / .3) * (1 - cl((t - 29.3) / .2))
    if k <= 0: return
    rr(c, 150, 390, 930, 1010, 60); c.set_source_rgba(.04, .06, .15, 1.0 * k); c.fill()
    q = back(min(1, k / .4)); n = int(round(15 * cl((t - 24.9) / .6)))
    c.save(); c.translate(540, 560); c.scale(q, q); outline_text(c, "%d%%" % n, 0, 60, 230, AMBER, 20); c.restore()
    tag(c, 540, 760, "NEVER SEARCHED BEFORE", cl((t - 27.4) / .3), 48, "#ffffff")
    if t > 28.84:
        e = cl((t - 28.84) / .35); c.save(); c.translate(540, 900); c.scale(1 + .2 * (1 - e), 1 + .2 * (1 - e)); outline_text(c, "EVER.", 0, 40, 120, "#ffffff", 14); c.restore()
def comment_card(c, t):
    k = cl((t - 34.7) / .3) * (1 - cl((t - 35.3) / .1))
    if k <= 0: return
    q = back(min(1, k / .4)) * .95; c.save(); c.translate(540, 520); c.scale(q, q)
    rr(c, -400, -90, 400, 90, 50); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    c.translate(-40, 0); c.set_source_rgb(*H_("#4f8ef7")); rr(c, -320, -50, -220, 40, 22); c.fill(); c.move_to(-300, 40); c.line_to(-300, 70); c.line_to(-270, 40); c.fill()
    for dx in (-295, -270, -245): c.set_source_rgb(1, 1, 1); c.arc(dx, -5, 8, 0, 6.3); c.fill()
    ltxt(c, "WHAT'S ON YOUR PLATE?", -195, 22, 50, "#1e2430"); c.restore()
def U_world(c, t):
    big15(c, t)
    if ui_on(t, PHA): pha(c, t)
    if ui_on(t, PHB): phb(c, t)
def title(c):
    rr(c, 30, 200, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, "YOU HAVE TO EAT THE", 540, 312, 74, "#ffffff", 12); outline_text(c, "LAST THING YOU GOOGLED", 540, 420, 72, AMBER, 14)

PHRASES = ["Tonight, you have to eat", "the last thing", "you Googled.", "Go on.", "Check your search history.", "That's dinner.", "If you searched", "\"pizza near me\"...", "lucky you.",
           "If you searched", "\"how to unblock a toilet\"...", "I'm so sorry.", "Your mom's last search was", "\"why is my phone so slow.\"", "So tonight,", "she's eating her phone.",
           "Your little brother searched", "\"biggest spider in the world\"...", "and he's gone very quiet.", "And here's the crazy part.", "Google says about", "fifteen percent of searches",
           "every day", "have never been searched before.", "Ever.", "So somewhere tonight,", "someone is eating something", "no human has ever eaten.", "So what's on your plate?",
           "Comment it.", "And be careful", "what you search next...", "because"]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = T._n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t): return karaoke(c, t, WORDS, CAP, END, y=1470 if (ui_on(t, PHA) or ui_on(t, PHB)) else 1420, maxw=720)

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
    img = T.cinematic(np.ascontiguousarray(img), .3)
    if t < END - .35:
        for TT in (16.6, 28.84): img = punch(img, t, TT)
    img = np.ascontiguousarray(img)
    if t < END - .35 and t >= TITLE_UNTIL:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s); comment_card(c, t); caption(c, t); s.flush()
    return img

BOARD = [(0.6, "Tonight, you have to eat the last thing you Googled."), (3.2, "Go on."), (4.4, "Check your search history."), (5.2, "That's dinner."), (6.2, "If you searched \"pizza near me\"..."),
         (8.0, "lucky you."), (9.4, "If you searched \"how to unblock a toilet\"..."), (11.4, "I'm so sorry."), (13.8, "Your mom's last search was \"why is my phone so slow.\""),
         (16.7, "So tonight, she's eating her phone."), (19.3, "Your little brother searched \"biggest spider in the world\"..."), (21.6, "and he's gone very quiet."),
         (23.2, "And here's the crazy part. (fly out)"), (25.6, "Google says about fifteen percent..."), (27.8, "...have never been searched before."), (29.0, "Ever."),
         (30.0, "So somewhere tonight, (dive into a window)"), (31.6, "someone is eating something..."), (32.8, "...no human has ever eaten."), (33.75, "(whip home)"),
         (34.4, "So what's on your plate?"), (35.0, "Comment it."), (36.2, "And be careful what you search next..."), (37.6, "because... (loop)")]

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/gg.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board": B.make_board(BOARD, frame, os.environ.get("OUT", "/tmp/gboard.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "googled", "/home/claude/googled_v.mp4", only)
