"""What if your phone read every message out loud? v2 REBUILD (owner 22 Dec: "same scene for 5 seconds… check every second").
HOLD RULE (LEARNINGS 50): every line is its own beat, no beat longer than ~2 s, a new action at least every 1.5 s.
Fly-through world: kitchen < BUS > bedroom > class > park > bus (loop). Bubbles always come out of the PHONE.
python3 readaloud2.py beats | still t.. | render [ONLY=a,b]"""
import sys, os, math, random
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import readaloud as RA
from readaloud import (WORDS, WT, FY, cl, kf, q6, hand, phone, waves, msg, pop_text, blush, shades, hearts, held_phone, room, ceiling,
                       divider, desk, thumb_at, caption, KIDS, ADULTS, GRANDPA, TEACHER, MUMK, HOLD, MHOLD, END)
import ctcam as CC
import side as SD
import numpy as np, cv2

# ======================================================== beats (the hold rule, checked by `python3 readaloud2.py beats`)
BEATS = [(0.0, "phone blasts MOM: love you pookie, friend leans in (frame 1)"), (0.7, "friend points + grins"), (1.25, "he clutches it to his belly, muffled"),
         (2.56, "holds it away, MAX meter, friend covers ears, bus rattles"), (3.96, "camera pans the bus, heads turn + jump one by one"), (5.52, "whole bus laughs, he cringes + sinks"),
         (6.88, "swipe: mum stirring + texting"), (7.7, "push into mum's phone: message sent"), (8.44, "swipe: his phone blasts it, he jolts"),
         (9.6, "pull wide: bus laughs, he sinks"), (10.9, "swipe: bedroom 3am, he's asleep"), (11.95, "BZZT, he jolts upright"), (12.35, "reaches over + grabs the phone"),
         (12.95, "inside the phone: THE SQUAD chat opens"), (14.0, "messages flood faster, screen shakes"), (15.0, "close on him: badge smashes 40"),
         (16.64, "bubbles fire out, he flinches at each"), (17.88, "wide: bubbles rain + pile on the bed, he droops"), (19.0, "pillow over his face, MMMPH, bubbles bonk him"),
         (20.9, "swipe: class, teacher writing"), (22.08, "two-shot: crush types + sends"), (23.2, "paper plane flies to his phone, he lights up"),
         (24.16, "his phone blasts her message"), (25.12, "wide: teacher drops chalk, class OOOOH, she blushes"), (26.4, "push to his face"),
         (26.77, "inside phone: thumb jabs MUTE, refused"), (27.92, "drags volume down, it springs back"), (29.36, "phone grows a face, looks around"),
         (30.04, "AHEM: it coughs"), (30.96, "restarts: 1/40, 2/40... bubbles burst out"), (32.1, "swipe: park, grandpa walking with cane"),
         (33.72, "he stops, phone buzzes"), (34.3, "lifts it to his ear"), (35.45, "POV: his thumb flips Read messages out loud ON"),
         (36.64, "close-up: he beams as Lily's message is read"), (37.6, "medium: he laughs, hearts"), (38.42, "second message, he laughs again"),
         (39.0, "walks on happily"), (40.64, "swipe: bus, MOM is typing"), (41.6, "friend leans over his shoulder"), (42.4, "crash zoom on the phone"), (43.2, "it blasts: back to frame 1")]

# ======================================================== layout
KIT = (-2200, -1000); BUS = (-1000, 1700); BED = (1700, 3050); CLASS = (3050, 4500); PARK = (4500, 6300)
DX = 6300 - BUS[0]; BUSB = (BUS[0] + DX, BUS[1] + DX)
SEATS = [-780, -550, -320, -90, 140, 370, 600, 830, 1060, 1290, 1520]; BOYX = -320; SFY = FY - 70
MUMX = -1550; POTX = MUMX - 194
NBX, NSX = 2230, 2230 + 440; NSFY = FY - 140; SITX = NBX + 150
TEACHX, GIRLX, CBOY, GREENX = 3320, 3560, 3850, 4140
GX0, GX1, GX2 = 4950, 5250, 5600
GRAN = dict(random_casual("mom", 55, MUM), hair=H_("#cfcfcf")); LADY = random_casual("mom", 41, MUM); SUIT = guy(2); NEWS = guy(11)
PASS = [("news", -780, True, "kid", KIDS[5]), ("red", -550, True, "kid", KIDS[2]), ("gran", 340, True, "mom", GRAN), ("suit", 600, False, "man", SUIT),
        ("buds", 830, True, "kid", KIDS[0]), ("teen", 1060, False, "kid", KIDS[1]), ("woman", 1290, True, "mom", ADULTS[0]), ("lady", 1520, True, "mom", LADY)]
CLUTCH = dict(L=(-80, 70, True), R=(-80, 70, True))
AWAY = dict(L=(20, 10, False), R=(10, 150, False))
STRAP = dict(L=(20, 10, False), R=(120, 165, False))
PAPER = dict(L=(90, -30, False), R=(90, -30, False))
PILLOW = dict(L=(140, 180, False), R=(180, 130, False))
POINT_R = dict(L=(20, 10, False), R=(88, 90, False)); POINT_L = dict(L=(88, 90, False), R=(20, 10, False))

def JY(t, t0, h, d=.5):
    u = (t - t0) / d
    return -h * 4 * u * (1 - u) if 0 < u < 1 else 0.0
def lerp_pose(a, b, u):
    u = cl(u); out = {}
    for s_ in ("L", "R"):
        A, B = a[s_], b[s_]; out[s_] = (A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, B[2] if u > .5 else A[2])
    if "legs" in b: out["legs"] = b["legs"]
    return out
SHIELD = (180, 60, True)                      # hand up beside the head (flinch / hands to ears)
GRAB = dict(L=(20, 10, False), R=(80, 20, False))
EAR = dict(L=(20, 10, False), R=(20, 180, True))
HIP = dict(L=(20, 10, False), R=(15, 30, False))

# ======================================================== camera
def boyphone(ox=0):
    h = hand("kid", ME, dict(HOLD, legs="sit"), SFY, 1.0, BOYX + ox)["R"]; return h[0] - 4, h[1] - 62
