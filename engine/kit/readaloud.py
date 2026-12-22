"""What if your phone read every message out loud? (vidIQ script, owner-approved 22 Dec 2026)
Fly-through camera style (LEARNINGS 49): one continuous world, the camera swipes between places and lands on whoever
is doing each line. Bus (start + loop end) > mum's kitchen > bus > bedroom at 3am > classroom > the phone itself > park.
python3 readaloud.py still t.. | render [ONLY=a,b]"""
import sys, os, math, json, random
sys.path.insert(0, "/home/claude/kit")
import ctrun as R; sys.modules.setdefault("run", R)
from y3026 import *
import ctcam as CC
import side as SD
import handpos
from fx import sparkles
import numpy as np, cv2
JOB = "/home/claude/watchlumo-studio/jobs/2026-12-29-readaloud"; END = 44.0
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json")) if not w.startswith("[")]
def WT(s, n=0): return [w[1] for w in WORDS if w[0].strip('.,?!"').lower() == s][n]
FY = 1800
def cl(x): return max(0.0, min(1.0, x))
def kf(keys, t):
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t < t1: return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]
def q6(v, n=6): return round(v * n) / n
B2 = random_casual("mom", 8, MUM)
def hand(kind, st, pose, fy=1800, sc=1.0, x=540):
    mul = 1.0
    if kind == "man": kind, st, mul = "mom", B2, 1.1
    h = handpos.hands(kind, st, 540, 1800, 1.0, pose); sc = sc * mul
    return {k: (x + (v[0] - 540) * sc, fy + (v[1] - 1800) * sc) if v is not None else None for k, v in h.items()}

T_EVERYONE, T_MOM, T_ANNOUNCE, T_WORSE, T_GROUP, T_FORTY, T_VOICE = WT("in"), WT("mom"), WT("announces"), WT("then"), WT("group"), WT("forty"), WT("voice")
T_CLASS, T_CRUSH, T_BACK, T_ROOM, T_MUTE, T_DOWN, T_CLEARS, T_TWIST, T_EXISTS, T_SETTING, T_PEOPLE, T_SO = (WT("class"), WT("crush"), WT("back"),
    WT("room"), WT("mute"), WT("down"), WT("clears"), WT("twist"), WT("exists"), WT("setting"), WT("people"), WT("so"))

HOLD = dict(L=(20, 10, False), R=(40, 175, True))
MHOLD = dict(L=(20, 10, False), R=(-20, 100, True))
STRAP = dict(L=(20, 10, False), R=(120, 165, False))
POINTR = dict(L=(20, 10, False), R=(88, 90, False))
CHEER = dict(L=(60, 120, False), R=(60, 120, False))
KIDS = [random_casual("kid", s, ME) for s in (21, 34, 47, 58, 69, 73)]
ADULTS = [random_casual("mom", 15, MUM), guy(11)]
MUMK = random_casual("mom", 12, MUM); TEACHER = guy(6); GRANDPA = guy(14)

