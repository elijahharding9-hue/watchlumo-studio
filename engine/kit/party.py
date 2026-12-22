"""What If Everyone Could Hear Your Thoughts At Midnight? (owner-approved script, 22 Dec 2026). First video on the new kit
(acting / depth / capk / autocheck / punch). One house: hallway | living room | kitchen. The camera flies between them.
python3 party.py beats | sheet t.. | render [ONLY=a,b]"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
from readaloud import FY, cl, kf, blush, hearts, held_phone, room, ceiling, divider, hand, HOLD, KIDS, MUMK
from bro import guy
import ctcam as CC
import side as SD
from animals import dog
from acting import act, POSE, shadow, party_hat, fix_exp
from depth import glow, grade, punch, spotlight, crowd_fg
from capk import karaoke
from earth import tag
import numpy as np, cv2

JOB = "/home/claude/watchlumo-studio/jobs/2026-12-31-1830"; END = 66.9
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json"))]

BEATS = [(0.0, "midnight: every head turned to you, rings round your head (frame 1)"), (1.92, "push in: they can hear your thoughts"), (4.65, "New Year's Eve: pan across the packed living room"),
         (7.0, "family + half the street, dancing"), (9.56, "everyone turns to the TV: counting down"), (10.77, "TEN"), (11.67, "NINE"), (12.67, "EIGHT"), (13.42, "3, 2"), (14.40, "ONE! everyone jumps"),
         (15.45, "confetti cannons"), (17.29, "cousin: party horn"), (18.26, "horn in your ear: flinch"), (19.78, "a voice fills the room: rings"), (22.08, "it's yours: close-up shock"),
         (23.3, "memory: you trip over the dog"), (25.06, "trip! chips fly"), (26.64, "every head turns"), (28.67, "kitchen: uncle's thoughts boom"), (31.08, "the dip"), (32.49, "store tub in the bin"),
         (33.52, "aunt slowly puts her chip down"), (36.1, "hallway: best friend's thought pops"), (38.39, "phone 12:00, hand on the door"), (40.78, "you notice your crush"),
         (43.78, "brain yelling: red rings"), (45.29, "don't think about them (panic)"), (46.36, "crush reacts"), (47.85, "out loud, on repeat: everyone stares"), (49.96, "doorway: mom, softly"),
         (52.63, "height chart up the door frame"), (55.44, "room goes quiet: aww"), (57.38, "host's thought rings out"), (59.42, "clock: an hour early, hands spin back"), (62.12, "TV: 11:00 PM"),
         (63.38, "you: gulp"), (64.83, "clock races to midnight > frame 1")]

# ======================================================== layout
HALL = (-1900, 0); LIVING = (0, 2600); KITCH = (2600, 4400)
DOORX, STAIRX, DOGX = -1520, -560, -820                                   # hall: front door, stairs, dog
CLX, CLY = 900, 760; TVX, TVY = 1510, 700                                # living: wall clock, TV centre
FR = 1880; BR = 1770; BSC = .9                                                      # front row / back row feet
HX, COUX, CRX = 1300, 880, 1720                                          # hero, cousin, crush (front row)
JAMB = 2600; MOMX = 2420; UNX, AUX_, TABX, BINX = 3150, 3600, 3370, 3920   # kitchen
FRX = -1230                                                                # friend in the hall
HERO = ME; CRUSH = KIDS[4]; COUSIN = KIDS[5]; FRIEND = KIDS[1]; NBK = KIDS[0]
HOST = guy(1); UNCLE = guy(4); AUNT = dict(MUMK, top=H_("#8e5bd6")); MOM = dict(MUMK, whair="bun", top=H_("#e85d8a")); NBW = dict(MUMK, top=H_("#2bb5a5"), whair="ponytail"); NBM = guy(6); NBM2 = guy(7)
DOGST = dict(coat="#c98a4b", patch="#f3e3c8", collar="#e23b3b", size=1.0)
BACK = [("man", NBM2, 150, "#ff5a7a"), ("mom", NBW, 400, "#4fd1ff"), ("man", HOST, 1090, "#ffd23f"), ("man", NBM, 1960, "#7cff8a")]   # back row (x clear of the front row)
F1 = (1300, 1160, 1.0)
FWC = ["#ffd23f", "#ff5a7a", "#4fd1ff", "#7cff8a", "#ff9a3c", "#c79bff"]

CAMK = [(0, *F1), (1.85, 1300, 1160, 1.06), (2.1, HX, 1140, 1.76), (4.5, HX, 1140, 1.8),
        (4.75, 330, 1150, .8), (9.3, 1900, 1150, .8),                                                        # pan across the party
        (9.62, 1300, 1100, .95), (13.3, 1420, 1000, 1.15),                                                    # counting down at the TV
        (13.5, 1300, 1180, .95), (15.3, 1300, 1180, .98),                                                     # 3, 2, 1, jump
        (15.5, 1300, 1160, 1.0), (17.2, 1300, 1160, 1.04),                                                      # confetti
        (17.4, 1090, 1140, 1.8), (19.6, 1095, 1140, 1.85),                                                    # party horn
        (19.85, HX, 1140, 1.72), (21.95, HX, 1140, 1.74), (22.15, HX, 1140, 1.76), (23.15, HX, 1140, 1.8),   # voice fills the room, it's yours
        (23.38, -1060, 1250, 1.05), (24.9, -960, 1260, 1.05), (25.3, -720, 1290, 1.0), (26.5, -700, 1300, 1.02),   # memory: hallway
        (26.72, 1300, 1160, 1.0), (28.5, 1300, 1160, 1.04),                                                     # every head turns
        (28.85, 3360, 1180, 1.22), (31.0, 3370, 1180, 1.26), (31.2, UNX, 1100, 1.6), (32.35, UNX, 1100, 1.64),
        (32.6, 3860, 1150, 1.4), (33.4, 3850, 1150, 1.45), (33.65, 3680, 1120, 1.6), (35.95, 3690, 1120, 1.64),
        (36.3, FRX + 20, 1290, 1.18), (38.3, FRX, 1290, 1.22), (38.5, FRX - 40, 1280, 1.42), (40.6, FRX - 60, 1280, 1.48),   # hall: best friend
        (40.95, 1540, 1175, 1.55), (43.6, 1545, 1175, 1.58), (43.85, 1300, 1140, 1.74), (45.2, 1300, 1140, 1.76),            # crush, yelling
        (45.4, HX, 1140, 1.78), (46.25, HX, 1140, 1.82), (46.45, CRX, 1140, 1.85), (47.7, CRX, 1140, 1.88),
        (47.95, 1300, 1160, 1.0), (49.8, 1300, 1160, 1.04),                                                     # out loud, on repeat
        (50.1, 2480, 1180, 1.3), (52.5, 2490, 1180, 1.34), (52.75, 2586, 1185, 1.3), (55.3, 2586, 1175, 1.34),    # mom, height chart
        (55.55, 1300, 1160, 1.0), (57.25, 1300, 1160, 1.04),                                                    # quiet
        (57.5, 1090, 1009, 1.6), (59.3, 1090, 1005, 1.64), (59.55, 1090, 977, 1.75), (61.95, 1090, 975, 1.8),     # host, clock
        (62.25, 1480, 880, 1.3), (63.25, 1480, 880, 1.34), (63.5, HX, 1140, 1.76), (64.7, HX, 1140, 1.8),
        (64.95, 1300, 1150, 1.0), (66.05, *F1), (END, *F1)]
UIS = ()
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.7, z), 0)
CAM = Cam()

# ======================================================== helpers
BUBS = []
def SP(wx, wy, txt, k, size=64, col="#ffd23f"): BUBS.append((wx, wy, txt, k, size, col))
def draw_bubs(c, t):
    v = CAM(t)
    for wx, wy, txt, k, size, col in BUBS:
        sx, sy = (wx - v.x) * v.z + 540, (wy - v.y) * v.z + 960
        if -200 < sx < 1280 and -80 < sy < 2000: tag(c, min(max(sx, 200), 800), min(max(sy, 640), 1440), txt, k, size, col)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u, s=1.7): u -= 1; return 1 + u * u * ((s + 1) * u + s)
def head_c(kind, x, fy, sc): return (x, fy - {"kid": 540, "man": 700, "mom": 690}[kind] * sc)

def rings(c, x, y, t, t0, col="#ffd23f", rate=1.0, r0=180, grow=170, w=10, n=3, k=1.0, bars=False):
    """A thought playing out loud: signal arcs rising from the head (above it, never across a face) + optional sound bars."""
    if k <= 0 or t < t0: return
    rr, gg, bb = H_(col); glow(c, x, y - r0 - 60, 150, col, .28 * k)                # glow ABOVE the head, never over the face
    for j in range(n):
        p = ((t - t0) / rate + j / n) % 1; R_ = r0 + grow * p; al = (1 - p) ** .7 * k; lw = w * (1.5 - .6 * p)
        c.set_line_cap(1); c.new_path(); c.arc(x, y, R_, math.radians(-115), math.radians(-65))
        c.set_source_rgba(*OLC, .8 * al); c.set_line_width(lw + 8); c.stroke_preserve(); c.set_source_rgba(rr, gg, bb, al); c.set_line_width(lw); c.stroke_preserve()
        c.set_source_rgba(1, 1, 1, .55 * al); c.set_line_width(lw * .3); c.stroke()
    if bars:
        for sd in (-1, 1):
            for b in range(3):
                h = (30 + 34 * abs(math.sin(t * 11 + b * 1.7 + sd))) * k; bx = x + sd * (r0 + 28 + b * 26)
                c.set_source_rgba(rr, gg, bb, .9 * k); c.set_line_width(12); c.set_line_cap(1); c.new_path(); c.move_to(bx, y - h / 2); c.line_to(bx, y + h / 2); c.stroke()

def confetti(c, x0, x1, ytop, ybot, t, t0, n=80, seed=0):
    for i in range(n):
        u = ((t - t0) * (.32 + (i % 5) * .06) + i * .137 + seed) % 1; px = x0 + (i * 173 + seed * 97) % (x1 - x0) + 35 * math.sin(t * 3 + i); py = ytop + (ybot - ytop) * u
        c.save(); c.translate(px, py); c.rotate(t * 4 + i); c.set_source_rgb(*H_(FWC[i % 6])); c.rectangle(-12, -6, 24, 12); c.fill(); c.restore()

def burst(c, x, y, t, t0, dirn=1, n=40):
    u = t - t0
    if not 0 <= u < 1.6: return
    for i in range(n):
        a = -math.pi / 2 + dirn * (.25 + .9 * ((i * 37) % 100) / 100); sp = 900 + (i * 53) % 500
        px = x + math.cos(a) * sp * u; py = y + math.sin(a) * sp * u + 900 * u * u
        c.save(); c.translate(px, py); c.rotate(u * 9 + i); c.set_source_rgb(*H_(FWC[i % 6])); c.rectangle(-13, -7, 26, 14); c.fill(); c.restore()

def bowl(c, x, y, s=1.0, food="#f2e6c2"):
    A = Art(c, 6, OLC); A.ell(x, y - 18 * s, 92 * s, 30 * s, H_(food)); A.shape(lambda q: (q.move_to(x - 95 * s, y - 20 * s), q.curve_to(x - 85 * s, y + 50 * s, x + 85 * s, y + 50 * s, x + 95 * s, y - 20 * s), q.close_path()), H_("#e85d8a"))

def tv(c, t):
    A = Art(c, 9, OLC); x0, y0, x1, y1 = TVX - 250, TVY - 140, TVX + 250, TVY + 140
    A.shape(lambda q: rrect(q, x0 - 16, y0 - 16, x1 + 16, y1 + 16, 18), H_("#22232b"))
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip(); c.set_source_rgb(*H_("#0d1638")); c.paint()
    for i in range(5):                                                       # little fireworks on the broadcast
        ph = (t * .7 + i * .21) % 1; fx, fy_ = x0 + 60 + i * 95, y0 + 70 + (i % 2) * 50
        for k in range(10):
            a = k * .628; r = 50 * ph; c.set_source_rgba(*H_(FWC[i % 6]), 1 - ph); c.new_path(); c.arc(fx + math.cos(a) * r, fy_ + math.sin(a) * r, 5, 0, 6.3); c.fill()
    if 9.56 <= t < 14.9:
        nums = [(10.77, "10"), (11.67, "9"), (12.67, "8"), (12.95, "7"), (13.07, "6"), (13.19, "5"), (13.31, "4"), (13.42, "3"), (13.85, "2"), (14.40, "1")]
        cur = None; t0 = 0
        for ts, n in nums:
            if t >= ts: cur, t0 = n, ts
        if cur is None: text(c, "COUNTDOWN", TVX, TVY + 22, 70, H_("#ffd23f"))
        else:
            q = back(min(1.0, max(.01, (t - t0) / .18))); c.save(); c.translate(TVX, TVY); c.scale(q, q); outline_text(c, cur, 0, 70, 200, "#ffd23f", 14); c.restore()
    elif 62.12 <= t < 66.08:
        mins = 0 if t < 64.9 else min(59, int((t - 64.9) / 1.18 * 59)); text(c, "11:%02d PM" % mins, TVX, TVY + 10, 96, (1, 1, 1))
        c.set_source_rgb(*H_("#e23b3b")); c.rectangle(x0, y1 - 62, x1 - x0, 62); c.fill(); text(c, "%d MIN TO GO" % (60 - mins), TVX, y1 - 16, 44, (1, 1, 1))
    elif t >= 14.9 or t < 4.65 or t >= 66.08:
        text(c, "HAPPY", TVX, TVY - 18, 84, H_("#ffd23f")); text(c, "NEW YEAR!", TVX, TVY + 70, 84, H_("#ffd23f"))
    else:
        text(c, "NEW YEAR'S EVE", TVX, TVY + 10, 58, (1, 1, 1)); c.set_source_rgb(*H_("#e23b3b")); c.rectangle(x0 + 20, y0 + 20, 90, 40); c.fill(); text(c, "LIVE", x0 + 65, y0 + 50, 28, (1, 1, 1))
    c.restore(); c.new_path()

def clock_time(t):
    if t < 4.65 or t >= 66.08: return 12.0
    if t < 14.40: return 11 + (59 + (t - 4.65) / 9.75) / 60
    if t < 60.4: return 12 + (t - 14.40) / 3600 * 60
    if t < 61.2: return 12 - ease((t - 60.4) / .8)
    if t < 64.9: return 11.0
    return 11 + ease((t - 64.9) / 1.18)
def clock(c, t):
    h = clock_time(t); A = Art(c, 9, OLC); r = 118
    A.ell(CLX, CLY, r + 14, r + 14, H_("#b07a45")); A.ell(CLX, CLY, r, r, (1, 1, 1))
    c.set_source_rgb(*OLC)
    for k in range(12): a = k * math.pi / 6; c.new_path(); c.arc(CLX + math.sin(a) * r * .82, CLY - math.cos(a) * r * .82, 7 if k % 3 == 0 else 4, 0, 6.3); c.fill()
    hh = (h % 12) / 12 * 2 * math.pi; mm = (h % 1) * 2 * math.pi
    for ang, L, w in ((hh, r * .5, 14), (mm, r * .78, 9)):
        c.set_line_width(w); c.set_line_cap(1); c.new_path(); c.move_to(CLX, CLY); c.line_to(CLX + math.sin(ang) * L, CLY - math.cos(ang) * L); c.stroke()
    c.new_path(); c.arc(CLX, CLY, 12, 0, 6.3); c.fill()
    if (t < 4.65 or t >= 66.08 or 14.40 <= t < 15.4) and t % .5 < .3: glow(c, CLX, CLY, 220, "#ffd23f", .3)

def bunting(c, x0, x1, y):
    c.set_source_rgb(*OLC); c.set_line_width(5); c.new_path(); c.move_to(x0, y)
    for x in range(int(x0), int(x1) + 1, 40): c.line_to(x, y + 40 * math.sin((x - x0) / (x1 - x0) * math.pi))
    c.stroke(); A = Art(c, 4, OLC)
    for i, x in enumerate(range(int(x0) + 60, int(x1) - 40, 110)):
        yy = y + 40 * math.sin((x - x0) / (x1 - x0) * math.pi); A.poly([(x - 34, yy), (x + 34, yy), (x, yy + 70)], H_(FWC[i % 6]), smooth=False)
def balloons(c, x, y, t, seed=0):
    A = Art(c, 6, OLC)
    for i, (dx, dy) in enumerate(((0, 0), (-70, 60), (70, 50))):
        bx, by = x + dx + 8 * math.sin(t * 1.3 + i + seed), y + dy + 6 * math.sin(t * 1.7 + i)
        c.set_source_rgb(*OLC); c.set_line_width(3); c.new_path(); c.move_to(bx, by + 80); c.curve_to(bx + 10, by + 200, x - 10, y + 300, x, y + 380); c.stroke()
        A.ell(bx, by, 62, 78, H_(FWC[(i + seed) % 6]))

# ======================================================== sets
def hall(c, t):
    x0, x1 = HALL; room(c, x0, x1, "#cfe3d4", "#a9c9b4", "#8a6a4a"); ceiling(c, x0, x1, "#24303a")
    for x in range(int(x0) + 60, int(x1), 120): c.set_source_rgba(1, 1, 1, .12); c.rectangle(x, 360, 40, FY - 360); c.fill()     # wallpaper stripes
    P.door(c, DOORX, FY, 1.25, "#b0413e", "ajar" if t > 40.2 and t < 44 else "closed")
    A = Art(c, 7, OLC); A.limb([(-1100, 1050), (-800, 1050)], 12, H_("#8a5a30"))
    for i, (hx, col) in enumerate(((-1050, "#3a6fd6"), (-930, "#e2734a"), (-850, "#2bb5a5"))):
        A.shape(lambda q, hx=hx: rrect(q, hx - 50, 1060, hx + 50, 1330, 30), H_(col))
    P.stairs(c, STAIRX, FY, 1.0, up="right", steps=9); P.picture(c, -300, 900, 1.0, "landscape")
def living(c, t):
    x0, x1 = LIVING; room(c, x0, x1, "#f6d9a8", "#eec488", "#a8744a"); ceiling(c, x0, x1, "#2a2440")
    bunting(c, x0 + 40, x1 - 40, 540); balloons(c, 170, 900, t, 0); balloons(c, x1 - 170, 900, t, 3)
    P.window(c, 2330, 1000, 1.1, "night"); P.picture(c, 620, 900, 1.0, "landscape"); P.sofa(c, 2200, FY, 1.15, "#4f6fd6"); P.floor_lamp(c, 120, FY, 1.0)
    clock(c, t); tv(c, t)
    if 64.9 < t < 66.1: glow(c, CLX, CLY, 260, "#ffd23f", .25)
def kitchen(c, t):
    x0, x1 = KITCH; room(c, x0, x1, "#e7f1f7", "#c9dde9", "#d8d2c4"); ceiling(c, x0, x1, "#283044")
    for x in range(int(x0), int(x1), 90):
        for y in range(1300, 1520, 90): c.set_source_rgba(1, 1, 1, .5); c.rectangle(x + 4, y + 4, 82, 82); c.fill()   # tiles
    P.kitchen_unit(c, 3560, FY, 1.0, "#2bb5a5", width=1100); P.fridge(c, 4220, FY, 1.0); P.window(c, 3300, 1000, .9, "night")
    P.table(c, TABX, FY, 1.0, "#b07a45", w=280, h=150, cloth="#ffffff"); bowl(c, TABX + 60, FY - 168, .75, "#d9a441")             # chips
    A = Art(c, 7, OLC)                                                        # pedal bin with the store tub poking out
    A.shape(lambda q: rrect(q, BINX - 95, FY - 300, BINX + 95, FY - 6, 16), H_("#9aa3ad"))
    c.save(); c.translate(BINX + 95, FY - 300); c.rotate(-.9); A.shape(lambda q: rrect(q, -195, -20, 0, 10, 8), H_("#7d8690")); c.restore()
    c.save(); c.translate(BINX - 10, FY - 330); c.rotate(-.25); A.shape(lambda q: rrect(q, -80, -60, 80, 60, 14), H_("#ffffff")); A.shape(lambda q: rrect(q, -80, -60, 80, -28, 10), H_("#e23b3b"))
    text(c, "STORE", 0, 6, 32, H_("#e23b3b")); text(c, "BOUGHT", 0, 42, 32, H_("#e23b3b")); c.restore(); c.new_path()
def jamb(c, t):
    divider(c, JAMB, "#f3e3c8"); A = Art(c, 5, OLC)                           # height chart on the door frame (kitchen side)
    for i, (h, lab) in enumerate(((470, "AGE 5"), (560, "AGE 8"), (640, "AGE 11"), (720, "NOW"))):
        y = FY - h; c.set_source_rgb(*H_("#2a6fd6" if lab != "NOW" else "#e23b3b")); c.set_line_width(7); c.new_path(); c.move_to(JAMB + 56, y); c.line_to(JAMB + 120, y); c.stroke()
        if 52.0 < t < 56.0: tag(c, JAMB + 200, y + 14, lab, min(1.0, (t - 52.8 - i * .55) / .3), 46, "#ffd23f" if lab == "NOW" else "#ffffff")
def world(c, t, v):
    lo, hi = v.x - 760 / v.z, v.x + 760 / v.z
    for (a, b), fn in ((HALL, hall), (LIVING, living), (KITCH, kitchen)):
        if b > lo and a < hi: fn(c, t)
    if lo < JAMB + 300 and hi > JAMB - 300: jamb(c, t)
    if lo < 300 and hi > -300: divider(c, 0, "#f3e3c8")
    if t < 4.65 or t >= 66.08: confetti(c, 0, 2600, 380, 1750, t, 0)
    if 15.45 < t < 23.3: confetti(c, 0, 2600, 380, 1750, t, 15.45, 170, 2)
    if 15.0 <= t < 19.78:
        A = Art(c, 7, OLC)
        for cx_, d_ in ((790, 1), (1810, -1)):                                   # floor confetti cannons
            c.save(); c.translate(cx_, FR + 10); c.rotate(-d_ * .35); A.poly([(-34, 0), (34, 0), (20, -170), (-20, -170)], H_("#e23b5a"), smooth=False); A.poly([(-26, -170), (26, -170), (22, -190), (-22, -190)], H_("#ffd23f"), smooth=False); c.restore()
    if 15.45 <= t < 17.2: burst(c, 790 + 60, FR - 180, t, 15.45, 1, 110); burst(c, 1810 - 60, FR - 180, t, 15.5, -1, 110)

# ======================================================== people
def crowd_mode(t):
    if t < 4.65 or t >= 66.08: return "stare"
    if t < 9.56: return "party"
    if t < 15.45: return "count"
    if t < 19.78: return "cheer"
    if t < 26.64: return "tv"
    if 62.12 <= t < 66.08: return "tv"
    if 57.38 <= t < 62.12: return "host"
    if 55.44 <= t < 57.38: return "aww"
    return "stare"
def facing(x, tx): return "right" if tx > x else "left"
def living_people(c, t):
    m = crowd_mode(t); hxy = head_c("kid", HX, FR, 1.08); hostx = BACK[2][2]
    turned = lambda i, T: t - T >= .1 + i * .07                               # staggered head turns
    def mode_for(i):
        if m == "stare" and 26.64 <= t < 28.2 and not turned(i, 26.64): return "tv"
        if m == "stare" and t >= 66.08 and not turned(i, 66.08): return "tv"
        return m
    # back row
    for i, (kind, st, x, hat) in enumerate(BACK):
        mm = mode_for(i); vw = "back" if mm in ("count", "tv") else "front"; fc = None
        jmp = (14.40 + i * .03, 70) if 13.9 < t < 15.2 else None
        exp, pose, look, bnc = "happy", POSE["IDLE"], None, 0
        if mm == "party": pose = (POSE["WAVE"], POSE["CHEER"], POSE["HIPS"], POSE["SHRUG"])[i]; bnc = 10; look = (x + (300 if i % 2 == 0 else -300), 1000)
        elif mm == "count": pose = POSE["FIST_PUMP"] if t < 14.40 else POSE["CHEER"]
        elif mm == "cheer": pose = (POSE["CHEER"], POSE["FIST_PUMP"], POSE["WAVE"])[int(t * 1.1 + i) % 3]; bnc = 14; look = (x, 600)
        elif mm == "tv": pose = POSE["CHEER"] if t < 26.64 else POSE["IDLE"]
        elif mm == "stare":
            fc = facing(x, HX); exp = "shocked"; pose = POSE["HANDS_UP"]
            if 2.4 <= t < 4.65: pose = (POSE["CHEEKS"], POSE["HIPS"], POSE["CHEEKS"], POSE["NERVOUS"])[i]; exp = ("shocked", "smug", "shocked", "unsure")[i]
            elif 28.67 <= t < 40.78: pose = (POSE["HIPS"], POSE["NERVOUS"], POSE["HIPS"], POSE["IDLE"])[i]; exp = "unsure"
            elif 40.78 <= t < 43.78: pose = (POSE["HIPS"], POSE["NERVOUS"], POSE["HEART"], POSE["HEART"])[i]; exp = "smug"
            elif 43.78 <= t < 45.8: pose = (POSE["CHEEKS"], POSE["HANDS_UP"], POSE["CHEEKS"], POSE["SHRUG"])[i]; exp = "shocked"
            elif 45.8 <= t < 47.85: pose = (POSE["HIPS"], POSE["NERVOUS"], POSE["FISTS_UP"], POSE["HEART"])[i]; exp = "smug"
            elif 47.85 <= t < 66.08: pose = (POSE["HIPS"], POSE["SHRUG"], POSE["HIPS"], POSE["HIPS"])[i]; exp = ("happy", "smug", "happy", "unsure")[i]
        elif mm == "aww": exp = "happy"; pose = POSE["HEART"]; fc = facing(x, HX)
        elif mm == "host":
            exp = "unsure" if t < 59.42 else "shocked"; fc = facing(x, hostx) if i != 2 else None
            pose = POSE["IDLE"] if t < 59.42 else (POSE["CHEEKS"], POSE["HANDS_UP"], POSE["HIPS"], POSE["CHEEKS"])[i]
        if i == 2 and 57.38 <= t < 62.12: continue                            # the host acts on his own below
        act(c, kind, st, x, BR, BSC, t, exp, pose, seed=10 + i, jump=jmp, bounce=bnc, look_at=look if (vw == "front" and not fc) else None, hat=hat, view=vw, face=fc)
    if 57.38 <= t < 62.12:                                                     # the host's thought
        e = "happy" if t < 59.5 else ("shocked" if t < 61.3 else "scared")
        act(c, "man", HOST, hostx, BR, BSC, t, e, POSE["IDLE"] if t < 59.5 else POSE["CHEEKS"], seed=12, face="left" if t > 59.4 else None, hat="#ffd23f")
        if t < 59.5: rings(c, *head_c("man", hostx, BR, BSC), t, 57.5, "#ffd23f", .8, 150, 150)
    # front row: cousin, crush
    for i, (st, x) in enumerate(((COUSIN, COUX), (CRUSH, CRX))):
        mm = mode_for(i + 4); vw = "back" if mm in ("count", "tv") else "front"; fc = None
        exp, pose, look, bnc = "happy", POSE["IDLE"], None, 0; jmp = (14.40 + .05 * i, 85) if 13.9 < t < 15.2 else None
        up = POSE["FIST_PUMP_L"] if i == 0 else POSE["FIST_PUMP"]
        if mm == "party": pose = (POSE["WAVE_L"] if i == 0 else POSE["NERVOUS"]) if t < 7.3 else (POSE["FIST_PUMP_L"] if i == 0 else POSE["WAVE"]); bnc = 10; look = hxy if i == 1 else (x - 300, 1000)
        elif mm == "count": pose = up
        elif mm == "cheer":
            pose = up; bnc = 12; look = (x, 600)
            if i == 0 and 17.29 <= t < 19.78: pose = POSE["HEART"]; bnc = 0; fc = "right"; look = None   # turns to blow the horn
        elif mm == "tv": pose = up
        elif mm == "stare":
            fc = facing(x, HX); exp = "shocked"; pose = POSE["HANDS_UP"]
            if 2.4 <= t < 4.65: pose = (POSE["CHEEKS"], POSE["NERVOUS"])[i]
            if 28.67 <= t < 40.78: pose = (POSE["HIPS"], POSE["NERVOUS"])[i]; exp = "unsure"
            if 40.78 <= t < 66.08 and i == 0: exp = "smug" if t < 43.78 else ("shocked" if t < 47.85 else "happy"); pose = POSE["HIPS"] if t < 43.78 else POSE["CHEEKS"] if t < 47.85 else POSE["HIPS"]
            if i == 1 and 40.78 <= t < 66.08: exp = "happy" if t < 45.29 else ("shocked" if t < 47.85 else "happy"); pose = POSE["NERVOUS"] if t < 45.29 else (POSE["CHEEKS"] if t < 47.85 else POSE["HEART"])
        elif mm == "aww": exp = "happy"; pose = POSE["HEART"]; fc = facing(x, HX)
        elif mm == "host": exp = "unsure" if t < 59.42 else "shocked"; fc = facing(x, hostx); pose = POSE["IDLE"] if t < 59.42 else (POSE["CHEEKS"], POSE["HANDS_UP"])[i]
        act(c, "kid", st, x, FR, 1.08, t, exp, pose, seed=20 + i, jump=jmp, bounce=bnc, look_at=look if (vw == "front" and not fc) else None, hat=("#ff9a3c", "#c79bff")[i], view=vw, face=fc)
        if i == 0 and 17.29 <= t < 19.78: horn(c, t)
        if i == 1 and 41.0 <= t < 43.78: hearts(c, (HX + CRX) / 2, FR - 760, cl((t - 41.2) / .9))
    hero(c, t, m)

def horn(c, t):
    k = ease((t - 18.2) / .18) * (1 - ease((t - 19.3) / .25)); mx, my = COUX + 40, FR - 470 * 1.08 - 6
    L = 30 + 215 * k; ex, ey = mx + L, my - 22 * k
    c.set_line_cap(1); c.set_source_rgb(*OLC); c.set_line_width(38); c.new_path(); c.move_to(mx, my); c.line_to(ex, ey); c.stroke()
    c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(26); c.new_path(); c.move_to(mx, my); c.line_to(ex, ey); c.stroke()
    c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(26); c.set_dash([12, 14]); c.new_path(); c.move_to(mx, my); c.line_to(ex, ey); c.stroke(); c.set_dash([])
    if k < .5: c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(16); c.new_path(); c.arc(ex + 16, ey, 16, 0, 6.3); c.stroke()
    if k > .8:
        for j in range(4): a = -.6 + j * .4; c.set_source_rgba(1, 1, 1, .9); c.set_line_width(6); c.new_path(); c.move_to(ex + 20 * math.cos(a), ey + 20 * math.sin(a)); c.line_to(ex + 55 * math.cos(a), ey + 55 * math.sin(a)); c.stroke()

def hero(c, t, m):
    x, fy, sc = HX, FR, 1.08; hc = head_c("kid", x, fy, sc); vw = "front"; fc = None; exp, pose, look, bnc, jmp, shake = "happy", POSE["IDLE"], None, 0, None, 0
    if t < 4.65 or t >= 66.08: exp, pose = "shocked", (POSE["HANDS_UP"] if 2.4 <= t < 4.65 else POSE["CHEEKS"])
    elif t < 9.56: pose = POSE["FIST_PUMP"]; bnc = 10; look = (x + 300, 1000)
    elif t < 15.45: vw = "back"; pose = POSE["FIST_PUMP"]; jmp = (14.42, 90) if t > 13.9 else None
    elif t < 17.29: pose = POSE["FIST_PUMP"]; bnc = 14; look = (x, 600)
    elif t < 19.78: exp = "happy" if t < 18.35 else "shocked"; pose = POSE["FIST_PUMP"] if t < 18.35 else POSE["CHEEKS"]; shake = 1.5 if 18.35 < t < 19.4 else 0; fc = "left" if t > 18.35 else None
    elif t < 22.08: exp = "unsure"; pose = POSE["SHRUG"] if t < 21.0 else POSE["HEART"]; look = (x + 200 * math.sin(t * 2), 900)
    elif t < 26.64: exp = "shocked"; pose = POSE["CHEEKS"]
    elif t < 40.78: exp = "scared"; pose = POSE["NERVOUS"]
    elif t < 43.78: exp = "smug" if t > 41.6 else "idle"; pose = POSE["NERVOUS"]; fc = "right"
    elif t < 47.85: exp = "scared"; pose = POSE["CHEEKS"] if t < 45.8 else POSE["HANDS_UP"]; shake = 1.2
    elif t < 49.96: exp = "scared"; pose = POSE["NERVOUS"]
    elif t < 57.38: exp = "happy"; pose = POSE["HEART"] if t > 55.44 else POSE["IDLE"]
    elif t < 63.38: exp = "unsure" if t < 59.42 else "shocked"; fc = facing(x, BACK[2][2]) if t < 62.12 else None; pose = POSE["IDLE"] if t < 59.42 else (POSE["CHEEKS"] if t < 61.24 else POSE["HANDS_UP"])
    else: exp = "scared"; pose = POSE["NERVOUS"]; shake = .6
    act(c, "kid", HERO, x, fy, sc, t, exp, pose, seed=1, jump=jmp, bounce=bnc, look_at=look if (vw == "front" and not fc) else None, hat="#e23b5a", view=vw, shake=shake, face=fc)
    if vw == "front" and (40.9 < t < 49.96 or 55.44 < t < 57.38): blush(c, x, fy - 535 * sc, 1.0)
    if t < 4.65 or t >= 66.08: rings(c, *hc, t, 0 if t < 4.65 else 66.08, "#ffd23f", .9, 170, 210, 14)
    elif 20.38 <= t < 26.64: rings(c, *hc, t, 20.38, "#ffd23f", .9, 170, 210, 14, k=ease((t - 20.38) / .5))
    elif 43.78 <= t < 49.96: rings(c, *hc, t, 43.78, "#ff4d4d", .45, 170, 200, 15)
    if 47.85 <= t < 49.96: repeat_icon(c, x, fy - 1010, t)
def repeat_icon(c, x, y, t):
    k = back(min(1.0, max(.01, (t - 47.95) / .3))); c.save(); c.translate(x, y); c.scale(k, k); c.rotate(t * 5)
    c.set_source_rgb(*OLC); c.set_line_width(26); c.new_path(); c.arc(0, 0, 56, .4, 5.6); c.stroke()
    c.set_source_rgb(*H_("#ff4d4d")); c.set_line_width(14); c.new_path(); c.arc(0, 0, 56, .4, 5.6); c.stroke()
    c.new_path(); c.move_to(56 * math.cos(5.6) + 30, 56 * math.sin(5.6) - 4); c.line_to(56 * math.cos(5.6) - 22, 56 * math.sin(5.6) - 30); c.line_to(56 * math.cos(5.6) - 12, 56 * math.sin(5.6) + 30); c.close_path(); c.fill(); c.restore()

def memory(c, t):
    """23.3-26.64: you walk in with snacks, trip over the dog, chips fly."""
    fy = FY; d_exp = "happy" if t > 25.6 else "idle"; dog(c, DOGST, (DOGX + 40, fy - 4), d_exp)
    if t < 25.06:
        u = cl((t - 23.3) / 1.76); x = -1420 + 380 * u; per, spd = SD.gait("kid", HERO, "walk"); SD.draw(c, "kid", HERO, x, abs(x) / spd, "walk", "happy", fy)
        bowl(c, x + 120, fy - 430, .7, "#d9a441")
    else:
        u = t - 25.06; x = -1040 + 330 * ease(u / .4); ang = 1.25 * ease(u / .35)
        c.save(); c.translate(x, fy); c.rotate(ang); c.translate(-x, -fy); per, spd = SD.gait("kid", HERO, "walk"); SD.draw(c, "kid", HERO, x, 12.3, "walk", "shocked", fy); c.restore()
        for i in range(14):                                                    # chips fly
            a = -1.2 + i * .12; sp = 700 + (i * 61) % 300; px = x + 120 + math.cos(a) * sp * u; py = fy - 430 + math.sin(a) * sp * u + 1400 * u * u
            if py < fy: c.save(); c.translate(px, py); c.rotate(u * 8 + i); c.set_source_rgb(*H_("#d9a441")); c.new_path(); c.move_to(-16, 10); c.line_to(16, 10); c.line_to(0, -16); c.close_path(); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(3); c.stroke(); c.restore()
        bx, by = x + 120 + 500 * u, fy - 430 - 300 * u + 1300 * u * u
        if by < fy - 20: c.save(); c.translate(bx, by); c.rotate(u * 7); bowl(c, 0, 0, .7, "#d9a441"); c.restore()

def kitchen_people(c, t):
    bowl_k = 1.0
    ue = "happy" if t < 31.08 else "scared"
    act(c, "man", UNCLE, UNX, FY, 1.0, t, ue, POSE["NERVOUS"], seed=30, look_at=(UNX - 300, 1100) if t < 31.08 else (AUX_, 1100), hat="#4fd1ff", shake=.8 if 31.08 < t < 33.5 else 0)
    hp = hand("man", UNCLE, POSE["NERVOUS"], FY, 1.0, UNX); bx_ = (hp["L"][0] + hp["R"][0]) / 2; by_ = (hp["L"][1] + hp["R"][1]) / 2
    bowl(c, bx_, by_ - 10, .9, "#dfe8c8")                                     # the dip, in his hands
    if 28.8 <= t < 33.52: rings(c, *head_c("man", UNX, FY, 1.0), t, 28.8, "#ff9a3c", 1.3, 200, 280, 14)
    ch = 0.0 if t < 33.52 else ease((t - 33.6) / 2.2)                           # aunt lowers her chip, slowly
    ae = "happy" if t < 31.08 else ("unsure" if t < 33.52 else "angry")
    pl = (-30 + 65 * ch, 150 - 120 * ch, ch < .5)
    ap = dict(L=pl, R=(20, 10, False)); act(c, "mom", AUNT, AUX_, FY, 1.0, t, ae, ap, seed=31, look_at=(UNX, FY - 700) if t > 31.0 else (TABX, FY - 200), hat="#ff5a7a")
    chx, chy = hand("mom", AUNT, ap, FY, 1.0, AUX_)["L"]; A = Art(c, 4, OLC)                              # her chip
    if ch > .85:
        u = cl((ch - .85) / .15); chx, chy = chx + (TABX + 60 - chx) * u, chy + (FY - 190 - chy) * u * u
    A.poly([(chx - 26, chy - 4), (chx + 22, chy - 16), (chx + 8, chy + 26)], H_("#e0a83a"), smooth=False)
    if 50.0 <= t < 55.44 or t < 30.0 or t > 36.2: pass
def hall_people(c, t):
    if 23.3 <= t < 26.64: memory(c, t); return
    dog(c, DOGST, (DOGX + 40, FY - 4), "happy")
    if 36.1 <= t < 41.0:
        k = cl((t - 39.3) / .4)
        pose = HOLD if t < 39.3 else dict(L=(70, 90, False), R=HOLD["R"] if "R" in HOLD else (20, 10, False))
        fp = HOLD if t < 39.3 else dict(L=(55, 55, False), R=HOLD["R"])
        act(c, "kid", FRIEND, FRX, FY, 1.0, t, "smug" if t < 38.39 else "unsure", fp, seed=40, look_at=None if t < 39.3 else (DOORX, FY - 500), hat="#7cff8a")
        held_phone(c, t, "kid", FRIEND, FRX, FY, fp)
        if t > 37.13: rings(c, *head_c("kid", FRX, FY, 1.0), t, 37.13, "#4fd1ff", .5, 170, 180, k=min(1.0, (t - 37.13) / .2))
        if t > 39.5: px_, py_ = hand("kid", FRIEND, fp, FY, 1.0, FRX)["R"]; SP(px_ + 190, py_ + 40, "12:05?", min(1.0, (t - 39.5) / .3), 64, "#4fd1ff")
def mom_people(c, t):
    if 49.0 <= t < 56.0:
        act(c, "mom", MOM, MOMX, FY, 1.0, t, "happy", POSE["HEART"] if t > 52.6 else POSE["IDLE"], seed=50, look_at=(HX, 1300), hat="#ff5a7a")
        rings(c, *head_c("mom", MOMX, FY, 1.0), t, 50.4, "#ff8fc8", 1.4, 190, 160, 7, k=ease((t - 50.4) / .8))

def people(c, t, v):
    lo, hi = v.x - 760 / v.z, v.x + 760 / v.z
    if lo < 0: hall_people(c, t)
    if hi > 0 and lo < 2600: living_people(c, t)
    if hi > 2600: kitchen_people(c, t)
    if hi > 2150: mom_people(c, t)

def S_world(c, lt): BUBS.clear(); v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt): draw_bubs(c, lt)
def title(c):
    rrect(c, 30, 150, 1050, 410, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "EVERYONE CAN HEAR", 540, 260, 70, "#ffffff", 12); outline_text(c, "YOUR THOUGHTS", 540, 370, 84, "#ffd23f", 16)

# ======================================================== captions
PHRASES = ["The moment the clock hits midnight,", "everyone at the party", "can hear your thoughts.", "It's New Year's Eve.", "Your whole family", "and half the street",
           "are squeezed", "into the living room,", "counting down.", "Ten...", "nine...", "eight...", "Three, two, one!", "Confetti everywhere.", "Someone blows a party horn", "right in your ear.",
           "And then a voice", "fills the room...", "and it's yours.", "\"Please don't let anyone", "remember me tripping", "over the dog.\"", "Every single head turns.", "Then your uncle's thoughts",
           "start booming out.", "\"I didn't make this dip.", "I bought it.\"", "Your aunt slowly", "puts her chip down.", "Your best friend's thought", "pops up next.", "\"Is it rude to leave",
           "at twelve-oh-five?\"", "Then you notice your crush,", "standing right next to you.", "And your brain starts yelling,", "\"Don't think about them.", "Don't think about them.\"",
           "Out loud.", "On repeat.", "Then, softly,", "you hear your mom.", "\"I'm so proud", "of how much", "they've grown this year.\"", "The whole room goes quiet.", "And then the host's thought",
           "rings out.", "\"Wait... I set the clock", "an hour early.\"", "It's only eleven.", "So in one hour...", "when the clock", "really hits midnight..."]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = len(ph.split()); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t): return karaoke(c, t, WORDS, CAP, END, y=270)

TITLE_UNTIL = 4.6
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z
        if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        if 23.3 <= t < 26.64:                                                  # memory look: sepia-warm, soft edges, a white frame
            img = grade(img, "warm", .4); g_ = cv2.cvtColor(img[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
            sep = np.dstack([g_ * .78, g_ * .93, np.minimum(255, g_ * 1.1 + 12)]).clip(0, 255).astype(np.uint8)
            img = img.copy(); img[:, :, :3] = cv2.addWeighted(img[:, :, :3], .55, sep, .45, 0); img = np.ascontiguousarray(img)
        for T in (14.40, 26.64, 61.24): img = punch(img, t, T)
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if 23.3 <= t < 26.64: c.set_source_rgba(1, 1, 1, .9); c.set_line_width(28); rrect(c, 22, 22, 1058, 1898, 46); c.stroke()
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
        cv2.imwrite("/tmp/sp.png", np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "party", "/home/claude/party_v.mp4", only)