F1 = (-375, 1290, 1.8)
CAMK = [
    (0, *F1), (1.2, -375, 1290, 1.9), (1.55, -360, 1260, 1.45), (2.5, -360, 1260, 1.52), (2.75, -230, 1320, 2.6), (3.9, -230, 1320, 2.75),
    (4.15, BOYX + 420, 1250, 1.15), (5.4, 1300, 1250, 1.15), (5.8, 470, 1180, 1.5), (6.75, 470, 1180, 1.6),
    (7.25, MUMX + 40, 1270, 1.3), (7.6, MUMX + 60, 1270, 1.34), (8.0, MUMX + 162, 1250, 1.9), (8.35, MUMX + 162, 1250, 1.95),
    (8.85, -375, 1290, 1.8), (9.5, -375, 1290, 1.9), (9.8, 480, 1230, 1.05), (10.8, 60, 1230, 1.02),
    (11.4, NBX + 120, 1400, 1.25), (11.85, NBX + 120, 1400, 1.3), (12.3, SITX + 130, 1300, 1.3), (12.9, SITX + 110, 1290, 1.5),
    (15.05, SITX + 70, 1290, 1.9), (16.5, SITX + 70, 1290, 2.0), (16.95, SITX + 110, 1240, 1.3), (17.8, SITX + 110, 1230, 1.38),
    (18.2, SITX + 20, 1300, 1.02), (18.9, SITX + 20, 1300, 1.06), (19.25, SITX + 40, 1270, 1.45), (20.7, SITX + 30, 1260, 1.65),
    (21.5, 3730, 1230, 1.0), (22.0, 3730, 1230, 1.03), (22.4, GIRLX + 150, 1260, 1.75), (22.95, GIRLX + 150, 1260, 1.8), (23.45, CBOY + 120, 1260, 1.75), (24.05, CBOY + 120, 1260, 1.8),
    (24.4, CBOY, 1230, 1.25), (25.05, CBOY, 1230, 1.28), (25.4, 3730, 1230, 1.0), (26.25, 3730, 1230, 1.04), (26.7, CBOY + 60, 1280, 1.9),
    (31.85, CBOY + 60, 1280, 1.9), (32.45, GX0 + 140, 1230, 1.25), (33.55, GX1 + 20, 1230, 1.28), (33.72, GX1 + 230, 1215, 1.35), (33.9, GX1 + 70, 1200, 1.42), (34.3, GX1 + 60, 1200, 1.45), (35.4, GX1 + 70, 1170, 1.65),
    (36.5, GX1 + 40, 1110, 2.1), (37.5, GX1 + 40, 1110, 2.2), (37.85, GX1 + 170, 1220, 1.4), (38.85, GX1 + 170, 1220, 1.5), (39.05, GX1 + 420, 1230, 1.25), (40.45, GX2 + 120, 1230, 1.2),
    (41.0, BOYX + DX + 40, 1250, 1.35), (42.4, BOYX + DX + 40, 1255, 1.42), (42.85, BOYX + DX + 120, 1330, 2.3), (43.2, BOYX + DX + 120, 1330, 2.35), (43.62, -375 + DX, 1290, 1.8), (END, -375 + DX, 1290, 1.8)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        sh = 12 * math.sin(t * 47) if 2.6 < t < 3.9 else 0; shy = 8 * math.sin(t * 61) if 2.6 < t < 3.9 else 0
        return CC.View(x + 2 * math.sin(t * .9) + sh, y + 2 * math.sin(t * 1.1) + shy, max(1.0, z), 0)
CAM = Cam()

# ======================================================== sets
def bus(c, t, ox):
    x0, x1 = BUS[0] + ox, BUS[1] + ox; rat = 5 * math.sin(t * 50) if 2.6 < t < 3.9 else 0
    c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#dff1fb"))); c.rectangle(x0 - 60, -600, x1 - x0 + 120, FY + 600); c.fill(); c.set_source_rgb(*H_("#bdb7ab")); c.rectangle(x0 - 60, FY - 20, x1 - x0 + 120, 1000); c.fill()
    c.save(); c.translate(0, rat); A = Art(c, 10, OLC)
    A.shape(lambda q: rrect(q, x0 + 10, 780, x1 - 10, FY + 40, 70), H_("#d8232f")); A.shape(lambda q: rrect(q, x0 + 50, 850, x1 - 50, FY + 10, 30), H_("#f0e6d6"))
    c.save(); c.rectangle(x0 + 70, 910, x1 - x0 - 140, 300); c.clip(); c.set_source(lin(910, 1210, (0, "#8fd0ff"), (1, "#dff1fb"))); c.paint()
    for i in range(12): tx = x0 + ((i * 240 - t * 700) % (x1 - x0 + 400)) - 200; P.tree(c, tx, 1300, .42)
    c.restore()
    for k in range(9): wx = x0 + 70 + k * (x1 - x0 - 140) / 8; A.poly([(wx - 10, 910), (wx + 10, 910), (wx + 10, 1210), (wx - 10, 1210)], H_("#d8232f"), smooth=False)
    A.poly([(x0 + 70, 1205), (x1 - 70, 1205), (x1 - 70, 1230), (x0 + 70, 1230)], H_("#d8232f"), smooth=False); A.limb([(x0 + 60, 885), (x1 - 60, 885)], 10, H_("#ffd23f"))
    for hx in range(int(x0) + 120, int(x1) - 60, 130): A.limb([(hx, 885), (hx, 940)], 5, H_("#555a66")); A.ell(hx, 955, 16, 20, H_("#ffd23f"))
    for sx in SEATS:
        sx += ox; A.shape(lambda q: rrect(q, sx - 100, 1290, sx + 100, FY - 220, 24), H_("#2a6fd6")); A.shape(lambda q: rrect(q, sx - 110, FY - 250, sx + 110, FY - 190, 16), H_("#3a7fe6"))
        A.limb([(sx - 70, FY - 190), (sx - 70, FY - 10)], 14, H_("#555a66")); A.limb([(sx + 70, FY - 190), (sx + 70, FY - 10)], 14, H_("#555a66"))
    c.set_source_rgb(*H_("#7a6a5a")); c.rectangle(x0 + 50, FY - 10, x1 - x0 - 100, 20); c.fill()
    c.restore()
def kitchen(c, t):
    x0, x1 = KIT; room(c, x0, x1, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, x0, x1); P.window(c, x1 - 260, 920, 1.0)
    P.kitchen_unit(c, POTX, FY, 1.6, "#2bb5a5", width=420, hob=True, sink=False); P.fridge(c, x0 + 170, FY, 1.5)
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, POTX - 75, FY - 430, POTX + 75, FY - 330, 16), H_("#9aa0aa")); A.limb([(POTX - 95, FY - 410), (POTX + 95, FY - 410)], 10, H_("#555a66"))
    for i in range(3): u = (t * .7 + i / 3) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - u)); c.arc(POTX - 30 + i * 30, FY - 450 - 120 * u, 14 + 10 * u, 0, 6.3); c.fill()
def bedroom(c, t):
    x0, x1 = BED; room(c, x0, x1, "#2c2f5e", "#3a3d70", "#5a4a6a"); ceiling(c, x0, x1, "#15162e", lamps=False); divider(c, x0, "#2c2f5e")
    P.window(c, x0 + 260, 1000, 1.0, time="night"); P.bed(c, NBX + 20, FY, 1.6, "#7b5cff", "#ffffff", "#3fa7ff")
    A = Art(c, 8, OLC); A.poly([(NSX - 100, FY - 280), (NSX + 100, FY - 280), (NSX + 100, FY), (NSX - 100, FY)], H_("#8a5a3a"), smooth=False)
    A.poly([(NSX - 115, FY - 300), (NSX + 115, FY - 300), (NSX + 115, FY - 280), (NSX - 115, FY - 280)], H_("#a8754a"), smooth=False)
    mins = 0 if t < 17.9 else min(59, int((t - 17.9) * 2.5))
    c.new_path()
    c.set_source_rgba(.05, .05, .15, .22); c.rectangle(x0, -600, x1 - x0, 3000); c.fill()
def classroom(c, t):
    x0, x1 = CLASS; room(c, x0, x1, "#f4e3c1", "#ead3a8", "#b98a5e"); ceiling(c, x0, x1); divider(c, x0, "#2c2f5e")
    A = Art(c, 9, OLC); A.poly([(x0 + 120, 960), (x0 + 700, 960), (x0 + 700, 1300), (x0 + 120, 1300)], H_("#2f5d46"), smooth=False)
    c.set_source_rgba(1, 1, 1, .85); c.select_font_face("Poppins", 0, 1); c.set_font_size(54)
    w = min(1.0, max(0.0, (t - 21.0) / 3.0)); s_ = "2x + 3 = 11"; c.move_to(x0 + 180, 1070); c.show_text(s_[:max(1, int(len(s_) * w))]); c.new_path()
    P.wall_clock(c, x1 - 200, 1000, 1.0, 10, 2)