# ======================================================== props
def phone(c, x, y, s, rot, t, lit=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rrect(q, -55, -100, 55, 100, 18), H_("#2a2d3a"))
    c.save(); rrect(c, -44, -84, 44, 84, 10); c.clip(); c.set_source_rgb(*H_("#eaf6ff")); c.paint()
    off = (t * 40) % 70
    for i in range(-1, 4):
        y0 = -84 + i * 70 - off; c.set_source_rgb(*H_(("#9fd6ff", "#ffe08a", "#b8f0a8", "#ffb3c7")[(i + int(t * 40 // 70)) % 4])); rrect(c, -36, y0 + 8, 30, y0 + 50, 10); c.fill()
    c.restore(); A.shape(lambda q: rrect(q, -16, -96, 16, -88, 4), H_("#2a2d3a"), ol=False)
    if lit > 0:
        g = cairo.RadialGradient(0, 0, 10, 0, 0, 220); g.add_color_stop_rgba(0, .6, .9, 1, .35 * lit); g.add_color_stop_rgba(1, .6, .9, 1, 0); c.set_source(g); c.arc(0, 0, 220, 0, 6.3); c.fill()
    c.restore()
def waves(c, x, y, t, k=1.0, dirn=1):
    if k <= 0: return
    c.set_line_cap(1)
    for i in range(3):
        u = (t * 1.6 + i / 3) % 1; c.set_source_rgba(1, .82, .25, (1 - u) * k); c.set_line_width(9)
        r = 50 + 130 * u; c.new_sub_path(); c.arc(x, y, r, -0.7, .7); c.stroke()
def msg(c, x, y, who, txt, k, tail_x=None, tail_y=None, size=40, col="#2a6fd6"):
    """a chat bubble that pops in: bold sender, then the message"""
    if k <= 0: return
    q = back(min(1, k), 1.7); c.save(); c.translate(x, y); c.scale(q, q)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); w1 = c.text_extents(who)[2] if who else 0; w2 = c.text_extents(txt)[2]
    w = max(w1, w2) + 60; h = (size * 2.6 if who else size * 1.6)
    if tail_x is not None:
        bx, by = max(-w / 2 + 50, min(w / 2 - 50, (tail_x - x) / q)), h / 2 - 6; dx_, dy_ = (tail_x - x) / q - bx, (tail_y - y) / q - by; L = max(1, math.hypot(dx_, dy_)); L2 = min(80, L)
        c.new_path(); c.move_to(bx - 28, by); c.line_to(bx + dx_ / L * L2, by + dy_ / L * L2); c.line_to(bx + 28, by); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    c.new_path(); rrect(c, -w / 2, -h / 2, w / 2, h / 2, 26); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(7); c.stroke()
    if tail_x is not None: c.set_source_rgb(1, 1, 1); c.rectangle(bx - 26, by - 8, 52, 12); c.fill()
    if who:
        c.set_source_rgb(*H_(col)); c.move_to(-w / 2 + 30, -h / 2 + size * 1.15); c.show_text(who)
        c.set_source_rgb(*OLC); c.move_to(-w / 2 + 30, -h / 2 + size * 2.25); c.show_text(txt)
    else: c.set_source_rgb(*OLC); c.move_to(-w2 / 2, size * .35); c.show_text(txt)
    c.new_path(); c.restore()
def pop_text(c, x, y, txt, k, size=70, col="#ffd23f"):
    if k <= 0 or k > 1.6: return
    q = back(min(1, k / .3), 1.8); a = 1 - cl((k - 1.2) / .4)
    c.save(); c.translate(x, y - 40 * k); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt)
    c.move_to(-e[2] / 2, 0); c.text_path(txt); c.set_source_rgba(*OLC, a); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgba(*H_(col), a); c.fill(); c.restore()
def blush(c, x, y, k):
    if k <= 0: return
    c.new_path()
    for dx in (-48, 48): c.set_source_rgba(1, .35, .45, .45 * k); c.save(); c.translate(x + dx, y); c.scale(1, .55); c.arc(0, 0, 26, 0, 6.3); c.restore(); c.fill()
def shades(c, x, y):
    A = Art(c, 6, OLC); A.shape(lambda q: rrect(q, x - 78, y - 22, x - 6, y + 24, 12), H_("#1d1b33")); A.shape(lambda q: rrect(q, x + 6, y - 22, x + 78, y + 24, 12), H_("#1d1b33"))
    A.limb([(x - 6, y - 6), (x + 6, y - 6)], 6, H_("#1d1b33"))

# ======================================================== sets
def room(c, x0, x1, top, bot, floor):
    c.set_source(lin(300, FY, (0, top), (1, bot))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*H_(floor)); c.rectangle(x0, FY, x1 - x0, 1000); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(x0, FY - 14, x1 - x0, 18); c.fill()
def ceiling(c, x0, x1, col="#2a2440", lamps=True):
    c.set_source_rgb(*H_(col)); c.rectangle(x0, -600, x1 - x0, 960); c.fill(); A = Art(c, 7, OLC)
    if not lamps: return
    for x in range(int(x0) + 260, int(x1), 560):
        A.limb([(x, 360), (x, 430)], 6, H_("#555a66")); A.shape(lambda q: (q.move_to(x - 70, 500), q.line_to(x + 70, 500), q.line_to(x + 40, 430), q.line_to(x - 40, 430), q.close_path()), H_("#ffd23f"))
def divider(c, x, col="#e9e4da"):
    A = Art(c, 9, OLC); A.poly([(x - 70, -600), (x + 70, -600), (x + 70, 880), (x - 70, 880)], H_(col), smooth=False)
    for sg in (-1, 1): A.poly([(x + sg * 70 - 14, 860), (x + sg * 70 + 14, 860), (x + sg * 70 + 14, FY), (x + sg * 70 - 14, FY)], (1, 1, 1), smooth=False)
KIT = (-1950, -800); BUS = (-800, 700); BED = (700, 1900); CLASS = (1900, 3500); PARK = (3500, 5000)
DX = 5000 - BUS[0]; BUSB = (BUS[0] + DX, BUS[1] + DX)
SEATS = [-620, -390, -160, 70, 300, 530]; BOYX = -160; RIDERS = [(-620, 0), (300, 1), (530, 2)]; STANDERS = [(-460, 0), (410, 1)]
MUMX, COUNTER = -1420, -1240
BEDX, NIGHT_BOY = 1330, 1300
TEACHX, DESKS, CBOY = 2230, [2470, 2960, 3210], 2720
GRANX = 4180
def bus(c, t, ox):
    x0, x1 = BUS[0] + ox, BUS[1] + ox
    c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#dff1fb"))); c.rectangle(x0 - 60, -600, x1 - x0 + 120, FY + 600); c.fill(); c.set_source_rgb(*H_("#bdb7ab")); c.rectangle(x0 - 60, FY - 20, x1 - x0 + 120, 1000); c.fill()
    A = Art(c, 10, OLC)
    A.shape(lambda q: rrect(q, x0 + 10, 780, x1 - 10, FY - 30, 70), H_("#d8232f")); A.shape(lambda q: rrect(q, x0 + 50, 850, x1 - 50, FY - 60, 30), H_("#f0e6d6"))
    c.save(); c.rectangle(x0 + 70, 910, x1 - x0 - 140, 300); c.clip(); c.set_source(lin(910, 1210, (0, "#8fd0ff"), (1, "#dff1fb"))); c.paint()
    for i in range(9): tx = x0 + ((i * 260 - t * 700) % (x1 - x0 + 400)) - 200; P.tree(c, tx, 1300, .42)
    c.restore()
    for k in range(7): wx = x0 + 70 + k * (x1 - x0 - 140) / 6; A.poly([(wx - 10, 910), (wx + 10, 910), (wx + 10, 1210), (wx - 10, 1210)], H_("#d8232f"), smooth=False)
    A.poly([(x0 + 70, 1205), (x1 - 70, 1205), (x1 - 70, 1230), (x0 + 70, 1230)], H_("#d8232f"), smooth=False); A.limb([(x0 + 60, 885), (x1 - 60, 885)], 10, H_("#ffd23f"))
    for hx in range(int(x0) + 120, int(x1) - 60, 130): A.limb([(hx, 885), (hx, 940)], 5, H_("#555a66")); A.ell(hx, 955, 16, 20, H_("#ffd23f"))
    A.shape(lambda q: rrect(q, (x0 + x1) / 2 - 170, 792, (x0 + x1) / 2 + 170, 842, 10), H_("#1d1b33")); text(c, "BUS  22", (x0 + x1) / 2, 832, 40, H_("#ffb43f"))
    for sx in SEATS:
        sx += ox; A.shape(lambda q: rrect(q, sx - 100, 1290, sx + 100, FY - 220, 24), H_("#2a6fd6")); A.shape(lambda q: rrect(q, sx - 110, FY - 250, sx + 110, FY - 190, 16), H_("#3a7fe6"))
        A.limb([(sx - 70, FY - 190), (sx - 70, FY - 70)], 14, H_("#555a66")); A.limb([(sx + 70, FY - 190), (sx + 70, FY - 70)], 14, H_("#555a66"))
    for wx in (x0 + 170, x1 - 170): A.ell(wx, FY - 10, 80, 80, H_("#1d1b33")); A.ell(wx, FY - 10, 34, 34, H_("#b9c2cb"))
def kitchen(c, t):
    x0, x1 = KIT; room(c, x0, x1, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, x0, x1); P.window(c, x0 + 250, 920, 1.0)
    P.kitchen_unit(c, COUNTER, FY, 1.6, "#2bb5a5", width=420, hob=True, sink=False); P.fridge(c, x1 - 170, FY, 1.5); P.wall_clock(c, x0 + 560, 1000, 1.0, 6, 0)
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, COUNTER - 60, FY - 420, COUNTER + 60, FY - 330, 14), H_("#9aa0aa"))   # pot on the hob
    for i in range(3): u = (t * .7 + i / 3) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - u)); c.arc(COUNTER - 30 + i * 30, FY - 440 - 120 * u, 14 + 10 * u, 0, 6.3); c.fill()