def park(c, t):
    x0, x1 = PARK; c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#e9f6ff"))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*H_("#7cc26a")); c.rectangle(x0, FY - 120, x1 - x0, 1000); c.fill(); c.set_source_rgb(*H_("#d9c9a8")); c.rectangle(x0, FY - 40, x1 - x0, 140); c.fill()
    for tx in (x0 + 150, x0 + 620, 5480, 5980): P.tree(c, tx, FY - 110, 1.25)
    P.bench(c, 5850, FY - 40, 1.4); divider(c, x0, "#f4e3c1")
def world(c, t, v):
    lo, hi = v.x - W / v.z - 100, v.x + W / v.z + 100
    def vis(r): return r[1] > lo and r[0] < hi
    if vis(KIT): kitchen(c, t)
    if vis(BUS): bus(c, t, 0)
    if vis(BED): bedroom(c, t)
    if vis(CLASS): classroom(c, t)
    if vis(PARK): park(c, t)
    if vis(BUSB): bus(c, t, DX)

# ======================================================== screen-space bubbles + pops
BUBS = []
def SB(wx, wy, dx, dy, who, txt, k, size=46, col="#2a6fd6", tail=True): BUBS.append(("m", wx, wy, dx, dy, who, txt, k, size, col, tail))
def SP(wx, wy, dy, txt, k, size=58, col="#ffd23f", edge="clamp"): BUBS.append(("p", wx, wy, 0, dy, txt, k, size, col, edge))
def draw_bubs(c, t):
    v = CAM(t)
    for b in BUBS:
        kind, wx, wy, dx, dy = b[:5]; sx, sy = (wx - v.x) * v.z + 540, (wy - v.y) * v.z + 960
        if not (-80 < sx < 1160 and -80 < sy < 2000): continue
        if kind == "m":
            who, txt, k, size, col, tail = b[5:]
            c.select_font_face("Poppins", 0, 1); c.set_font_size(size); w = max(c.text_extents(who)[2] if who else 0, c.text_extents(txt)[2]) + 60; h = size * 2.6 if who else size * 1.6
            bx = min(max(sx + dx, w / 2 + 24), 1056 - w / 2); by = max(sy + dy, 560 + h / 2)
            msg(c, bx, by, who, txt, k, sx if tail else None, (sy - 40) if tail else None, size, col)
        elif kind == "v":
            k = b[5]; vol_meter(c, 700, 1810, k, 1.5); continue
        else:
            txt, k, size, col, edge = b[5:]
            if edge == "skip" and not (40 < sx < 1040): continue
            pop_text(c, min(max(sx, 170), 910), max(sy + dy, 680), txt, k, size, col)

# ======================================================== little props
def newspaper(c, x, fy, sc, t, lowered):
    hl = hand("man", NEWS, dict(PAPER, legs="sit"), fy, sc, x)
    if not (hl["L"] and hl["R"]): return
    yy = (hl["L"][1] + hl["R"][1]) / 2 + (90 if lowered else 0); A = Art(c, 6, OLC)
    A.poly([(hl["L"][0] - 20, yy - 110), (hl["R"][0] + 20, yy - 110), (hl["R"][0] + 20, yy + 90), (hl["L"][0] - 20, yy + 90)], (.96, .95, .9), smooth=False)
    c.set_source_rgba(.4, .4, .45, .8); c.set_line_width(5)
    for k in range(5): c.new_path(); c.move_to(hl["L"][0] + 10, yy - 80 + k * 32); c.line_to(hl["R"][0] - 10 - (60 if k % 2 else 0), yy - 80 + k * 32); c.stroke()
    text(c, "NEWS", (hl["L"][0] + hl["R"][0]) / 2, yy - 82, 30, OLC); c.new_path()
    for s_ in ("L", "R"): A.ell(hl[s_][0], hl[s_][1] + (90 if lowered else 0), 26, 28, NEWS["skin"])
def vol_meter(c, x, y, k, sc=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(sc, sc); x, y = 0, 0; A = Art(c, 6, OLC)
    for i in range(6):
        on = k * 6 > i; h = 30 + i * 22; col = H_("#35a36a") if i < 3 else (H_("#ffd23f") if i < 5 else H_("#e23b3b"))
        A.shape(lambda q: rrect(q, x + i * 34, y - h, x + i * 34 + 24, y, 6), col if on else (.85, .85, .9))
    if k > .95: pop_text(c, x + 100, y - 190, "MAX!", min(1.0, (k - .95) * 20), 54, "#e23b3b")
    c.restore()
def waves_big(c, x, y, t):
    c.set_line_cap(1)
    for i in range(3):
        u = (t * 1.8 + i / 3) % 1; r = 70 + 230 * u; a = 1 - u
        c.new_path(); c.arc(x, y, r, -1.85, -.45); c.set_source_rgba(*OLC, a); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgba(1, .84, .2, a); c.set_line_width(11); c.stroke()
def waves_up(c, x, y, t, k=1.0):
    c.set_line_cap(1)
    for i in range(3):
        u = (t * 1.6 + i / 3) % 1; c.set_source_rgba(1, .82, .25, (1 - u) * k); c.set_line_width(9); r = 40 + 110 * u; c.new_sub_path(); c.arc(x, y + 40, r, -math.pi / 2 - .6, -math.pi / 2 + .6); c.stroke()
def plane(c, x, y, rot, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(-50, -20), (60, 0), (-50, 24), (-30, 2)], (1, 1, 1), smooth=False); A.poly([(-30, 2), (60, 0), (-10, 40)], H_("#ff9fb0"), smooth=False); c.restore()
def zz(c, x, y, t):
    c.select_font_face("Poppins", 0, 1)
    for i in range(3):
        u = (t * .7 + i / 3) % 1; c.set_font_size(36 + 22 * u); c.set_source_rgba(1, 1, 1, 1 - u); c.move_to(x + 30 * u + i * 8, y - 110 * u); c.show_text("z"); c.new_path()
GN = ("JAKE", "MIA", "SAM", "LEO", "ZOE", "MAX", "AVA", "BEN"); GT = ("who's awake", "lol", "LOL", "wait what", "send it again", "nooo", "haha", "omg", "??", "brb", "HAHAHA", "stoppp")
GC = ("#e23b3b", "#7b5cff", "#35a36a", "#2a6fd6", "#e2734a", "#c0392b", "#2bb5a5", "#7b5cff")
def unread(t):
    a, b = 13.24, 15.5
    return 0 if t < a else min(40, int((t - a) / (b - a) * 40) + 1)

# ======================================================== people
def film_phone(c, t, kind, st, X, fy_, sit, rot=1.35):
    """both hands in front of the chest, phone pointed at him (filming)"""
    pz = dict(CLUTCH, legs="sit") if sit else CLUTCH; hh = hand(kind, st, pz, fy_, 1.0, X)
    if not (hh["L"] and hh["R"]): return
    cx, cy = (hh["L"][0] + hh["R"][0]) / 2, (hh["L"][1] + hh["R"][1]) / 2 - 12
    phone(c, cx, cy, .62, rot, t, .3); A = Art(c, 6, OLC); A.ell(cx + 46, cy - 46, 9, 9, H_("#e23b3b"), ol=False)
    for s_ in ("L", "R"): A.ell(hh[s_][0], hh[s_][1], 26, 28, st["skin"])