def bedroom(c, t):
    x0, x1 = BED; room(c, x0, x1, "#2c2f5e", "#3a3d70", "#5a4a6a"); ceiling(c, x0, x1, "#15162e", lamps=False); divider(c, x0, "#2c2f5e")
    P.window(c, x0 + 230, 960, 1.0, time="night"); P.bed(c, BEDX, FY, 1.6, "#7b5cff", "#ffffff", "#3fa7ff")
    c.new_path(); rrect(c, 1000, 960, 1180, 1050, 14); c.set_source_rgb(*H_("#1d1b33")); c.fill(); c.new_path(); text(c, "3:00", 1090, 1028, 56, H_("#ff4d4d")); c.new_path()   # alarm clock
    c.set_source_rgba(.05, .05, .15, .25); c.rectangle(x0, -600, x1 - x0, 3000); c.fill()
def classroom(c, t):
    x0, x1 = CLASS; room(c, x0, x1, "#f4e3c1", "#ead3a8", "#b98a5e"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    A = Art(c, 9, OLC); A.poly([(x0 + 150, 960), (x0 + 700, 960), (x0 + 700, 1300), (x0 + 150, 1300)], H_("#2f5d46"), smooth=False)
    c.set_source_rgba(1, 1, 1, .85); c.select_font_face("Poppins", 0, 1); c.set_font_size(54); c.move_to(x0 + 210, 1060); c.show_text("2x + 3 = 11"); c.move_to(x0 + 210, 1150); c.show_text("x = ?"); c.new_path()
    P.wall_clock(c, x1 - 200, 1000, 1.0, 10, 2)
def desk(c, x):
    A = Art(c, 8, OLC); A.poly([(x - 150, FY - 300), (x + 150, FY - 300), (x + 150, FY - 270), (x - 150, FY - 270)], H_("#c98f5e"), smooth=False)
    A.poly([(x - 130, FY - 270), (x + 130, FY - 270), (x + 130, FY - 90), (x - 130, FY - 90)], H_("#8a5a3a"), smooth=False)
    A.limb([(x - 120, FY - 90), (x - 120, FY)], 12, H_("#555a66")); A.limb([(x + 120, FY - 90), (x + 120, FY)], 12, H_("#555a66"))
def park(c, t):
    x0, x1 = PARK; c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#e9f6ff"))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#7cc26a")); c.rectangle(x0, FY - 120, x1 - x0, 1000); c.fill(); c.set_source_rgb(*H_("#d9c9a8")); c.rectangle(x0, FY - 40, x1 - x0, 140); c.fill()
    for tx in (x0 + 200, x0 + 700, x1 - 250): P.tree(c, tx, FY - 110, 1.3)
    P.bench(c, GRANX + 330, FY - 40, 1.4)
def world(c, t, v):
    lo, hi = v.x - W / v.z - 100, v.x + W / v.z + 100
    def vis(r): return r[1] > lo and r[0] < hi
    if vis(KIT): kitchen(c, t)
    if vis(BUS): bus(c, t, 0)
    if vis(BED): bedroom(c, t)
    if vis(CLASS): classroom(c, t)
    if vis(PARK): park(c, t)
    if vis(BUSB): bus(c, t, DX)

# ======================================================== camera
BOYPH = (BOYX + 155, FY - 70 + 125 - 460 - 62)
CAMK = [  # t, x, y, z
    (0, BOYX + 60, 1210, 1.6), (2.4, BOYX + 60, 1210, 1.75), (3.0, BOYX + 60, 1240, 1.45), (3.95, -50, 1260, 1.0), (6.6, -50, 1260, 1.02),
    (7.2, MUMX + 60, 1280, 1.35), (8.3, MUMX + 60, 1280, 1.38), (8.9, BOYX + 80, 1230, 1.4), (9.6, BOYX + 80, 1230, 1.4), (10.2, -50, 1260, 1.02), (10.8, -50, 1260, 1.02),
    (11.5, NIGHT_BOY + 120, 1250, 1.2), (20.6, NIGHT_BOY + 120, 1240, 1.45), (21.4, 2690, 1260, 1.0), (23.5, 2690, 1260, 1.02), (24.0, CBOY + 60, 1250, 1.5), (24.8, CBOY + 60, 1250, 1.5),
    (25.3, 2690, 1260, 1.0), (26.4, 2690, 1260, 1.0), (26.9, CBOY + 155, FY - 70 + 125 - 522, 3.6), (31.6, CBOY + 155, FY - 70 + 125 - 522, 3.6),
    (32.5, GRANX + 180, 1200, 1.2), (40.2, GRANX + 180, 1200, 1.22), (40.9, BOYX + 60 + DX, 1210, 1.45), (END - .35, BOYX + 60 + DX, 1210, 1.6), (END, BOYX + 60 + DX, 1210, 1.6)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 3 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(1.0, z), 0)
CAM = Cam()

# ======================================================== people
def held_phone(c, t, kind, st, x, fy, pose, sit=False, thumb=True, lit=1.0, sc=1.0):
    pz = dict(pose, legs="sit") if sit else pose; hp = hand(kind, st, pz, fy, sc, x)["R"]
    px, py = hp[0] - 4 * sc, hp[1] - 62 * sc; phone(c, px, py, .75 * sc, 0, t, lit); A = Art(c, 6, OLC); sk = st["skin"]
    if thumb: sw = 24 * math.sin(t * 9 + x); A.ell(hp[0] + 4, hp[1] - 4, 28 * sc, 30 * sc, sk); A.limb([(hp[0] + 22 * sc, hp[1] - 18 * sc), (px + 2 + sw * sc, py + 30 * sc)], 20 * sc, sk)
    else: A.ell(hp[0] + 2, hp[1] - 8, 26 * sc, 30 * sc, sk)
    return px, py
def bus_people(c, t, ox, end=False):
    fy = FY + 20; sfy = FY - 70
    stare = (T_EVERYONE - .1 < t < 6.6) or (T_ANNOUNCE < t < 10.9) or end
    laugh = T_ANNOUNCE + .3 < t < 10.9
    for i, (sx, k) in enumerate(RIDERS):
        if sx == BOYX: continue
        exp = "happy" if laugh else ("shocked" if stare else "idle")
        A_(c, "kid", KIDS[k], sx + ox, sfy, 1.0, t, exp, dict(P0, legs="sit"), 21 + k, hop=int(14 * abs(math.sin(t * 9))) if laugh else 0)
        if not stare: held_phone(c, t, "kid", KIDS[k], sx + ox, sfy, HOLD, sit=True, lit=.4)
    exp_b = "shocked" if (t < 5.5 or end) else ("unsure" if t < T_ANNOUNCE else ("sad" if t < 10.9 else "unsure"))
    A_(c, "kid", ME, BOYX + ox, sfy, 1.0, t, exp_b, dict(HOLD, legs="sit"), 1, shake=2.0 if (t < 3 or end) else 0)
    px, py = held_phone(c, t, "kid", ME, BOYX + ox, sfy, HOLD, sit=True, thumb=False)
    if T_ANNOUNCE < t < 10.9: blush(c, BOYX + ox, sfy + 125 - 535, cl((t - T_ANNOUNCE) / .3))
    for i, (sx, k) in enumerate(STANDERS):
        A_(c, "mom" if k == 0 else "man", ADULTS[k], sx + ox, fy, 1.0, t, "happy" if laugh else ("shocked" if stare else "idle"), STRAP, 31 + k)
    return px, py
def people(c, t, v):
    fy = FY + 20; vx = v.x
    # ---------------- the bus (start)
    if -900 < vx < 800 and t < 12:
        px, py = bus_people(c, t, 0)
        waves(c, px + 60, py - 20, t, 1.0 if (t < 5.6 or T_ANNOUNCE - .1 < t < 10.9) else 0)
        msg(c, px - 20, py - 300, "", "NEW MESSAGE!", (t - 2.4) / .25 if t < 5.6 else 0, px + 10, py - 110, 50)
        if T_ANNOUNCE - .1 < t < 10.9: msg(c, px - 60, py - 310, "MOM", "Dinner's ready, sweetie pie!", (t - T_ANNOUNCE + .1) / .25, px + 10, py - 110, 38, "#e23b3b")
        if T_ANNOUNCE + .5 < t < 10.9:
            for i, (hx, hy) in enumerate(((-560, 1180), (120, 1150), (480, 1100))): pop_text(c, hx, hy, "HAHA", (t - T_ANNOUNCE - .5 - i * .25) % 1.6, 58)
    # ---------------- mum's kitchen
    if -2100 < vx < -700:
        typing = 6.6 < t < 8.6
        A_(c, "mom", MUMK, MUMX, fy, 1.0, t, "happy", MHOLD, 12)
        held_phone(c, t, "mom", MUMK, MUMX, fy, MHOLD, thumb=True)
        if typing: msg(c, MUMX + 120, 1005, "", "Dinner's ready, sweetie pie!", (t - 7.0) / .3, None, None, 36)
    # ---------------- 3am: the group chat that never stops
    if 600 < vx < 2000:
        A_(c, "kid", ME, NIGHT_BOY, FY - 140, 1.0, t, "tired" if t > T_VOICE - .5 else ("shocked" if t < T_FORTY else "unsure"), dict(HOLD, legs="sit"), 1)
        px, py = held_phone(c, t, "kid", ME, NIGHT_BOY, FY - 140, HOLD, sit=True, thumb=False)
        waves(c, px + 60, py - 20, t, 1.0)
        names = ("JAKE", "MIA", "SAM", "LEO", "ZOE", "MAX", "AVA", "BEN")
        txts = ("who's awake", "lol", "LOL", "wait what", "send it again", "nooo", "haha", "omg")
        cols = ("#e23b3b", "#7b5cff", "#35a36a", "#2a6fd6", "#e2734a", "#c0392b", "#2bb5a5", "#7b5cff")
        n = int(cl((t - T_GROUP) / (T_VOICE + 1.5 - T_GROUP)) * 40) if t > T_GROUP else 0
        for j in range(min(n, 3)):
            i = n - 1 - j; k = (t - (T_GROUP + i * (T_VOICE + 1.5 - T_GROUP) / 40)) / .2
            msg(c, px + 150 + (j % 2) * 30, py - 110 - j * 95, names[i % 8], txts[i % 8], k if j == 0 else 1.0, None, None, 32, cols[i % 8])
        if n > 0:
            c.save(); A = Art(c, 7, OLC); A.ell(px + 70, py + 90, 52, 52, H_("#e23b3b")); text(c, str(n), px + 70, py + 110, 50, (1, 1, 1)); c.restore()
    # ---------------- class: the crush texts back
    if 1800 < vx < 3600:
        A_(c, "man", TEACHER, TEACHX, fy, 1.0, t, "shocked" if t > T_ROOM - .1 else "idle", POINTR if t < T_CRUSH else CHEER, 6)
        hear = t > T_ROOM - .1
        for i, dx in enumerate(DESKS):
            A_(c, "kid", KIDS[3 + i], dx, FY - 70, 1.0, t, "shocked" if hear else "idle", dict(P0, legs="sit"), 40 + i, hop=int(30 * abs(math.sin((t - T_ROOM) * 6))) if T_ROOM < t < T_ROOM + .7 else 0)
            desk(c, dx)
        A_(c, "kid", ME, CBOY, FY - 70, 1.0, t, "shocked" if t > T_BACK - .2 else "happy", dict(HOLD, legs="sit"), 1)
        desk(c, CBOY)
        px, py = held_phone(c, t, "kid", ME, CBOY, FY - 70, HOLD, sit=True, thumb=t < T_BACK)
        if T_BACK - .2 < t < 26.6:
            waves(c, px + 60, py - 20, t, 1.0); msg(c, px + 20, py - 290, "CRUSH", "hey :) wanna hang out?", min((t - T_BACK + .2) / .25, (T_ROOM + .35 - t) / .15), px + 10, py - 110, 36, "#e23b3b")
            blush(c, CBOY, FY - 70 + 125 - 535, cl((t - T_ROOM) / .4))
        if t > T_ROOM + .2 and t < 26.6:
            for i, (hx, hy) in enumerate(((DESKS[0], 1110), (DESKS[1], 1110))): pop_text(c, hx, hy, "OOOOH!", (t - T_ROOM - .2 - i * .3) % 1.6, 56)
    # ---------------- the park: the setting already exists
    if 3400 < vx < 5100:
        A_(c, "man", GRANDPA, GRANX, fy, 1.0, t, "happy", HOLD, 14)
        hl = hand("man", GRANDPA, HOLD, fy, 1.0, GRANX)["L"]; A = Art(c, 7, OLC)
        if hl: A.limb([(hl[0], hl[1]), (hl[0] - 70, FY + 10)], 12, (1, 1, 1)); A.limb([(hl[0] - 55, FY - 40), (hl[0] - 70, FY + 10)], 12, H_("#e23b3b"))   # white cane
        shades(c, GRANX, fy - 752)
        px, py = held_phone(c, t, "man", GRANDPA, GRANX, fy, HOLD, thumb=False, lit=.6)
        waves(c, px + 60, py - 20, t, .8)
        if t > T_EXISTS: msg(c, px + 170, py + 250, "LILY", "Happy birthday, Grandpa!", (t - T_EXISTS) / .25, px + 30, py + 60, 30, "#35a36a")
        if t > T_SETTING - .1: setting_card(c, GRANX + 20, 900, t, (t - T_SETTING + .1) / .3)
    # ---------------- the bus again (loop end)
    if vx > 4900 and t > 39:
        px, py = bus_people(c, t, DX, end=True)
        waves(c, px + 60, py - 20, t, 1.0); msg(c, px - 20, py - 300, "", "NEW MESSAGE!", min((t - 40.6) / .25, (43.3 - t) / .2), px + 10, py - 110, 50)
def setting_card(c, x, y, t, k):
    if k <= 0: return
    q = back(min(1, k), 1.6) * .85; c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 8, OLC)
    A.shape(lambda q_: rrect(q_, -250, -80, 250, 80, 28), (1, 1, 1)); c.select_font_face("Poppins", 0, 1); c.set_font_size(36); c.set_source_rgb(*OLC)
    c.move_to(-220, -8); c.show_text("Read messages"); c.move_to(-220, 38); c.show_text("out loud")
    on = cl((k - .6) / .4); A.shape(lambda q_: rrect(q_, 100, -32, 210, 32, 32), (.55 + (.2 - .55) * on, .6 + (.75 - .6) * on, .66 + (.35 - .66) * on))
    A.ell(132 + 46 * on, 0, 26, 26, (1, 1, 1)); c.new_path(); c.restore()

# ======================================================== the phone itself (you can't mute it)
def phone_ui(c, t):
    k = min(cl((t - 26.85) / .3), cl((31.75 - t) / .3))
    if k <= 0: return
    c.save(); c.set_source_rgba(.03, .03, .1, .55 * k); c.paint(); q = .85 + .15 * ease(k); c.translate(540, 1020); c.scale(q, q)
    A = Art(c, 12, OLC); A.shape(lambda q_: rrect(q_, -330, -560, 330, 560, 70), H_("#2a2d3a")); A.shape(lambda q_: rrect(q_, -290, -500, 290, 500, 40), H_("#eaf6ff"), ol=False)
    c.select_font_face("Poppins", 0, 1)
    if t < T_CLEARS - .2:
        # MUTE button that won't work
        mk = (t - T_MUTE) % 1.2 if t > T_MUTE else 0; sh = 14 * math.sin(t * 60) if 0.15 < mk < .5 else 0
        A.shape(lambda q_: rrect(q_ - 0 if False else q_, -220 + sh, -380, 220 + sh, -200, 40), H_("#e23b3b"))
        c.set_source_rgb(1, 1, 1); c.set_font_size(78); e = c.text_extents("MUTE"); c.move_to(-e[2] / 2 + sh, -262); c.show_text("MUTE")
        if t > T_MUTE + .2:
            c.set_source_rgba(*OLC, 1); c.set_line_width(16); c.move_to(-250 + sh, -400); c.line_to(250 + sh, -180); c.stroke()
            c.set_source_rgb(*H_("#c0392b")); c.set_font_size(44); e = c.text_extents("NOT ALLOWED"); c.move_to(-e[2] / 2, -120); c.show_text("NOT ALLOWED")
        # volume slider that snaps back to max
        if t > T_DOWN - .5:
            vk = (t - T_DOWN + .5) % 1.1; pos = 1 - .9 * math.sin(math.pi * cl(vk / .6)) if vk < .6 else 1.0
            c.set_source_rgb(*OLC); c.set_font_size(46); c.move_to(-230, 80); c.show_text("VOLUME")
            A.shape(lambda q_: rrect(q_, -230, 120, 230, 160, 20), H_("#c4cfdb")); A.shape(lambda q_: rrect(q_, -230, 120, -230 + 460 * pos, 160, 20), H_("#2a6fd6"), ol=False)
            A.ell(-230 + 460 * pos, 140, 40, 40, (1, 1, 1)); c.set_source_rgb(*H_("#c0392b")); c.set_font_size(52); c.move_to(80, 260); c.show_text("MAX")
    else:
        # the phone clears its throat
        A.ell(-100, -120, 50, 60, (1, 1, 1)); A.ell(100, -120, 50, 60, (1, 1, 1)); A.ell(-92, -110, 22, 26, OLC, ol=False); A.ell(108, -110, 22, 26, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(12); c.move_to(-150, -210); c.line_to(-50, -190); c.move_to(150, -210); c.line_to(50, -190); c.stroke()
        mo = .5 + .5 * abs(math.sin(t * 10)); A.ell(0, 90, 80, 30 + 40 * mo, H_("#c0392b"))
        pop_text(c, 0, -330, "AHEM.", (t - T_CLEARS) % 2.0 if t < T_CLEARS + 1.2 else 1.0, 96, "#ffffff")
        if t > WT("starts", 1) - .1: pop_text(c, 0, 360, "READING ALL 40 AGAIN...", min(1.0, (t - WT("starts", 1) + .1)), 44, "#ffd23f")
    c.restore()

def S_world(c, lt): v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt): phone_ui(c, lt)
def title(c):
    rrect(c, 30, 480, 1050, 790, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "YOUR PHONE NOW READS", 540, 600, 72, "#ffffff", 14); outline_text(c, "EVERY MESSAGE OUT LOUD", 540, 730, 74, "#ffd23f", 16)