def bus_people(c, t, ox, end=False):
    fy = FY + 20; rat = 5 * math.sin(t * 50) if 2.6 < t < 3.9 else 0
    c.save(); c.translate(0, rat)
    laugh = (not end) and (5.55 < t < 6.9 or 9.65 < t < 10.95)
    for name, x, seat, kind, st in PASS:
        X = x + ox; turned = True; t_turn = 3.96 + max(0, (x - 370)) / 1150 * 1.3
        if not end and name not in ("news", "red"): turned = t >= t_turn or t > 5.5
        if end and name not in ("news", "red"): turned = False
        exp = "happy" if laugh else ("shocked" if turned else "idle")
        jy = 0 if (end or name in ("news", "red")) else JY(t, t_turn, 60)
        lean = (-7 if (turned and not end and name not in ("news", "red") and t < 9.6) else 0)
        film = (not end) and turned and name in ("buds", "woman", "teen", "gran", "lady") and (t > t_turn + .35) and not (9.65 < t < 10.95)
        if laugh and not film: pose = POINT_R if name == "red" else dict(L=(-15, 100, False), R=(-15, 100, False))
        elif film: pose = CLUTCH
        elif name in ("suit", "teen"): pose = STRAP
        elif name in ("buds", "woman", "news") and not turned: pose = HOLD
        else: pose = P0
        if name == "suit" and laugh: pose = dict(L=(-15, 100, False), R=STRAP["R"])
        if name == "red":                                                         # the friend next to him films it
            film = False
            if end: exp, pose, lean, film = "shocked", (CLUTCH if t > 41.6 else P0), (6 if t > 43.2 else (6 * ease(cl((t - 41.6) / .3)) if t > 41.6 else 0)), t > 41.6
            elif t < .7: exp, pose, lean, film = "shocked", CLUTCH, 6, True
            elif t < 1.25: exp, pose, lean, film = "happy", CLUTCH, 6, True
            elif t < 2.56: exp, pose, lean, film = "shocked", CLUTCH, 9, True
            elif t < 3.96: exp, pose, lean = "scared", dict(L=SHIELD, R=SHIELD), -6
            elif t < 5.55: exp, pose, lean = "shocked", P0, 0
            if end and 41.0 < t < 41.6: exp = "unsure"
        hop = int(14 * abs(math.sin(t * 9 + x))) if (laugh and not film) else 0; seat = seat and kind == "kid"
        Y = (SFY if seat else fy) + jy
        if seat: A_(c, kind, st, X, Y, 1.0, t, exp, dict(pose, legs="sit"), 21 + len(name), hop=hop, lean=lean, shake=1.6 if (name == "red" and 2.56 < t < 3.96) else 0)
        else: A_(c, kind, st, X, Y, 1.0, t, exp, pose, 21 + len(name), hop=hop, lean=lean)
        if film:
            c.save(); c.translate(X, Y); c.rotate(math.radians(lean)); c.translate(-X, -Y)
            film_phone(c, t, kind, st, X, Y, seat, 1.35 if X < BOYX + ox else math.pi - 1.35); c.restore()
        if pose is HOLD: held_phone(c, t, kind, st, X, Y, HOLD, sit=seat, lit=.4)
        if laugh: SP(X, (SFY + 125 - 700) if seat else (fy - 880), 0, "hehe" if (film and t < 7) else "HAHA", (t - 5.6 - (x % 300) / 900) % 1.4, 52, edge="skip")
    c.restore()
def boy_bus(c, t, ox, end=False):
    x = BOYX + ox; rat = 5 * math.sin(t * 50) if 2.6 < t < 3.9 else 0
    c.save(); c.translate(0, rat)
    if end:
        blast = t > 43.2; exp = "shocked" if t > 42.5 else "unsure"; pose = HOLD; sink = 0; shk = 2.6 if blast else (1.2 if t > 41.0 else 0)
    elif t < 1.25: exp, pose, sink, shk = "shocked", HOLD, 0, 2.6
    elif t < 2.56: exp, pose, sink, shk = "scared", CLUTCH, 0, 3.0
    elif t < 3.96: exp, pose, sink, shk = ("scared" if t < 3.2 else "shocked"), AWAY, 0, 3.4
    elif t < 5.52: exp, pose, sink, shk = "shocked", HOLD, 0, 0
    elif t < 8.44: exp, pose, sink, shk = "unsure", HOLD, 60 * ease(cl((t - 5.6) / .4)), 0
    elif t < 9.6: exp, pose, sink, shk = "shocked", HOLD, 0, 2.0
    else: exp, pose, sink, shk = "sad", HOLD, 80 * ease(cl((t - 9.7) / .4)), 0
    jy = JY(t, 8.45, 50) if not end else 0; sink += jy
    A_(c, "kid", ME, x, SFY + sink, 1.0, t, exp, dict(pose, legs="sit"), 1, shake=shk)
    if (5.6 < t < 8.44 or t > 9.7) and not end: blush(c, x, SFY + sink + 125 - 535, 1.0)
    if pose is CLUTCH:
        hl = hand("kid", ME, dict(CLUTCH, legs="sit"), SFY, 1.0, x); px, py = (hl["L"][0] + hl["R"][0]) / 2, (hl["L"][1] + hl["R"][1]) / 2 - 10
        phone(c, px + 3 * math.sin(t * 60), py, .75, 1.3, t, .5); A = Art(c, 6, OLC)
        for s_ in ("L", "R"): A.ell(hl[s_][0], hl[s_][1], 30, 32, ME["skin"])
        waves(c, px + 60, py, t, 1.0, rmax=150)
        SB(px, py, 240, -120, "", "...pookie!!", (t - 1.4) / .2, 42)
    else:
        px, py = held_phone(c, t, "kid", ME, x, SFY + sink, pose, sit=True, thumb=False)
        if shk: pass
        big = (t < 1.25) or (end and t > 43.2)
        waves(c, px + 60, py - 20, t, 1.0 if (big or 2.56 < t < 3.96 or 8.44 < t < 9.6 or end) else 0, rmax=300 if big else (330 if 2.56 < t < 3.96 else 170))
        if big: waves_big(c, px, py - 40, t)
        if big: SB(px, py, -230, -330, "MOM", "Love you, pookie!!", 1.0 if t < 1.25 else (t - 43.2) / .2, 50, "#e23b3b")
        if 2.56 < t < 3.96: BUBS.append(("v", px, py, 0, 0, cl((t - 2.6) / .6)))
        if 8.44 < t < 10.9: SB(px, py, -230, -330, "MOM", "Dinner's ready, sweetie pie!", (t - 8.47) / .2, 46, "#e23b3b")
        if end and 41.0 < t < 43.15: SB(px, py, -230, -300, "", "MOM is typing...", (t - 41.1) / .2, 46)
    c.restore()