PHRASES = ["Every message you get", "is read out loud now.", "At full volume.", "In front of everyone.", "It starts funny.", "Your mom texts", "about dinner,",
           "and your phone announces it", "to the whole bus.", "Then it gets worse.", "A group chat", "you forgot you were in.", "Forty messages,", "one after another,",
           "all read out loud,", "in a voice", "that never gets tired.", "In class,", "your crush finally texts back...", "and the whole room", "hears it before you do.",
           "You can't mute it.", "You can't turn it down.", "The phone just", "clears its throat", "and starts again.", "But here's the twist.", "This already exists.",
           "Real phones have a setting", "that reads your messages out loud,", "built for people", "who can't see their screens.", "So what's the first message",
           "you'd never want read out loud?"]
def build_caps():
    out, i = [], 0
    for ph in PHRASES:
        n = len(ph.split()); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        s_ = " ".join(w[0] for w in WORDS[a:b + 1]).rstrip(".,")
        c.select_font_face("Poppins", 0, 1); c.set_font_size(76); size = min(76, 76 * 820 / c.text_extents(s_)[2]); c.set_font_size(size); e = c.text_extents(s_); q = .9 + .1 * ease(cl((t - t0) / .1))
        c.save(); c.translate(540, 440); c.scale(q, q); rrect(c, -e[2] / 2 - 36, -66, e[2] / 2 + 36, 66, 32); c.set_source_rgba(.03, .03, .10, .93); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s_); c.restore(); return
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", 2.4, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z
        if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if t >= 2.4: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": CC.stills(frame, a[2:], "/tmp/ra.png")
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "readaloud", "/home/claude/readaloud_v.mp4", only)