def people(c, t, v):
    fy = FY + 20; vx = v.x
    # ---------------- bus
    if -1100 < vx < 1800 and t < 11.5:
        bus_people(c, t, 0); boy_bus(c, t, 0)
    # ---------------- kitchen: mum stirs dinner and texts
    if -2300 < vx < -900:
        sp = dict(L=(q6(20 + 8 * math.sin(t * 7), 1), 30, False), R=MHOLD["R"])
        A_(c, "mom", MUMK, MUMX, fy, 1.0, t, "happy", sp, 12)
        hl = hand("mom", MUMK, sp, fy, 1.0, MUMX)["L"]; A = Art(c, 6, OLC)
        if hl: A.limb([(hl[0], hl[1]), (POTX + 20 * math.sin(t * 7), FY - 440)], 10, H_("#b07a45")); A.ell(hl[0], hl[1], 24, 26, MUMK["skin"])
        px, py = held_phone(c, t, "mom", MUMK, MUMX, fy, MHOLD, thumb=t < 7.75)
        if 7.1 < t < 7.75: SB(px, py, 70, 190, "", "typing...", (t - 7.1) / .2, 42)
        if t > 7.75: SB(px, py, 0, 230, "", "Dinner's ready, sweetie pie!", (t - 7.75) / .2, 46)
        if t > 8.05: SP(px, py, 360, "SENT", (t - 8.05) / 1.0, 52, "#35a36a")
    # ---------------- bedroom, 3am
    if 1600 < vx < 3000:
        bedroom_people(c, t)
    # ---------------- class
    if 2800 < vx < 4600: class_people(c, t, fy)
    # ---------------- park
    if 4400 < vx < 6400: park_people(c, t, fy)
    # ---------------- bus again (loop end)
    if vx > 6200 and t > 40:
        bus_people(c, t, DX, end=True); boy_bus(c, t, DX, end=True)
PILE = [(NBX - 420 + random.Random(i).uniform(0, 900), FY - 240 + random.Random(i * 5 + 1).uniform(-70, 230), random.Random(i * 3).uniform(-.25, .25)) for i in range(34)]
LIE = (NBX - 200, FY - 266)
def lying(c, t, exp, pose, shk=0, seed=1):
    c.save(); c.translate(LIE[0] + shk * math.sin(t * 50), LIE[1]); c.rotate(-math.pi / 2 + .1); A_(c, "kid", ME, 0, 572, 1.0, t, exp, pose, seed); c.restore()
def blanket(c, t):
    b = 5 * math.sin(t * 2); A = Art(c, 8, OLC)
    A.poly([(NBX - 110, FY - 300 - b), (NBX + 370, FY - 270), (NBX + 378, FY - 48), (NBX - 118, FY - 48)], H_("#3fa7ff"), smooth=False)
    A.poly([(NBX - 110, FY - 300 - b), (NBX - 40, FY - 298 - b), (NBX - 46, FY - 48), (NBX - 118, FY - 48)], (1, 1, 1), smooth=False)
def bedroom_people(c, t):
    x = NBX; sfy = NSFY
    # the pile (behind him) once the bubbles have rained down
    if t > 16.7:                                                                  # every message shoots out of the phone and lands on the bed
        PH = (SITX + 155, 1263)
        for i, (bx, by, r) in enumerate(PILE):
            ti = 16.7 + i * .06; u = cl((t - ti) / .45)
            if u <= 0: continue
            e = ease(u); qx, qy = PH[0] + (bx - PH[0]) * e, PH[1] + (by - PH[1]) * e - 260 * math.sin(math.pi * u)
            c.save(); c.translate(qx, qy); c.rotate(r * e); msg(c, 0, 0, GN[i % 8], GT[i % 12], 1.0, None, None, 26, GC[i % 8]); c.restore()
    asleep = t < 11.95; pil = t > 19.0; x = SITX
    rest = (SITX + 229, FY - 300 - 32)                                           # phone lying on the bedside table
    if asleep:
        lying(c, t, "sleep", dict(L=(3, 2, False), R=(3, 2, False))); blanket(c, t); SP(LIE[0] + 60, LIE[1] - 200, 0, "z z z", (t - 10.95) % 1.3, 50, "#ffffff")
        px, py, rot = rest[0], rest[1], 1.57
    else:
        # pose + expression for each beat
        if t < 12.35: exp, pose = "shocked", P0
        elif t < 12.6: exp, pose = "shocked", lerp_pose(P0, GRAB, ease((t - 12.35) / .25))         # reaches over
        elif t < 12.95: exp, pose = "shocked", lerp_pose(GRAB, HOLD, ease((t - 12.6) / .3))        # brings it up
        elif t < 16.64: exp, pose = "shocked", HOLD
        elif t < 17.88: exp, pose = "scared", dict(L=SHIELD, R=HOLD["R"])                             # flinching at every bubble
        elif t < 19.0: exp, pose = "shocked", HOLD
        else: exp, pose = "sad", dict(L=SHIELD, R=SHIELD)                                           # pillow pressed on his face
        flinch = 16.64 < t < 17.88 and ((t - 16.64) % .12) < .06
        jy = JY(t, 11.95, 70) + (8 if flinch else 0) + (JY(t, 19.0, 30, .3))
        lean = (-6 if 16.64 < t < 17.88 else (9 * math.sin((t - 19.0) * 8) if pil and t > 19.3 else 0))
        A_(c, "kid", ME, x, sfy + jy, 1.0, t, exp, dict(pose, legs="sit"), 1, lean=lean, shake=(1.5 if 15.3 < t < 16.6 else (2.0 if 16.64 < t < 17.88 else (2.6 if pil else 0))), hop=10 if pil and t > 19.3 else 0)
        hR = hand("kid", ME, dict(pose, legs="sit"), sfy + jy, 1.0, x)["R"]
        if t < 12.6:
            px, py, rot = rest[0], rest[1], 1.57
            if t > 12.35 and hR: Art(c, 6, OLC).ell(hR[0], hR[1], 28, 30, ME["skin"])
        elif t < 12.95:
            px, py, rot = hR[0] - 4 * ease((t - 12.6) / .3), hR[1] - 62 * ease((t - 12.6) / .3), 1.57 * (1 - ease((t - 12.6) / .3))
        elif not pil:
            px, py = held_phone(c, t, "kid", ME, x, sfy + jy, HOLD, sit=True, thumb=False); rot = None
        else: px, py, rot = SITX + 250, FY - 300, 1.45
        if pil:                                                                  # a squishy pillow pressed over his face
            k = ease(cl((t - 19.0) / .25)); hx, hy = x, sfy + jy + 125 - 525 - 140 * (1 - k); sq = 1 + .12 * math.sin(t * 16)
            c.save(); c.translate(x, sfy + jy); c.rotate(math.radians(lean)); c.translate(-x, -(sfy + jy))          # rocks with him
            c.save(); c.translate(hx + 2.6 * math.sin(t * 55), hy); c.scale(sq, 2 - sq); A = Art(c, 8, OLC)
            A.shape(lambda q: (q.move_to(-150, -95), q.curve_to(-50, -72, 50, -72, 150, -95), q.curve_to(128, -32, 128, 32, 152, 100),
                               q.curve_to(50, 80, -50, 80, -152, 100), q.curve_to(-128, 32, -128, -32, -150, -95), q.close_path()), H_("#cfe0ff"))
            c.set_source_rgba(.55, .62, .85, 1); c.set_line_width(5); c.new_path(); c.move_to(-90, -12); c.curve_to(-30, 6, 30, 6, 90, -12); c.stroke()
            c.set_dash([10, 8]); c.new_path(); rrect(c, -118, -62, 118, 66, 30); c.stroke(); c.set_dash([]); c.restore()
            hh = hand("kid", ME, dict(pose, legs="sit"), sfy + jy, 1.0, x); A = Art(c, 6, OLC)
            for s_ in ("L", "R"):
                if hh[s_]: A.ell(hh[s_][0], hh[s_][1], 28, 30, ME["skin"])
            c.restore()
            if t > 19.3: SP(x, hy, -170, "MMMPH!!", (t - 19.3) % 1.1, 58, "#ffffff")
            for i in range(5):                                                   # bubbles still shooting out and bonking his head
                u = (t - 19.05 - i * .33) / .55
                if 0 < u < 1:
                    bx = px + (hx - px) * u - (80 * (u - .7) if u > .7 else 0); by = py - 300 * math.sin(math.pi * min(u, .7) / .7 * .5) - 40 + (200 * (u - .7) if u > .7 else 0)
                    c.save(); c.translate(bx, by); c.rotate(.3 * math.sin(i + t * 6)); msg(c, 0, 0, GN[i % 8], GT[(i + 5) % 12], 1.0, None, None, 26, GC[i % 8]); c.restore()
    if rot is not None: phone(c, px + (4 * math.sin(t * 70) if 11.6 < t < 12.35 else 0), py, .75, rot, t, .8)
    if 11.6 < t < 12.4: waves(c, px + 60, py, t, 1.0, rmax=150); SP(px + 60, py, -380, "BZZT", (t - 11.6) / .9, 60)
    if 12.95 < t < 19.0 or pil: waves(c, px + 60, py - 20, t, 1.0, rmax=200)
    if 15.0 < t < 16.65:                                                          # unread badge smashing to 40
        n = unread(t); k = back(cl((t - 15.36) / .3), 2.2) if t > 15.36 else 1.0; bx, by = px + 50, py - 80
        c.save(); c.translate(bx, by); c.scale(.75 * (1 + .6 * (1 - min(1, k)) if t > 15.36 else .75), .75); A = Art(c, 7, OLC); A.ell(0, 0, 44, 44, H_("#e23b3b")); text(c, str(n), 0, 16, 46, (1, 1, 1)); c.new_path(); c.restore()
def class_people(c, t, fy):
    sfy = FY - 70
    # teacher writing on the board, then drops the chalk
    drop = t > 25.12
    tp = dict(L=(q6(100 + 10 * math.sin(t * 8), 1), 120, False), R=(20, 10, False)) if not drop else dict(L=(40, 100, False), R=(40, 100, False))
    A_(c, "man", TEACHER, TEACHX, fy, 1.0, t, "shocked" if drop else "idle", tp, 6, jump=60 if 25.12 < t < 25.6 else 0)
    hl = hand("man", TEACHER, tp, fy, 1.0, TEACHX)["L"]
    if not drop and hl: A = Art(c, 5, OLC); A.ell(hl[0] - 10, hl[1] - 20, 10, 16, (1, 1, 1))
    if drop and t < 25.9: A = Art(c, 5, OLC); u = cl((t - 25.12) / .5); A.ell(TEACHX - 150 + 20 * u, 1300 + 480 * u * u, 10, 16, (1, 1, 1))
    hear = t > 25.12
    # green kid
    gp = POINT_L if t > 25.35 else P0
    A_(c, "kid", KIDS[3], GREENX, sfy, 1.0, t, "happy" if t > 25.35 else ("shocked" if t > 24.2 else "idle"), dict(gp, legs="sit"), 41, hop=int(20 * abs(math.sin(t * 9))) if t > 25.35 else 0)
    desk(c, GREENX)
    # the crush
    A_(c, "kid", KIDS[4], GIRLX, sfy, 1.0, t, "happy" if hear else "smug", dict(HOLD, legs="sit"), 42, hop=int(14 * abs(math.sin(t * 8))) if hear else 0)
    desk(c, GIRLX); gpx, gpy = held_phone(c, t, "kid", KIDS[4], GIRLX, sfy, HOLD, sit=True, thumb=21.3 < t < 22.95, lit=.6)
    if hear: blush(c, GIRLX, sfy + 125 - 535, cl((t - 25.12) / .3))
    if 22.25 < t < 23.0: SB(gpx, gpy, 120, -380, "", "hey :) wanna hang out?", (t - 22.25) / .2, 44)
    # the boy
    lit = t > 23.45
    exp = "idle" if t < 23.45 else ("happy" if t < 24.16 else ("shocked" if t < 25.12 else "sad"))
    A_(c, "kid", ME, CBOY, sfy, 1.0, t, exp, dict(HOLD, legs="sit"), 1, jump=50 if 24.16 < t < 24.55 else 0)
    desk(c, CBOY); px, py = held_phone(c, t, "kid", ME, CBOY, sfy, HOLD, sit=True, thumb=t < 23.4)
    if 22.95 < t < 23.5:                                                          # the paper plane
        u = ease(cl((t - 22.95) / .5)); ax, ay, bx, by = gpx, gpy - 60, px, py - 60
        plane(c, ax + (bx - ax) * u, ay + (by - ay) * u - 300 * math.sin(math.pi * u), math.pi + .3 * math.cos(math.pi * u), .9)
    if 23.45 < t < 24.16: SP(px - 120, py, -230, "!", (t - 23.45) / .6, 80)
    if 24.16 < t < 25.45:
        waves_up(c, px, py - 110, t, 1.0)
        SB(px, py, 40, -300, "CRUSH", "hey :) wanna hang out?", (t - 24.18) / .2, 46, "#e23b3b")
    if hear: blush(c, CBOY, sfy + 125 - 535, 1.0)
    if t > 25.3:
        for i, (hx, hy) in enumerate(((GREENX, sfy + 125 - 700), (TEACHX, fy - 960))): SP(hx, hy, 0, "OOOOH!", (t - 25.3 - i * .3) % 1.4, 56)
def park_people(c, t, fy):
    st = GRANDPA
    if t < 33.72 or t > 39.0:                                                     # walking (side view) with a cane
        a, b, ta, tb = (GX0, GX1, 32.0, 33.72) if t < 33.72 else (GX1, GX2, 39.0, 40.7)
        u = cl((t - ta) / (tb - ta)); x = a + (b - a) * u; per, spd = SD.gait("man", st, "walk")
        SD.draw(c, "man", dict(st, c_ear=True), x, abs(x) / spd, "walk", "happy", fy)
        sw = 40 * math.sin(t * 6); A = Art(c, 7, OLC); hx, hy = x + 70, fy - 440
        A.limb([(hx, hy), (hx + 120 + sw, FY + 10)], 12, (1, 1, 1)); A.limb([(hx + (120 + sw) * .88, hy + (FY + 10 - hy) * .88), (hx + 120 + sw, FY + 10)], 12, H_("#e23b3b")); A.ell(hx, hy, 22, 24, st["skin"])
        A = Art(c, 6, OLC); A.limb([(x + 28, fy - 726), (x - 12, fy - 712)], 6, H_("#1d1b33")); A.shape(lambda q: rrect(q, x + 24, fy - 744, x + 80, fy - 704, 10), H_("#1d1b33"))
        return
    x = GX1; laugh = 37.6 < t < 38.4 or 38.45 < t < 39.0
    k = ease(cl((t - 34.3) / .45)); pose = lerp_pose(HIP, EAR, k)                  # one arm: lifts the phone to his ear
    exp = "happy" if t < 34.3 or t > 36.7 else "idle"
    A_(c, "man", st, x, fy, 1.0, t, exp, pose, 14, hop=int(16 * abs(math.sin(t * 9))) if laugh else 0)
    hl = hand("man", st, pose, fy, 1.0, x)["L"]; A = Art(c, 7, OLC)
    if hl:
        tipx = hl[0] - 90; A.limb([(hl[0], hl[1]), (tipx, FY + 10)], 12, (1, 1, 1)); A.limb([(hl[0] + (tipx - hl[0]) * .88, hl[1] + (FY + 10 - hl[1]) * .88), (tipx, FY + 10)], 12, H_("#e23b3b"))
        A.ell(hl[0], hl[1], 24, 26, st["skin"])
    shades(c, x, fy - 752)
    hp = hand("man", st, pose, fy, 1.0, x)["R"]; px, py, rot = hp[0] - 4, hp[1] - 62, -.12 * k
    phone(c, px + (4 * math.sin(t * 70) if 33.8 < t < 34.3 else 0), py, .75 - .1 * k, rot, t, .6); A = Art(c, 6, OLC)
    A.ell(hp[0] + 2, hp[1] - 8, 28, 32, st["skin"])
    if 33.8 < t < 34.4: SP(px + 160, py, -120, "BZZT", (t - 33.8) / .6, 60)
    if t > 34.3: waves(c, px + 50, py, t, .9, rmax=110)
    if 36.64 < t < 38.4: SB(px, py, 250, 330, "LILY", "Happy birthday, Grandpa!", min((t - 36.66) / .2, (38.4 - t) / .1), 40, "#35a36a")
    if t > 38.42: SB(px, py, 250, 330, "LILY", "Cake at 4! Don't be late!", (t - 38.42) / .2, 40, "#35a36a")
    if t > 36.9: hearts(c, x - 170, fy - 830, ((t - 36.9) % 1.3) * 1.3)

# ======================================================== screen-space: the phone screens
def big_phone(c, cx, cy, s, rot):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(s, s); A = Art(c, 12, OLC)
    A.shape(lambda q: rrect(q, -320, -580, 320, 580, 70), H_("#2a2d3a")); A.shape(lambda q: rrect(q, -285, -520, 285, 520, 40), H_("#eef6ff"), ol=False)
    A.shape(lambda q: rrect(q, -60, -562, 60, -544, 9), H_("#1a1c26"), ol=False)
def chat_ui(c, t):
    k = min(cl((t - 12.95) / .2), cl((14.98 - t) / .15))
    if k <= 0: return
    c.save(); c.set_source(lin(0, 1920, (0, "#141632"), (1, "#2b2f63"))); c.paint_with_alpha(k)
    shk = 6 * math.sin(t * 60) * cl((t - 14.0) / .3) if t > 14.0 else 0
    big_phone(c, 540 + shk, 1160, (.78 + .22 * ease(k)) * (1 + .04 * cl((t - 14.0) / 1.0)), .02 * math.sin(t * 30) * cl((t - 14.0) / .3))
    c.save(); rrect(c, -285, -520, 285, 520, 40); c.clip()
    c.set_source_rgb(*H_("#2a6fd6")); c.rectangle(-285, -520, 570, 120); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(40); c.set_source_rgb(1, 1, 1); c.move_to(-250, -450); c.show_text("THE SQUAD"); c.new_path()
    c.set_font_size(26); c.move_to(-250, -415); c.show_text("48 members"); c.new_path()
    c.set_source_rgb(*H_("#ffd23f")); c.rectangle(-285, -400, 570, 58); c.fill(); c.set_source_rgb(*OLC); c.set_font_size(28); e = c.text_extents("READING EVERY MESSAGE OUT LOUD"); c.move_to(-e[2] / 2, -362); c.show_text("READING EVERY MESSAGE OUT LOUD"); c.new_path()
    n = unread(t); lat = 13.24 + (n - 1) * (15.5 - 13.24) / 40 if n else 13.24; slide = 1 - ease(cl((t - lat) / .12))
    for j in range(min(n, 8)):
        i = n - 1 - j; yy = 430 - j * 100 + 100 * slide
        if yy < -300: continue
        c.save(); c.translate(-60 + (i % 2) * 120, yy); msg(c, 0, 0, GN[i % 8], GT[i % 12], 1.0, None, None, 34, GC[i % 8]); c.restore()
    c.restore()
    if n:
        bk = back(cl((t - lat) / .2), 2.0); c.save(); c.translate(280, -540); c.scale(.8 + .2 * bk, .8 + .2 * bk); A = Art(c, 8, OLC); A.ell(0, 0, 70, 70, H_("#e23b3b")); text(c, str(n), 0, 24, 66, (1, 1, 1)); c.new_path(); c.restore()
    c.restore(); c.restore()
def mute_ui(c, t):
    k = min(cl((t - 26.6) / .2), cl((32.1 - t) / .2))
    if k <= 0: return
    c.save(); c.set_source(lin(0, 1920, (0, "#141632"), (1, "#2b2f63"))); c.paint_with_alpha(k)
    if t < 27.92: s, cx, cy, rot = 1.0, 540, 1100, 0
    elif t < 29.36: s, cx, cy, rot = 1.06, 540, 1180, 0                           # a touch closer on the slider
    elif t < 30.96: s, cx, cy, rot = 1.05, 540, 1110, (.06 * math.sin(t * 3) if t < 30.04 else .12 * math.sin((t - 30.04) * 30) * max(0, 1 - (t - 30.04) / .5))
    else: s, cx, cy, rot = 1.0 + .04 * math.sin(t * 40), 540 + 8 * math.sin(t * 50), 1110, 0
    s *= .8 + .2 * ease(k)
    big_phone(c, cx, cy, s, rot); c.select_font_face("Poppins", 0, 1)
    if t < 29.36:
        tap = 27.2 < t < 27.6; refused = t > 27.55; shx = 16 * math.sin(t * 60) if 27.55 < t < 27.95 else 0
        A = Art(c, 10, OLC); A.shape(lambda q: rrect(q, -220 + shx, -400, 220 + shx, -230, 40), H_("#e23b3b") if not tap else H_("#b02a2a"))
        c.set_source_rgb(1, 1, 1); c.set_font_size(80); e = c.text_extents("MUTE"); c.move_to(-e[2] / 2 + shx, -285); c.show_text("MUTE"); c.new_path()
        if refused:
            c.set_source_rgb(*OLC); c.set_line_width(16); c.new_path(); c.move_to(-240 + shx, -420); c.line_to(240 + shx, -210); c.stroke()
            pop_text(c, 0, -480, "NOT ALLOWED", (t - 27.55) / .6 if t < 28.1 else 1.0, 46, "#e23b3b")
        if t > 27.85:
            c.set_source_rgb(*OLC); c.set_font_size(48); c.move_to(-230, 0); c.show_text("VOLUME"); c.new_path()
            c.set_source_rgb(*H_("#c0392b")); c.set_font_size(52); c.move_to(110, 0); c.show_text("MAX"); c.new_path()
            dragging = 28.1 < t < 28.6 or 28.95 < t < 29.2
            if 28.1 < t < 28.6: pos = 1 - .85 * ease((t - 28.1) / .5)
            elif 28.6 <= t < 28.95: u = (t - 28.6) / .35; pos = .15 + .85 * back(u, 2.2)
            elif 28.95 <= t < 29.2: pos = 1 - .7 * ease((t - 28.95) / .25)
            elif t >= 29.2: u = cl((t - 29.2) / .2); pos = .3 + .7 * back(u, 2.2)
            else: pos = 1.0
            A.shape(lambda q: rrect(q, -230, 60, 230, 104, 22), H_("#c4cfdb")); A.shape(lambda q: rrect(q, -230, 60, -230 + 460 * min(1, pos), 104, 22), H_("#2a6fd6"), ol=False)
            A.ell(-230 + 460 * min(1.05, pos), 82, 42, 42, (1, 1, 1))
            if pos > .98 and not dragging and t > 28.65: pop_text(c, 0, 240, "BOING!", (t - (28.6 if t < 28.95 else 29.2)) / .6, 54, "#2a6fd6")
            if dragging: thumb_at(c, -230 + 460 * pos, 92)
        if tap: thumb_at(c, 150, -300 + 10 * math.sin((t - 27.2) / .4 * math.pi))
    elif t < 30.96:
        look = math.sin(t * 4) * 30 if t < 30.04 else 0
        A = Art(c, 10, OLC)
        for dx in (-110, 110): A.ell(dx, -160, 62, 74, (1, 1, 1)); A.ell(dx + look, -150 + (10 if t > 30.04 else 0), 28, 32, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(14); brow = -40 if t > 30.04 else 0
        c.new_path(); c.move_to(-170, -260 + brow); c.line_to(-60, -240 + brow); c.move_to(170, -260 + brow); c.line_to(60, -240 + brow); c.stroke()
        if t < 30.04: A.shape(lambda q: (q.move_to(-80, 80), q.curve_to(-30, 110, 30, 110, 80, 80)), None) if False else (c.new_path(), c.move_to(-80, 90), c.curve_to(-30, 120, 30, 120, 80, 90), c.stroke())
        else:
            mo = .5 + .5 * abs(math.sin((t - 30.04) * 14)); A.ell(0, 100, 90, 40 + 50 * mo, H_("#c0392b"))
            pop_text(c, 0, -400, "AHEM.", (t - 30.04) / .8 if t < 30.6 else 1.0, 110, "#ffffff")
            for i in range(3):
                u = cl((t - 30.1 - i * .1) / .5)
                if 0 < u < 1: c.set_source_rgba(.85, .85, .9, 1 - u); c.new_path(); c.arc(-60 + i * 60 + 80 * u * (i - 1), 170 + 120 * u, 30 + 30 * u, 0, 6.3); c.fill()
    else:
        n = min(40, 1 + int((t - 30.96) * 9))
        c.set_source_rgb(*OLC); c.set_font_size(64); e = c.text_extents("READING ALL 40"); c.move_to(-e[2] / 2, -380); c.show_text("READING ALL 40"); c.new_path()
        e = c.text_extents("AGAIN..."); c.move_to(-e[2] / 2, -300); c.show_text("AGAIN..."); c.new_path()
        c.set_source_rgb(*H_("#e23b3b")); c.set_font_size(150); s_ = "%d/40" % n; e = c.text_extents(s_); c.move_to(-e[2] / 2, 0); c.show_text(s_); c.new_path()
        for j in range(min(n, 3)):                                                # the same messages, all over again
            i = n - 1 - j; c.save(); c.translate(-50 + (i % 2) * 100, 420 - j * 110 + 110 * (1 - ease(cl((t - 30.96 - (n - 1) / 9) / .1)))); msg(c, 0, 0, GN[i % 8], GT[i % 12], 1.0, None, None, 36, GC[i % 8]); c.restore()
    c.restore()
    c.restore()
def thumb2(c, x, y, skin, sleeve):
    A = Art(c, 8, OLC); px_, py_ = x + 70, y + 190
    A.limb([(px_ + 40, py_ + 60), (px_ + 260, py_ + 1200)], 120, sleeve); A.ell(px_ + 20, py_ + 40, 92, 108, skin)
    for j in range(3): c.set_source_rgb(*OLC); c.set_line_width(5); c.new_path(); c.arc(px_ - 50 + j * 4, py_ + 10 + j * 38, 26, 1.2, 4.4); c.stroke()
    A.limb([(px_ - 20, py_ - 40), (x, y)], 44, skin); A.ell(x, y, 24, 22, H_("#f7d9c4"), ol=False)
def settings_ui(c, t):
    """POV: his phone's Accessibility settings, his thumb flips 'Read messages out loud' ON"""
    k = min(cl((t - 35.45) / .2), cl((36.64 - t) / .15))
    if k <= 0: return
    c.save(); c.set_source(lin(0, 1920, (0, "#bfe3ff"), (1, "#e9f6ff"))); c.paint_with_alpha(k)
    big_phone(c, 540, 1180, .8 + .2 * ease(k), 0); c.select_font_face("Poppins", 0, 1)
    c.set_source_rgb(*H_("#2a6fd6")); c.set_font_size(34); c.move_to(-250, -440); c.show_text("< Settings"); c.new_path()
    c.set_source_rgb(*OLC); c.set_font_size(58); c.move_to(-250, -360); c.show_text("Accessibility"); c.new_path()
    on = ease(cl((t - 36.2) / .2)); A = Art(c, 7, OLC)
    rows = ("VoiceOver", "Zoom", "Spoken Content", "Read messages out loud", "Larger Text")
    for i, r in enumerate(rows):
        y0 = -270 + i * 130; hi = i == 3
        A.shape(lambda q, y0=y0: rrect(q, -260, y0, 260, y0 + 110, 22), H_("#fff7d6") if hi else (1, 1, 1))
        c.set_source_rgb(*OLC); c.set_font_size(34 if not hi else 32)
        if hi: c.move_to(-235, y0 + 48); c.show_text("Read messages"); c.move_to(-235, y0 + 88); c.show_text("out loud")
        else: c.move_to(-235, y0 + 68); c.show_text(r)
        c.new_path()
        if hi:
            A.shape(lambda q: rrect(q, 110, y0 + 25, 230, y0 + 85, 30), (.6 + (.2 - .6) * on, .63 + (.72 - .63) * on, .68 + (.35 - .68) * on)); A.ell(140 + 60 * on, y0 + 55, 26, 26, (1, 1, 1))
        else: c.set_source_rgb(.6, .62, .7); c.set_font_size(40); c.move_to(200, y0 + 70); c.show_text(">"); c.new_path()
    if on > .5: c.set_source_rgb(1, 1, 1); c.set_font_size(26); c.move_to(118, 120 + 64); c.show_text("ON"); c.new_path()
    tt = (t - 35.75) / .45                                                        # his thumb comes in and taps the switch
    if tt > 0: thumb2(c, 170 + 60 * on, -270 + 3 * 130 + 55 + 200 * max(0, 1 - ease(min(1, tt))), GRANDPA["skin"], GRANDPA["top"])
    c.restore(); c.restore()
def S_world(c, lt): BUBS.clear(); v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt): draw_bubs(c, lt); chat_ui(c, lt); mute_ui(c, lt); settings_ui(c, lt)
def title(c):
    rrect(c, 30, 230, 1050, 520, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "YOUR PHONE NOW READS", 540, 350, 72, "#ffffff", 14); outline_text(c, "EVERY MESSAGE OUT LOUD", 540, 470, 74, "#ffd23f", 16)
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", 2.58, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z
        if sp > 25 and not (12.98 < t < 14.95 or 26.8 < t < 31.9): img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if t >= 2.58: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "beats":
        bad = 0
        for (t0, d), (t1, _) in zip(BEATS, BEATS[1:] + [(END, "")]):
            flag = "  <-- TOO LONG" if t1 - t0 > 2.05 else ""; bad += bool(flag); print(f"{t0:5.2f}-{t1:5.2f} ({t1 - t0:3.1f}s) {d}{flag}")
        print("longest beat %.2fs, %d too long" % (max(t1 - t0 for (t0, _), (t1, _) in zip(BEATS, BEATS[1:] + [(END, '')])), bad))
    elif a[1] == "still": CC.stills(frame, a[2:], "/tmp/rb.png")
    elif a[1] == "sheet":                                                          # bigger review stills, 6 per row
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite("/tmp/rs.png", np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "readaloud2", "/home/claude/readaloud2_v.mp4", only)
