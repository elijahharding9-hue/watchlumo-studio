"""Someone Is Already Living In 2027 (owner-approved script, 22 Dec 2026). Template: search.py / taller.py.
One world, the camera flies: Kiritimati at midnight > your kitchen on New Year's Eve morning > the new year rolling across cities >
Samoa and American Samoa, a day apart > count down, fly back into 2026, count down again > globe: 26 hours > your phone > Kiritimati (loop).
python3 t27.py beats | sheet t.. | render [ONLY=a,b]"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import readaloud as RA
from readaloud import FY, cl, kf, q6, hand, pop_text, blush, hearts, held_phone, room, ceiling, divider, thumb_at, HOLD, KIDS, MUMK, ADULTS
from bro import guy
import ctcam as CC
import side as SD
import numpy as np, cv2

JOB = "/home/claude/watchlumo-studio/jobs/2026-12-31-2027"; END = 53.6
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json"))]

BEATS = [(0.0, "Kiritimati at midnight: 2027 fireworks, islanders in party hats (frame 1)"), (1.6, "second burst, crowd cheers"), (3.16, "globe: a tiny island in the huge Pacific"),
         (5.7, "pin: KIRITIMATI, dive back in"), (7.09, "island clock strikes 12"), (8.32, "#1 FIRST medal"), (9.34, "fireworks fill the sky"), (10.16, "two islanders hug"),
         (10.97, "calendar flips 2026 > 2027"), (12.41, "your kitchen: 10 a.m., Dec 31, yawning"), (13.8, "14 HOURS TO GO"), (15.22, "globe: the new year sweeps west like a wave"),
         (16.9, "wave keeps rolling"), (18.59, "New Zealand: tower fireworks"), (19.58, "Australia: sails fireworks"), (20.59, "Japan: pagoda fireworks"), (21.55, "city after city, clock spins"),
         (22.9, "more cities pop"), (24.42, "record stop: two islands, date line"), (26.02, "SAMOA / AMERICAN SAMOA"), (28.33, "120 km arrow"), (30.36, "measuring"), (31.07, "calendars: JAN 1 vs DEC 31"),
         (32.93, "you count down on Samoa: 3, 2, 1"), (35.01, "hug your friends"), (36.01, "fireworks"), (37.46, "next morning: the little plane"), (38.43, "take off, 35 MIN"),
         (39.6, "crossing the date line"), (40.38, "land on American Samoa"), (41.3, "phone rewinds to DEC 31 2026"), (42.8, "night again: countdown round two"), (44.0, "fireworks AGAIN"),
         (45.24, "globe: first place to last"), (46.9, "26 HOURS counter"), (48.4, "wave all the way round"), (49.6, "26 HOURS stamp"), (50.73, "your phone: what time is it?"), (52.3, "dive into the screen > Kiritimati (loop)")]

# ======================================================== layout
ISLE = (-1800, 300); HOME = (300, 1900); CITIES = (1900, 5300); SAM = (5300, 8100)
ISX = -750; CLKX = -40; CALX = -1480                                    # Kiritimati beach, clock post, calendar sign
TBX = 1100                                                                # kitchen table
NZX, AUX, JPX = 2350, 3150, 3950; CLOCKT, WHEEL = 4560, 4930                            # cities
SAMX, DLX, AMSX = 5900, 6500, 7100                                        # Samoa island, date line, American Samoa island
ISL_W = 480
ME2 = ME
LOCAL1 = guy(3, moutfit="tee", top=H_("#e2734a")); LOCAL2 = dict(MUMK, top=H_("#2bb5a5")); LKID = dict(KIDS[2], top=H_("#ffd23f"))
FRIENDS = (KIDS[1], KIDS[5])

# ======================================================== camera
F1 = (ISX, 1150, 1.0)
CAMK = [
    (0, *F1), (1.45, ISX + 15, 1140, 1.05), (1.62, ISX + 20, 1080, 1.15), (3.0, ISX + 20, 1070, 1.16),
    (3.16, ISX, 1100, 1.1), (6.95, ISX, 1100, 1.1),                                                     # globe UI 3.16-7.0
    (7.05, CLKX - 153, 930, 1.72), (8.2, CLKX - 153, 930, 1.8), (8.4, CLKX - 150, 1010, 1.5), (9.2, CLKX - 150, 1010, 1.55),
    (9.45, ISX + 100, 950, 1.0), (10.05, ISX + 120, 950, 1.04), (10.25, ISX - 105, 1000, 1.3), (10.85, ISX - 105, 1000, 1.36), (11.05, CALX + 155, 1000, 1.33), (12.2, CALX + 155, 1000, 1.38),
    (12.6, TBX, 1260, 1.38), (13.7, TBX + 20, 1250, 1.42), (13.95, TBX + 185, 1180, 1.6), (15.1, TBX + 185, 1180, 1.65),
    (15.22, TBX + 185, 1180, 1.65), (18.5, TBX + 185, 1180, 1.65), (18.52, NZX + 90, 990, 1.06),                                                   # globe UI 15.2-18.5
    (18.7, NZX + 90, 985, 1.1), (19.45, NZX + 120, 980, 1.14), (19.7, AUX, 1060, 1.1), (20.45, AUX + 40, 1050, 1.14), (20.7, JPX, 1060, 1.1), (21.45, JPX + 40, 1050, 1.14),
    (21.7, CLOCKT, 1060, 1.1), (22.6, CLOCKT + 30, 1050, 1.16), (22.85, WHEEL - 90, 1100, 1.22), (23.55, WHEEL - 70, 1090, 1.26), (23.8, 3800, 1000, .64), (24.3, 3820, 1000, .67),
    (24.55, DLX, 1200, .86), (25.9, DLX, 1200, .9), (26.1, SAMX - 20, 1280, 1.1), (27.0, SAMX + 20, 1270, 1.15), (27.25, AMSX + 20, 1280, 1.1), (28.2, AMSX - 20, 1270, 1.15),
    (28.45, DLX - 140, 1080, .64), (30.9, DLX + 140, 1130, .78), (31.15, DLX, 1150, 1.1), (32.8, DLX, 1150, 1.15),
    (33.0, SAMX + 20, 980, 1.12), (34.9, SAMX + 40, 970, 1.18), (35.1, SAMX, 1130, 1.36), (35.9, SAMX, 1130, 1.4), (36.1, SAMX, 1000, 1.0), (37.3, SAMX + 20, 1000, 1.04),
    (37.6, SAMX - 60, 1300, 1.0), (38.4, SAMX - 20, 1290, 1.04), (38.6, SAMX + 320, 1150, 1.1), (40.3, AMSX - 300, 1100, 1.1),
    (40.5, AMSX - 50, 1300, 1.2), (40.85, AMSX, 1300, 1.25), (41.25, AMSX + 120, 1180, 1.85), (42.6, AMSX + 120, 1180, 1.92),                 # phone pop 41.3-42.6
    (42.9, AMSX - 20, 980, 1.12), (43.9, AMSX, 970, 1.18), (44.1, AMSX, 1000, 1.0), (45.1, AMSX + 20, 1000, 1.04),
    (45.24, AMSX, 1000, 1.0), (50.6, AMSX, 1000, 1.0),                                                   # globe UI 45.24-50.7
    (50.73, ISX, 1150, 1.0), (END, *F1)]
UIS = ((3.16, 7.0), (15.22, 18.56), (41.3, 42.65), (45.24, 53.0))
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.7, z), 0)
CAM = Cam()

# ======================================================== helpers
BUBS = []
def SP(wx, wy, dy, txt, k, size=58, col="#ffd23f"): BUBS.append(("p", wx, wy, 0, dy, txt, k, size, col))
def draw_bubs(c, t):
    v = CAM(t)
    for kind, wx, wy, dx, dy, txt, k, size, col in BUBS:
        sx, sy = (wx - v.x) * v.z + 540, (wy - v.y) * v.z + 960
        if not (-200 < sx < 1280 and -80 < sy < 2000): continue
        if kind == "q":
            c.select_font_face("Poppins", 0, 1); c.set_font_size(size); w = c.text_extents(txt)[2] + 60; pill(c, min(max(sx, w / 2 + 20), 1060 - w / 2), max(sy + dy, 640), txt, k, size, col)
        else: pop_text(c, min(max(sx, 170), 910), max(sy + dy, 640), txt, k, size, col)
def JY(t, t0, h, d=.5):
    u = (t - t0) / d
    return -h * 4 * u * (1 - u) if 0 < u < 1 else 0.0
def kid_face(c, x, y, r, st, exp, t=0.0):
    c.save(); c.new_path(); c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*H_("#bfe3ff")); c.fill_preserve(); c.clip()
    s = r / 150; A_(c, "kid", st, x, y + 575 * s, s, t, exp, P0, 1); c.restore()
    c.new_path(); c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*OLC); c.set_line_width(max(3, r * .06)); c.stroke()
def bigtext(c, s, x, y, size, col, ol=14):
    outline_text(c, s, x, y, size, col, ol)
FWC = ["#ffd23f", "#ff5a7a", "#4fd1ff", "#7cff8a", "#ff9a3c", "#c79bff"]
def firework(c, x, y, t, t0, col, r=260, n=26):
    """rocket trail for .35 s, then a burst that falls and fades"""
    u = t - t0
    if -.35 < u < 0:
        k = 1 + u / .35; yy = y + 600 * (1 - k)
        g = cairo.LinearGradient(x, yy, x, yy + 130); g.add_color_stop_rgba(0, 1, .9, .55, .9); g.add_color_stop_rgba(1, 1, .9, .55, 0); c.set_source(g); c.set_line_width(7); c.new_path(); c.move_to(x, yy); c.line_to(x, yy + 130); c.stroke()
        c.set_source_rgba(1, .95, .7, .35); c.new_path(); c.arc(x, yy, 22, 0, 6.3); c.fill(); c.set_source_rgb(1, 1, .9); c.new_path(); c.arc(x, yy, 9, 0, 6.3); c.fill()
    if 0 <= u < 1.7:
        e = ease(min(1.0, u / .5)); fade = 1 - cl((u - .6) / 1.1); rr, gg, bb = H_(col)
        for i in range(n):
            a = i / n * 6.283; px, py = x + r * e * math.cos(a), y + r * e * math.sin(a) + 160 * u * u
            c.set_source_rgba(rr, gg, bb, fade * .35); c.set_line_width(5); c.new_path(); c.move_to(px, py); c.line_to(x + r * e * .7 * math.cos(a), y + r * e * .7 * math.sin(a) + 130 * u * u); c.stroke()
            c.set_source_rgba(rr, gg, bb, fade); c.new_path(); c.arc(px, py, 9, 0, 6.3); c.fill()
        if u < .1: c.set_source_rgba(1, 1, .9, 1 - u / .1); c.new_path(); c.arc(x, y, 16, 0, 6.3); c.fill()
def fw_loop(c, t, xs, y, per=1.3, r=230, seed=0):
    for i, x in enumerate(xs):
        ph = ((t + i * .43 + seed) % per); t0 = t - ph + .35
        firework(c, x + 40 * math.sin(i * 2.1 + seed), y + 60 * math.cos(i * 1.7 + seed), t, t0, FWC[(i + seed) % 6], r)
def hat(c, x, top, col="#e23b5a", s=1.0):
    A = Art(c, 5, OLC); A.poly([(x - 46 * s, top + 22 * s), (x + 46 * s, top + 22 * s), (x + 6 * s, top - 110 * s)], H_(col), smooth=False)
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(6 * s)
    for k in (.35, .65): c.new_path(); c.move_to(x - 46 * s * (1 - k) + 6 * s * k - 4, top + 22 * s - 132 * s * k); c.line_to(x + 46 * s * (1 - k) + 6 * s * k + 4, top + 22 * s - 132 * s * k); c.stroke()
    A.ell(x + 6 * s, top - 112 * s, 16 * s, 16 * s, H_("#ffd23f"))
def sparkler(c, hx, hy, t):
    c.set_source_rgb(*H_("#9aa3b2")); c.set_line_width(6); c.new_path(); c.move_to(hx, hy); c.line_to(hx + 40, hy - 120); c.stroke()
    for i in range(10):
        a = t * 13 + i * 2.4; d = 20 + 30 * ((t * 7 + i * .37) % 1); c.set_source_rgba(1, .95, .6, 1 - ((t * 7 + i * .37) % 1)); c.new_path(); c.arc(hx + 40 + d * math.cos(a), hy - 120 + d * math.sin(a), 5, 0, 6.3); c.fill()
    c.set_source_rgb(1, 1, .9); c.new_path(); c.arc(hx + 40, hy - 120, 12, 0, 6.3); c.fill()
def palm(c, x, gy, s=1.0, t=0.0, ld=1):
    A = Art(c, 7, OLC); lean = 60 * s * ld; A.limb([(x, gy), (x + lean * .4, gy - 250 * s), (x + lean, gy - 470 * s)], 34 * s, H_("#9a6a3a"))
    tx, ty = x + lean, gy - 470 * s; sw = .06 * math.sin(t * 1.5 + x)
    for i, a in enumerate((-2.9, -2.3, -1.6, -.9, -.3)):
        c.save(); c.translate(tx, ty); c.rotate((a if ld > 0 else -math.pi - a) + sw); A.ell(110 * s, 0, 120 * s, 30 * s, H_("#2f9e57")); c.restore()
    A.ell(tx - 10 * s, ty + 18 * s, 18 * s, 18 * s, H_("#7a4a24")); A.ell(tx + 18 * s, ty + 22 * s, 18 * s, 18 * s, H_("#7a4a24"))
def crowd_fg(c, xs, base, t, s=1.0, seed=0):
    A = Art(c, 6, OLC); col = (.11, .13, .30)
    for i, x in enumerate(xs):
        b = base - 14 * abs(math.sin(t * 5 + i * 1.7 + seed)); up = (i + seed) % 3
        for sd in (-1, 1):
            if (sd < 0 and up == 1) or (sd > 0 and up == 2): continue
            A.limb([(x + sd * 80 * s, b - 250 * s), (x + sd * 118 * s, b - 410 * s), (x + sd * 128 * s, b - 545 * s)], 34 * s, col); A.ell(x + sd * 128 * s, b - 560 * s, 30 * s, 30 * s, col)
            if up == 0 and sd < 0:
                hx, hy = x - 128 * s, b - 600 * s; A.shape(lambda q, hx=hx, hy=hy: rrect(q, hx - 26 * s, hy - 44 * s, hx + 26 * s, hy + 44 * s, 8 * s), (.15, .15, .2)); c.set_source_rgba(.6, .85, 1, .9); c.rectangle(hx - 18 * s, hy - 36 * s, 36 * s, 72 * s); c.fill()
        A.shape(lambda q, x=x, b=b: rrect(q, x - 125 * s, b - 300 * s, x + 125 * s, b + 500 * s, 90 * s), col); A.ell(x, b - 380 * s, 80 * s, 88 * s, col)
        if (i + seed) % 2 == 0: hat(c, x + 6 * s, b - 455 * s, FWC[(i + seed) % 6], .9 * s)
def night_sky(c, x0, x1, top="#0b1030", bot="#3a2a6a"):
    c.set_source(lin(-600, 1400, (0, top), (1, bot))); c.rectangle(x0, -800, x1 - x0, 3000); c.fill()
    for i in range(int((x1 - x0) / 45)):
        sx = x0 + (i * 97) % (x1 - x0); sy = -400 + (i * 61) % 1500; c.set_source_rgba(1, 1, 1, .5 + .4 * math.sin(i)); c.new_path(); c.arc(sx, sy, 2 + i % 3, 0, 6.3); c.fill()
def sea(c, x0, x1, t, y=1320, col="#1d4f8f"):
    c.set_source_rgb(*H_(col)); c.rectangle(x0, y, x1 - x0, 1400); c.fill()
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(5)
    for row in range(4):
        yy = y + 40 + row * 70; c.new_path()
        for xx in range(int(x0), int(x1), 40): c.line_to(xx, yy + 10 * math.sin(xx * .02 + t * 2 + row))
        c.stroke()

# ======================================================== sets
def isle(c, t):
    x0, x1 = ISLE; night_sky(c, x0, x1); sea(c, x0, x1, t)
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, x0 - 40, 1560, x1 + 40, 2600, 0), H_("#e9cf94"), ol=False)
    for px in (x0 + 180, ISX - 520, ISX + 560, x1 - 160): palm(c, px, 1640, 1.15, t)
    # fireworks over the island; frame 1 / loop shows a giant 2027
    f1 = t < 3.16 or t > 50.7
    if f1 or 9.3 < t < 10.2:
        fw_loop(c, t, [ISX - 420, ISX + 430, ISX - 190, ISX + 230, ISX + 20], 600, 1.1, 290)
        for i in range(70):
            u = (t * (.35 + (i % 5) * .06) + i * .137) % 1; cx_ = ISX - 560 + (i * 173) % 1120 + 30 * math.sin(t * 3 + i); cy_ = 450 + 1150 * u
            c.save(); c.translate(cx_, cy_); c.rotate(t * 4 + i); c.set_source_rgb(*H_(FWC[i % 6])); c.rectangle(-11, -6, 22, 12); c.fill(); c.restore()
        g = .85 + .15 * math.sin(t * 6)
        if not 50.6 < t < 52.55: bigtext(c, "2027", ISX, 715, int(205 * g) if f1 else 205, "#ffd23f", 16)
    elif 3.0 < t < 15: fw_loop(c, t, [ISX - 300, ISX + 300, CLKX + 200], 520, 1.4, 200, 3)
    if f1: return                                                                 # frame 1 / loop: just the party (clock + calendar come later)
    # clock post
    A.shape(lambda q: rrect(q, CLKX - 16, 900, CLKX + 16, 1640, 6), H_("#5a6070")); A.ell(CLKX, 860, 120, 120, H_("#fff6e6"))
    sweep = ease(cl((t - 7.2) / .7)); m = -math.pi / 2 - .6 * (1 - sweep) if t < 9 else -math.pi / 2
    c.set_source_rgb(*OLC); c.set_line_width(12); c.new_path(); c.move_to(CLKX, 860); c.line_to(CLKX + 80 * math.cos(m), 860 + 80 * math.sin(m)); c.stroke()
    c.set_line_width(16); c.new_path(); c.move_to(CLKX, 860); c.line_to(CLKX + 55 * math.cos(m - .02 * (1 - sweep)), 860 + 55 * math.sin(m - .02 * (1 - sweep))); c.stroke()
    for i in range(12): a = i * .5236; c.set_line_width(6); c.new_path(); c.move_to(CLKX + 100 * math.cos(a), 860 + 100 * math.sin(a)); c.line_to(CLKX + 110 * math.cos(a), 860 + 110 * math.sin(a)); c.stroke()
    # calendar sign
    A.shape(lambda q: rrect(q, CALX - 12, 1200, CALX + 12, 1640, 6), H_("#7a4a24")); A.shape(lambda q: rrect(q, CALX - 150, 960, CALX + 150, 1220, 18), (1, 1, 1)); A.shape(lambda q: rrect(q, CALX - 150, 960, CALX + 150, 1030, 18), H_("#e23b3b"))
    yr = "2027" if t > 11.4 or t < 3 or t > 50 else "2026"; fl = cl((t - 11.2) / .25)
    c.save(); c.translate(CALX, 1130); c.scale(1, abs(math.cos(fl * math.pi)) if 11.2 < t < 11.45 else 1); text(c, yr, 0, 40, 96, OLC); c.restore(); c.new_path()
    text(c, "JAN 1" if (t > 11.33 or t < 3 or t > 50) else "DEC 31", CALX, 1010, 38, (1, 1, 1)); c.new_path()
def home(c, t):
    x0, x1 = HOME; room(c, x0, x1, "#fff1d6", "#ffe1b0", "#c98f5e"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    P.window(c, x0 + 110, 1000, 1.05); A = Art(c, 7, OLC)
    A.shape(lambda q: rrect(q, TBX - 200, 700, TBX + 200, 990, 10), H_("#9fd6ff")); c.set_source_rgb(*OLC); c.set_line_width(10); c.new_path(); c.move_to(TBX, 700); c.line_to(TBX, 990); c.move_to(TBX - 200, 845); c.line_to(TBX + 200, 845); c.stroke()
    A.shape(lambda q: rrect(q, TBX - 760, 1390, TBX + 760, 1420, 6), H_("#b07a45")); A.shape(lambda q: rrect(q, TBX - 740, 1420, TBX + 740, 1800, 6), H_("#e8c38f"))
    for dx in range(-700, 700, 175): A.shape(lambda q, dx=dx: rrect(q, TBX + dx + 12, 1440, TBX + dx + 160, 1780, 8), H_("#f2d4a6"))
    A.shape(lambda q: rrect(q, TBX - 450, 1290, TBX - 350, 1390, 18), H_("#e23b3b")); A.limb([(TBX - 350, 1310), (TBX - 320, 1340), (TBX - 350, 1370)], 10, OLC)
    A.shape(lambda q: rrect(q, TBX + 470, 1320, TBX + 560, 1390, 10), H_("#c96b3a"))
    for a in (-.6, 0, .6): c.save(); c.translate(TBX + 515, 1320); c.rotate(a); A.ell(0, -45, 22, 48, H_("#3fa35a")); c.restore()
    cx_ = TBX - 250; A.shape(lambda q: rrect(q, cx_ - 85, 1020, cx_ + 85, 1215, 12), (1, 1, 1)); A.shape(lambda q: rrect(q, cx_ - 85, 1020, cx_ + 85, 1068, 12), H_("#e23b3b"))
    text(c, "DEC", cx_, 1057, 30, (1, 1, 1)); text(c, "31", cx_, 1180, 84, OLC); c.new_path()
    k = .55 * (1 + .25 * math.sin(math.pi * cl((t - 13.85) / .3))); c.save(); c.translate(TBX + 270, 1110); c.scale(k, k)
    c.set_source_rgb(*OLC); c.set_line_width(6); c.new_path(); c.move_to(-120, -90); c.line_to(0, -170); c.line_to(120, -90); c.stroke(); c.new_path(); c.arc(0, -172, 12, 0, 6.3); c.fill()
    A.shape(lambda q: rrect(q, -190, -90, 190, 90, 20), H_("#10142e"))
    if t < 13.85: text(c, "10:00", 0, 22, 84, H_("#4fd1ff")); text(c, "AM  DEC 31", 0, 72, 28, (1, 1, 1))
    else: sx_ = int(t - 13.85); text(c, "14:00:00" if sx_ == 0 else "13:59:%02d" % (60 - sx_), 0, 20, 64, H_("#4be08f")); text(c, "TO GO", 0, 72, 30, (1, 1, 1))
    c.restore(); c.new_path()
def cities(c, t):
    x0, x1 = CITIES; night_sky(c, x0, x1, "#0d1235", "#3b2a66"); sea(c, x0, x1, t, 1560, "#16386b")
    A = Art(c, 7, OLC)
    for i, bx in enumerate(range(x0 + 60, x1, 170)):                               # skyline
        h = 260 + 140 * ((i * 53) % 4); A.shape(lambda q, bx=bx, h=h: rrect(q, bx, 1560 - h, bx + 140, 1580, 6), H_(("#26305e", "#2e3a70", "#222a52")[i % 3]))
        for wy in range(int(1600 - h), 1530, 55):
            for wx in (bx + 28, bx + 88): c.set_source_rgba(1, .9, .5, .7 if (i + wy) % 3 else .2); c.rectangle(wx - 10, wy, 20, 26); c.fill()
    # New Zealand: a tall needle tower
    A.shape(lambda q: rrect(q, NZX - 22, 700, NZX + 22, 1580, 10), H_("#cfd6e6")); A.ell(NZX, 880, 80, 46, H_("#cfd6e6")); A.limb([(NZX, 700), (NZX, 610)], 10, H_("#cfd6e6"))
    # Australia: white sails + an arch bridge
    for i, (sx, sh) in enumerate(((AUX - 160, 300), (AUX - 30, 380), (AUX + 110, 300))): A.poly([(sx - 90, 1560), (sx + 100, 1560), (sx + 40, 1560 - sh)], H_("#f4f1ea"), smooth=False)
    # Japan: mountain + pagoda
    A.poly([(JPX - 340, 1560), (JPX - 90, 980), (JPX + 160, 1560)], H_("#5b6aa8"), smooth=False); A.poly([(JPX - 160, 1142), (JPX - 90, 980), (JPX - 20, 1142)], (1, 1, 1), smooth=False)
    # clock tower: hour after hour (hands spin)
    A.shape(lambda q: rrect(q, CLOCKT - 75, 820, CLOCKT + 75, 1580, 6), H_("#7d6a58")); A.poly([(CLOCKT - 95, 830), (CLOCKT + 95, 830), (CLOCKT, 690)], H_("#3d4470"), smooth=False)
    A.ell(CLOCKT, 920, 62, 62, H_("#fff6e6")); hs = (t - 21.3) * 9 if 21.3 < t < 22.9 else (1.6 * 9 if t >= 22.9 else 0)
    c.set_source_rgb(*OLC); c.set_line_width(9); c.new_path(); c.move_to(CLOCKT, 920); c.line_to(CLOCKT + 48 * math.sin(hs * 12), 920 - 48 * math.cos(hs * 12)); c.stroke()
    c.set_line_width(12); c.new_path(); c.move_to(CLOCKT, 920); c.line_to(CLOCKT + 32 * math.sin(hs), 920 - 32 * math.cos(hs)); c.stroke()
    # the big wheel
    c.set_source_rgb(*H_("#8a93a8")); c.set_line_width(14); c.new_path(); c.move_to(WHEEL - 150, 1580); c.line_to(WHEEL, 1260); c.line_to(WHEEL + 150, 1580); c.stroke()
    c.set_line_width(12); c.new_path(); c.arc(WHEEL, 1260, 220, 0, 6.3); c.stroke(); wa = t * .25
    for i in range(12):
        a = wa + i * .5236; c.set_line_width(4); c.new_path(); c.move_to(WHEEL, 1260); c.line_to(WHEEL + 220 * math.cos(a), 1260 + 220 * math.sin(a)); c.stroke()
        A.ell(WHEEL + 220 * math.cos(a), 1260 + 220 * math.sin(a) + 18, 20, 16, H_(FWC[i % 6]))
    for k in range(4):
        y = 1560 - 120 - k * 120; w = 220 - k * 30; A.shape(lambda q, y=y, w=w: rrect(q, JPX + 250 - w * .35, y, JPX + 250 + w * .35, y + 110, 4), H_("#c94a3a")); A.poly([(JPX + 250 - w * .7, y + 20), (JPX + 250 + w * .7, y + 20), (JPX + 250, y - 40)], H_("#2a2d3a"), smooth=False)
    c.set_source_rgb(*H_("#121838")); c.rectangle(x0, 1770, x1 - x0, 900); c.fill(); c.set_source_rgb(*H_("#8a93a8")); c.set_line_width(8); c.new_path(); c.move_to(x0, 1772); c.line_to(x1, 1772); c.stroke()
    # fireworks arrive city by city
    for cx_, t0 in ((NZX, 18.6), (AUX, 19.6), (JPX, 20.6), (CLOCKT, 21.6), (WHEEL - 60, 22.8), (WHEEL - 330, 23.2), (AUX + 250, 23.7), (JPX - 100, 23.75), (NZX + 250, 23.8)):
        if t > t0 - .4:
            for j in range(3): firework(c, cx_ - 220 + j * 220, 840 + 60 * (j % 2), t, t0 + j * .18 + .1 * ((t - t0) // 1.2) * 0 + 1.2 * ((t - t0 - j * .18) // 1.2 if t - t0 - j * .18 > 0 else 0), FWC[(j + int(cx_)) % 6], 190)
def cities_fg(c, t):
    crowd_fg(c, list(range(CITIES[0] + 150, CITIES[1], 250)), 1990, t, 1.0, 1)
def samoa(c, t):
    x0, x1 = SAM; morning = 37.4 < t < 42.7
    if morning: c.set_source(lin(-600, 1400, (0, "#7cc4ee"), (1, "#ffe1b0"))); c.rectangle(x0, -800, x1 - x0, 3000); c.fill()
    else: night_sky(c, x0, x1, "#0b1030", "#2f2a66")
    sea(c, x0, x1, t, 1320, "#2a7fc9" if morning else "#1d4f8f")
    A = Art(c, 7, OLC)
    for ix, ld in ((SAMX, -1), (AMSX, 1)):
        palm(c, ix + ld * 400, 1650, .78, t, ld)
        A.ell(ix - 60 * ld, 1650, 240, 120, H_("#2f9e57"))
        def isl(q, ix=ix): W_ = ISL_W; q.new_path(); q.move_to(ix - W_, 1760); q.curve_to(ix - W_ + 40, 1650, ix - W_ + 150, 1622, ix - W_ + 260, 1620); q.line_to(ix + W_ - 260, 1620); q.curve_to(ix + W_ - 150, 1622, ix + W_ - 40, 1650, ix + W_, 1760); q.close_path()
        A.shape(isl, H_("#e9cf94"))
        c.set_source_rgba(1, 1, 1, .85); c.set_line_width(10); c.new_path()
        for xx in range(int(ix - ISL_W - 30), int(ix + ISL_W + 31), 20): c.line_to(xx, 1758 + 7 * math.sin(xx * .05 + t * 3))
        c.stroke()
    # the date line
    c.set_source_rgba(1, .25, .25, .95); c.set_line_width(10); c.set_dash([40, 26]); c.new_path(); c.move_to(DLX, -500); c.line_to(DLX, 2600); c.stroke(); c.set_dash([])
    if not 38.43 < t < 40.6:
        c.save(); c.translate(DLX + 38, 1180); c.rotate(-math.pi / 2); text(c, "DATE LINE", 0, 0, 44, H_("#ff6b6b")); c.restore(); c.new_path()
    # runway strips
    for ix in (SAMX, AMSX):
        A.shape(lambda q, ix=ix: rrect(q, ix - 220, 1680, ix + 330, 1706, 10), H_("#8d8f9a")); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(5); c.set_dash([24, 18]); c.new_path(); c.move_to(ix - 200, 1693); c.line_to(ix + 310, 1693); c.stroke(); c.set_dash([])
    for bx, by, bs in ((DLX - 120, 1960, .9), (DLX - 900, 2090, .8)):
        bob = 10 * math.sin(t * 2.2 + bx); c.save(); c.translate(bx, by + bob); c.scale(bs, bs); c.rotate(.04 * math.sin(t * 1.7 + bx))
        A.poly([(-150, 0), (150, 0), (105, 60), (-105, 60)], H_("#c94a3a"), smooth=False); A.limb([(0, 0), (0, -260)], 10, H_("#6b4a2a")); A.poly([(8, -250), (8, -20), (130, -20)], (1, 1, 1), smooth=False); c.restore()
    if 24.4 < t < 28.4:
        k1 = min(1.0, (t - 26.02) / .3) if t > 26.02 else 0; k2 = min(1.0, (t - 26.77) / .3) if t > 26.77 else 0
        if k1 > 0: BUBS.append(("q", SAMX - 190, 1470, 0, 0, "SAMOA", k1, 52, "#ffffff"))
        if k2 > 0: BUBS.append(("q", AMSX + 210, 1470, 0, 0, "AMERICAN SAMOA", k2, 48, "#ffffff"))
    if 28.7 < t < 31.0:                                                           # ~120 km between them
        e = ease(cl((t - 28.8) / .6)); y = 1520; xa, xb = SAMX + ISL_W - 20, AMSX - ISL_W + 20; xe = xa + (xb - xa) * e
        c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(12); c.new_path(); c.move_to(xa, y); c.line_to(xe, y); c.stroke()
        for xx, d_ in ((xa, 1), (xe, -1)): c.new_path(); c.move_to(xx, y); c.line_to(xx + d_ * 46, y - 30); c.line_to(xx + d_ * 46, y + 30); c.close_path(); c.fill()
        if e > .95: BUBS.append(("q", (SAMX + AMSX) / 2, y + 120, 0, 0, "120 km", min(1.0, (t - 29.4) / .3), 70, "#ffd23f"))
    if 31.07 < t < 33.0:                                                          # a whole day apart
        for ix, d_, k0 in ((DLX - 270, "JAN 1", 31.1), (DLX + 270, "DEC 31", 31.4)):
            k = back(min(1.0, max(.01, (t - k0) / .3)), 1.6) if t > k0 else 0
            if k > 0: c.save(); c.translate(ix, 1000); c.scale(k, k); A.shape(lambda q: rrect(q, -150, -110, 150, 110, 18), (1, 1, 1)); A.shape(lambda q: rrect(q, -150, -110, 150, -50, 18), H_("#e23b3b")); text(c, d_, 0, 60, 70, OLC); c.restore(); c.new_path()
        if t > 31.9: BUBS.append(("q", DLX, 1420, 0, 0, "24 HOURS APART", min(1.0, (t - 31.9) / .3), 56, "#ffd23f"))
    for cx0, a_, b_ in ((SAMX, 34.3, 37.4), (AMSX, 43.95, 45.3)):
        if a_ < t < b_:
            for i in range(50):
                u = ((t - a_) * (.4 + (i % 5) * .07) + i * .137) % 1; px = cx0 - 520 + (i * 173) % 1040 + 30 * math.sin(t * 3 + i); py = 700 + 1000 * u
                c.save(); c.translate(px, py); c.rotate(t * 4 + i); c.set_source_rgb(*H_(FWC[i % 6])); c.rectangle(-11, -6, 22, 12); c.fill(); c.restore()
    if 36.0 < t < 37.4: fw_loop(c, t, [SAMX - 350, SAMX + 50, SAMX + 400], 720, 1.2, 220, 1)
    if 44.0 < t < 45.3: fw_loop(c, t, [AMSX - 350, AMSX + 50, AMSX + 400], 720, 1.2, 220, 2)
def world(c, t, v):
    lo, hi = v.x - W / v.z - 150, v.x + W / v.z + 150
    for r, fn in ((ISLE, isle), (HOME, home), (CITIES, cities), (SAM, samoa)):
        if r[1] > lo and r[0] < hi: fn(c, t)

# ======================================================== people
CHEER = dict(L=(60, 120, False), R=(60, 120, False)); WAVEL = dict(L=(70, 160, False), R=(10, 15, False)); WAVER = dict(L=(10, 15, False), R=(70, 160, False))
UPS = dict(L=(130, 140, False), R=(130, 140, False)); FIST = dict(L=(10, 15, False), R=(60, 120, False))
def isle_people(c, t, fy):
    gy = 1660
    crowd = [(ISX - 310, LOCAL1, "man", WAVEL), (ISX + 350, LOCAL2, "mom", WAVER)]
    for i, (x, st, kind, pose) in enumerate(crowd):
        hop = int(12 * abs(math.sin(t * 6 + i)))
        if 10.1 < t < 11.0: pose = (dict(L=(70, 160, False), R=(40, 30, False)), dict(L=(40, 30, False), R=(70, 160, False)))[i]; x = ISX - 205 + 205 * i                 # "hugs": they come together (the kid is out of shot)
        A_(c, kind, st, x, gy - hop, 1.0, t, "happy", pose, 20 + i); hat(c, x + 6, gy - hop - (852 if kind == "man" else 832), FWC[i + 1])
    hop = int(14 * abs(math.sin(t * 7))); kx = ISX + (420 if 10.1 < t < 11.0 else 0)
    SPK = dict(L=(20, 10, False), R=(130, 140, False)); A_(c, "kid", LKID, kx, gy - hop, 1.0, t, "happy", SPK, 24)
    hp = hand("kid", LKID, SPK, gy - hop, 1.0, kx)["R"]; sparkler(c, hp[0], hp[1], t); hat(c, kx + 6, gy - hop - 694, "#4fd1ff")
    if 10.2 < t < 11.0: hearts(c, ISX - 100, gy - 1010, cl((t - 10.2) / .6))
    crowd_fg(c, [ISX - 470, ISX - 170, ISX + 160, ISX + 460], 2150, t)
    if 8.3 < t < 9.3:
        k = back(min(1.0, max(.01, (t - 8.3) / .3)), 1.7); c.save(); c.translate(CLKX - 80, 1180); c.scale(k, k)
        A = Art(c, 8, OLC); A.poly([(-40, -150), (40, -150), (60, -60), (-60, -60)], H_("#e23b3b"), smooth=False); A.ell(0, 0, 90, 90, H_("#ffd23f")); text(c, "#1", 0, 25, 70, OLC); c.restore(); c.new_path()
        SP(CLKX - 80, 1330, 0, "FIRST!", min(1.0, (t - 8.4) / .3), 64, "#ffd23f")
def home_people(c, t, fy):
    sfy = FY - 70; yawn = 12.9 < t < 13.6; A0 = Art(c, 7, OLC)
    for sx in (-125, 125): A0.limb([(TBX + sx, 1340), (TBX + sx, 1800)], 22, H_("#8a5a30"))
    A0.shape(lambda q: rrect(q, TBX - 145, 1325, TBX + 145, 1385, 14), H_("#b07a45"))
    A_(c, "kid", ME2, TBX, sfy, 1.0, t, "tired" if not yawn else "shocked", dict(L=(-20, 60, True), R=(-20, 60, True), legs="sit"), 1)
    P.table(c, TBX, FY, 1.2, "#b07a45", w=420); A = Art(c, 6, OLC); A.ell(TBX + 60, FY - 312, 70, 26, (1, 1, 1)); A.ell(TBX + 60, FY - 322, 54, 14, H_("#ffd23f"))   # cereal bowl
def samoa_people(c, t, fy):
    gy = 1660
    night1 = 32.9 < t < 37.4; morning = 37.4 <= t < 42.7; night2 = t >= 42.7 and t < 45.3
    if night1:
        for i, (x, st) in enumerate(((SAMX - 250, FRIENDS[0]), (SAMX + 250, FRIENDS[1]))):
            hop = (int(70 * abs(math.sin((t - 34.3) * 5.2))) if 34.3 < t < 34.9 else int(12 * abs(math.sin(t * 6 + i)))) if t > 33 else 0
            pose = (WAVEL, WAVER)[i] if 34.9 < t < 36 else (CHEER if t > 34.3 else FIST)
            A_(c, "kid", dict(st, look=(0, -9)) if t > 36.0 else st, x, gy - hop, 1.0, t, "happy", pose, 40 + i); hat(c, x + 6, gy - hop - 694, FWC[i + 2])
        hop = (int(80 * abs(math.sin((t - 34.3) * 5.2))) if t < 34.9 else int(14 * abs(math.sin(t * 7)))) if t > 34.3 else 0
        A_(c, "kid", dict(ME2, look=(0, -9)) if t > 36.0 else ME2, SAMX, gy - hop, 1.0, t, "happy" if t > 33 else "idle", CHEER if t > 34.3 else FIST, 1); hat(c, SAMX + 6, gy - hop - 694, "#e23b5a")
        if 34.95 < t < 36: hearts(c, SAMX, gy - 1010, cl((t - 35.0) / .6))

    if 24.3 < t < 31.05:
        for i, (x, st, pose) in enumerate(((SAMX + 150, KIDS[4], WAVEL), (AMSX - 150, KIDS[0], WAVER))):
            hop = int(10 * abs(math.sin(t * 5 + i))); A_(c, "kid", st, x, gy - hop, 1.0, t, "happy", pose, 60 + i)
    if morning or night2: plane_scene(c, t, gy)
    if night2:
        for i, (x, st) in enumerate(((AMSX - 330, KIDS[3]), (AMSX + 200, ADULTS[0]))):
            hop = int(70 * abs(math.sin((t - 43.95) * 5.2))) if 43.95 < t < 44.55 else int(12 * abs(math.sin(t * 6 + i))); kind = "kid" if i == 0 else "mom"
            A_(c, kind, st, x, gy - hop, 1.0, t, "happy", CHEER if t > 43.9 else FIST, 50 + i); hat(c, x + 6, gy - hop - (694 if i == 0 else 832), FWC[i + 3])
        hop = (int(80 * abs(math.sin((t - 43.95) * 5.2))) if t < 44.55 else int(14 * abs(math.sin(t * 7)))) if t > 43.9 else 0
        A_(c, "kid", ME2, AMSX - 60, gy - hop, 1.0, t, "happy", CHEER if t > 43.9 else FIST, 1); hat(c, AMSX - 54, gy - hop - 694, "#e23b5a")

def plane_scene(c, t, gy):
    """board at Samoa, fly over the date line, land on American Samoa"""
    if t < 38.43:                                                                 # walking to the plane
        draw_plane(c, SAMX + 150, gy - 160, 0, t, False)
        u = cl((t - 37.5) / .9); x = SAMX - 470 + 110 * u; per, spd = SD.gait("kid", ME2, "walk"); SD.draw(c, "kid", ME2, x, abs(x) / spd, "walk", "happy", gy)
        return
    if t < 40.38:
        u = (t - 38.43) / (40.38 - 38.43); x = SAMX + 150 + (AMSX - 200 - SAMX - 150) * ease(u); y = gy - 160 - 520 * math.sin(math.pi * min(1.0, u))
        draw_plane(c, x, y, -.12 * math.cos(math.pi * u), t, True)
        if t > 38.6: SP(x, y - 220, 0, "35 MIN", min(1.0, (t - 38.6) / .3), 56, "#ffffff")
        if abs(x - DLX) < 30: c.set_source_rgba(1, 1, 1, .3); c.paint()
        if x > DLX - 60: SP(DLX, y + 260, 0, "DATE LINE!", min(1.0, (x - DLX + 60) / 120), 50, "#ff6b6b")
        return
    if t < 42.7:
        u = cl((t - 40.38) / .5); draw_plane(c, AMSX - 200 + 150 * ease(u), gy - 160, 0, t, u < 1)
        x = AMSX + 120; A_(c, "kid", ME2, x, gy, 1.0, t, "shocked", dict(L=(25, 165, True), R=(25, 165, True)) if t > 41.05 else P0, 1, shake=1.2 if t > 41.05 else 0) if t > 40.9 else None
        return
    draw_plane(c, AMSX - 50 + 0, gy - 160, 0, t, False)
def draw_plane(c, x, y, rot, t, props):
    A = Art(c, 8, OLC); c.save(); c.translate(x, y); c.rotate(rot); c.scale(-1.25, 1.25)
    A.shape(lambda q: rrect(q, -260, -55, 260, 55, 50), (1, 1, 1)); A.poly([(180, -50), (260, -50), (300, -190), (240, -190)], H_("#e23b3b"), smooth=False)
    A.shape(lambda q: rrect(q, -170, -95, 170, -70, 12), H_("#e23b3b"))
    for wx in range(-150, 170, 60): A.ell(wx, -12, 16, 18, H_("#4fb3ff"))
    A.ell(-250, 0, 22, 40, H_("#2a2d3a")); A.limb([(-80, 55), (-80, 110)], 10, H_("#2a2d3a")); A.ell(-80, 120, 22, 22, H_("#2a2d3a")); A.limb([(120, 55), (120, 110)], 10, H_("#2a2d3a")); A.ell(120, 120, 22, 22, H_("#2a2d3a"))
    for px in (-110, 90):
        if props: c.set_source_rgba(.2, .2, .25, .35); c.new_path(); c.save(); c.translate(px - 40, -82); c.scale(.25, 1); c.arc(0, 0, 70, 0, 6.3); c.restore(); c.fill()
        else: c.set_source_rgb(*OLC); c.set_line_width(8); c.new_path(); c.move_to(px - 40, -150); c.line_to(px - 40, -14); c.stroke()
    c.restore()
def people(c, t, v):
    fy = FY + 20; vx = v.x
    if vx < 600: isle_people(c, t, fy)
    if 0 < vx < 2200: home_people(c, t, fy)
    if 1500 < vx < 5600: cities_fg(c, t)
    if 5000 < vx < 8400: samoa_people(c, t, fy)

# ======================================================== screen-space: globe, phones
CONT = [(-100, 50, 20), (-112, 40, 13), (-85, 40, 12), (-120, 60, 12), (-150, 63, 9), (-97, 25, 8), (-80, 31, 6), (-75, 50, 10), (-63, 57, 7), (-90, 17, 5), (-83, 10, 4),
        (-60, -10, 16), (-70, 0, 9), (-53, -20, 12), (-64, -32, 9), (-70, -45, 6), (-42, 72, 10),
        (10, 50, 9), (25, 55, 9), (0, 45, 5), (15, 42, 4), (40, 58, 10), (20, 10, 17), (8, 6, 10), (25, -10, 13), (25, -25, 9), (36, 5, 10), (0, 15, 9), (47, 24, 8),
        (80, 55, 20), (105, 55, 18), (130, 60, 12), (90, 35, 14), (105, 30, 12), (78, 20, 8), (104, 15, 7), (114, 1, 5), (118, 30, 8),
        (138, 36, 3.5), (141, 40, 3), (133, 33, 2.5), (143, 43, 3), (122, 12, 3), (110, -2, 4), (119, -3, 3), (138, -4, 5),
        (134, -25, 13), (122, -24, 7), (145, -22, 7), (146, -33, 6), (134, -15, 6), (175, -39, 3), (171, -44, 3)]
JOG = [False]
def LDL(lat): return -150 if (JOG[0] and -10 < lat < 5) else 180                            # the date line, with its jog east round Kiribati
def globe(c, t, lon0, r=460, cx=540, cy=1080, wave_d=None, pins=(), dl=False):
    wave_lon = wave_d; JOG[0] = dl
    c.save(); c.new_path(); c.arc(cx, cy, r + 14, 0, 6.3); c.set_source_rgb(*OLC); c.fill()
    c.new_path(); c.arc(cx, cy, r, 0, 6.3); c.set_source_rgb(*H_("#2a7fc9")); c.fill_preserve(); c.clip()
    def proj(lon, lat):
        dl = math.radians(lon - lon0); la = math.radians(lat)
        return cx + r * math.cos(la) * math.sin(dl), cy - r * math.sin(la), math.cos(la) * math.cos(dl)
    if wave_lon is not None:                                                      # everything east of the wave (up to the date line) is already in 2027: gold
        c.push_group(); c.set_source_rgb(*H_("#f5a623"))
        def lp(lon, lat):
            x, y, vis = proj(lon, lat)
            if vis < 0: d = math.hypot(x - cx, y - cy) or 1; x, y = cx + (x - cx) * r / d, cy + (y - cy) * r / d
            return x, y, vis
        for lon in range(-180, 180, 3):
            for lat in range(-88, 88, 8):
                if (LDL(lat + 4) - (lon + 1.7)) % 360 > wave_d: continue
                pts = [lp(lon, lat), lp(lon + 3.4, lat), lp(lon + 3.4, lat + 8.4), lp(lon, lat + 8.4)]
                if max(q_[2] for q_ in pts) < 0: continue
                c.new_path(); c.move_to(pts[0][0], pts[0][1])
                for q_ in pts[1:]: c.line_to(q_[0], q_[1])
                c.close_path(); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(.92)
    for lon, lat, rd in CONT:
        x, y, vis = proj(lon, lat)
        if vis > 0: c.set_source_rgb(*H_("#3fa35a")); c.save(); c.translate(x, y); c.scale(max(.2, vis), 1); c.new_path(); c.arc(0, 0, rd / 57.3 * r, 0, 6.3); c.restore(); c.fill()
    if wave_lon is not None:
        for lat in range(-85, 86, 2):
            x, y, vis = proj(LDL(lat) - wave_d, lat)
            if vis > 0: c.set_source_rgba(1, .9, .4, .9); c.new_path(); c.arc(x, y, 6, 0, 6.3); c.fill()
    if dl:
        path = [(180, la) for la in range(85, 4, -5)] + [(lo, 5) for lo in range(180, 211, 5)] + [(-150, la) for la in range(5, -11, -5)] + [(lo, -10) for lo in range(210, 179, -5)] + [(180, la) for la in range(-10, -86, -5)]
        c.set_source_rgba(1, .3, .3, .95); c.set_line_width(7); c.set_dash([18, 12]); c.new_path(); pen = False
        for lo, la in path:
            x, y, vis = proj(lo, la)
            if vis > 0: (c.line_to(x, y) if pen else c.move_to(x, y)); pen = True
            else: pen = False
        c.stroke(); c.set_dash([])
    c.restore()
    c.new_path(); c.arc(cx - r * .3, cy - r * .35, r * .25, 0, 6.3); c.set_source_rgba(1, 1, 1, .08); c.fill()
    for lon, lat, label, k, col in pins:
        x, y, vis = proj(lon, lat)
        if vis <= 0 or k <= 0: continue
        q = back(min(1.0, max(.01, k)), 1.7); c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 6, OLC)
        if col == "#ff5a7a": A.ell(0, 4, 34 * vis + 8, 14, H_("#e9cf94")); A.ell(-6, 0, 10, 8, H_("#3fa35a"))
        A.poly([(-26, -70), (26, -70), (0, 0)], H_(col), smooth=False); A.ell(0, -78, 30, 30, H_(col)); A.ell(0, -78, 11, 11, (1, 1, 1)); c.restore()
        if label: pill(c, x + {"FIRST": 0, "LAST": -135}.get(label, 0), y - 150, label, min(1.0, k), 40, col)
def pill(c, x, y, txt, k, size, col):
    if k <= 0: return
    q = max(.01, back(min(1.0, k / .4), 1.6)); c.save(); c.translate(x, y); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt)
    rrect(c, -e[2] / 2 - 26, -size * .8, e[2] / 2 + 26, size * .45, size * .6); c.set_source_rgba(.04, .06, .15, .92); c.fill()
    c.set_source_rgb(*H_(col)); c.move_to(-e[2] / 2 - e[0], size * .15); c.show_text(txt); c.restore(); c.new_path()
def phone_ui(c, t, k, t0, draw):
    c.set_source_rgba(.03, .03, .1, .88 * k); c.paint(); q = (.85 + .15 * ease(k)) * (1 + .04 * math.sin((t - t0) * 1.7)); c.save(); c.translate(540, 1030); c.rotate(.03 * math.sin((t - t0) * 1.2)); c.scale(q, q)
    A = Art(c, 12, OLC); A.shape(lambda q_: rrect(q_, -330, -540, 330, 540, 70), H_("#2a2d3a")); A.shape(lambda q_: rrect(q_, -290, -480, 290, 480, 40), H_("#f4f7fb"), ol=False)
    draw(c, A)
    sk = ME2["skin"]; A.limb([(-300, 600), (-470, 1500)], 150, ME2["top"]); A.ell(-305, 470, 105, 125, sk)
    for j in range(3): A.shape(lambda q_, j=j: rrect(q_, -362, 250 + j * 72, -262, 312 + j * 72, 30), sk)
    c.restore()
COUNT = [("3", 33.4, .45), ("2", 33.85, .35), ("1", 34.2, .1), ("HAPPY 2027!", 34.3, .7), ("3", 42.9, .4), ("2", 43.3, .35), ("1", 43.65, .3), ("AGAIN!", 43.95, 1.1)]
def ui(c, t):
    for j_, (n_, t0, d_) in enumerate(COUNT):
        t1_ = t0 + d_ + (.1 if len(n_) == 1 else 0)
        if j_ + 1 < len(COUNT) and COUNT[j_ + 1][1] > t0: t1_ = min(t1_, COUNT[j_ + 1][1])
        if t0 <= t < t1_: pop_text(c, 540, 690, n_, min(1.0, (t - t0) / .2), 200 if len(n_) == 1 else 84, "#ffd23f")
    # ---- 3.16-7.0: zoom out to the globe, the tiny island, KIRITIMATI, dive back in
    k = min(cl((t - 3.16) / .25), cl((7.0 - t) / .2))
    if k > 0:
        c.set_source_rgba(.02, .03, .1, k); c.paint()
        for i in range(40): c.set_source_rgba(1, 1, 1, .3 + .3 * math.sin(t * 3 + i)); c.new_path(); c.arc((i * 137) % 1080, (i * 251) % 1920, 2 + i % 3, 0, 6.3); c.fill()
        z = (2.6 - 1.6 * ease(cl((t - 3.16) / .9))) if t < 4.6 else (1 + .3 * ease(cl((t - 4.6) / 1.6)) if t < 6.4 else 1.3 + 3 * ease(cl((t - 6.4) / .6)))
        c.push_group(); c.save(); c.translate(540, 1080); c.scale(z, z); c.rotate(.05 * math.sin(t * 1.3)); c.translate(-540, -1080)
        globe(c, t, -95 - 62 * ease(cl((t - 3.2) / 2.6)), pins=[(-157.4, 1.9, "KIRITIMATI" if 5.7 < t < 6.42 else "", cl((t - 4.1) / .4), "#ff5a7a")])
        c.restore(); c.pop_group_to_source(); c.paint_with_alpha(k ** 3)
        if 4.6 < t < 6.4: pill(c, 540, 1600, "THE PACIFIC OCEAN", min(1.0, (t - 4.7) / .3), 46, "#9fd6ff")
    # ---- 15.22-18.55: the new year rolls west like a wave
    k = min(cl((t - 15.22) / .2), cl((18.62 - t) / .1))
    if k > 0:
        c.set_source_rgba(.02, .03, .1, k); c.paint(); wl = 180 - 150 * ease(cl((t - 15.4) / 3.0)); z = 1.0 + .12 * math.sin((t - 15.2) * 1.4)
        c.push_group(); c.save(); c.translate(540, 1080); c.scale(z, z); c.translate(-540, -1080); globe(c, t, wl + 30, wave_d=180 - wl, pins=[(174.8, -36.8, "NEW ZEALAND" if t > 16.0 else "", cl((t - 15.9) / .3), "#ffd23f")] if t < 17.2 else [(139.7, 35.7, "JAPAN", cl((t - 17.2) / .3), "#ffd23f")]); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(k ** 3)
        pill(c, 540, 1600, "HAPPY 2027", min(1.0, (t - 15.5) / .3), 50, "#ffd23f")
    # ---- 41.3-42.65: his phone rewinds to DEC 31 2026
    k = min(cl((t - 41.3) / .15), cl((42.65 - t) / .12))
    if k > 0:
        def d(c, A):
            back_ = t > 41.75; spin = (t * 20) % 1 if 41.5 < t < 41.8 else 0
            text(c, "TODAY", 0, -330, 40, H_("#8a8fa3")); text(c, "DEC 31" if back_ else "JAN 1", 0, -140, 120, H_("#e23b3b") if back_ else OLC); text(c, "2026" if back_ else "2027", 0, 30, 140, H_("#e23b3b") if back_ else OLC); c.new_path()
            if 41.45 < t < 41.85:
                c.set_source_rgba(.2, .2, .3, .6); c.set_line_width(14); c.new_path(); c.arc(0, 260, 90, -2.5 - spin * 6, 1.8 - spin * 6); c.stroke(); text(c, "<<", 0, 285, 70, H_("#2a6fd6")); c.new_path()
            if back_: pill(c, 0, 300, "BACK IN 2026", min(1.0, (t - 41.8) / .3), 50, "#ffd23f")
        phone_ui(c, t, k, 41.3, d)
    # ---- 45.24-50.7: first place to the last, 26 hours
    k = min(cl((t - 45.24) / .2), cl((50.72 - t) / .12))
    if k > 0:
        c.set_source_rgba(.02, .03, .1, k); c.paint(); e = ease(cl((t - 46.6) / 3.0)); wl = 180 - 360 * e
        z = 1.0 + .18 * math.sin(max(0.0, t - 46.6) * 2.1) + (.25 * ease(cl((t - 49.6) / .4)) if t > 49.6 else 0); c.push_group(); c.save(); c.translate(540 + 35 * math.sin(max(0.0, t - 46.6) * 1.6), 1080); c.scale(z, z); c.rotate(.08 * math.sin(t * 1.4) - (.05 if t > 49.6 else 0)); c.translate(-540, -1080)
        D = 360 * e if t >= 46.6 else None
        globe(c, t, (-165 + 40 * (1 - ease(cl((t - 45.24) / 1.36)))) if t < 46.6 else -165 - .95 * D, wave_d=D, dl=True,
              pins=[(-157.4, 1.9, "FIRST" if t < 46.95 else "", cl((t - 45.4) / .3), "#ff5a7a"), (-172, 14, "LAST" if t > 46.2 else "", cl((t - 46.1) / .3), "#4fd1ff")]); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(k ** 3)
        hrs = int(26 * e) if t > 46.6 else 0
        pill(c, 540, 1620, "%d HOURS" % hrs if t < 49.6 else "26 HOURS", 1.0 if t > 46.7 else cl((t - 46.6) / .2), 70 if t < 49.6 else 90, "#ffd23f")
        if 45.5 < t < 50.6: kid_face(c, 900, 1770, 110 * back(min(1.0, (t - 45.5) / .3), 1.6), ME2, "shocked" if t < 49.6 else "happy", t)
    # ---- 50.73-53.0: your phone, what time is it, dive into the screen
    k = cl((t - 50.73) / .15) if t < 53.0 else 0
    if k > 0:
        dz = 1 + 7 * ease(cl((t - 52.35) / .6)) if t > 52.35 else 1.0
        c.save(); c.translate(540, 1260); c.scale(dz, dz); c.translate(-540, -1260)
        def d(c, A):
            mt = 600 + int((min(t, 51.9) - 50.73) * 260); hh = (mt // 60 - 1) % 12 + 1; mm = mt % 60
            text(c, "YOU, RIGHT NOW", 0, -330, 40, H_("#8a8fa3")); text(c, "%d:%02d" % (hh, mm), 0, -140, 170, OLC); text(c, "2026", 0, 0, 70, H_("#e23b3b")); c.new_path()
            c.save(); c.translate(0, 230); rrect(c, -250, -120, 250, 120, 24); c.set_source_rgb(*H_("#0b1030")); c.fill()
            text(c, "KIRITIMATI:", 0, -45, 36, (1, 1, 1)); text(c, "2027", 0, 70, 96, H_("#ffd23f")); c.restore(); c.new_path()
        phone_ui(c, t, k * (1 - cl((t - 52.6) / .35)), 50.73, d); c.restore()
        if t < 52.3: thumb_at(c, 620, 1520)
def S_world(c, lt): BUBS.clear(); v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt): draw_bubs(c, lt); ui(c, lt)
def title(c):
    rrect(c, 30, 150, 1050, 410, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "SOMEONE IS ALREADY", 540, 260, 70, "#ffffff", 12); outline_text(c, "LIVING IN 2027", 540, 370, 84, "#ffd23f", 16)

# ======================================================== captions
PHRASES = ["Someone is already living", "in twenty twenty-seven.", "On a tiny island", "in the middle of the Pacific", "called Kiritimati,", "the clocks hit midnight first.", "Fireworks,", "hugs,",
           "a brand new year...", "while most of the world", "is still hours away.", "Then the new year", "rolls around the planet", "like a wave.", "New Zealand.", "Australia.", "Japan.",
           "Hour after hour,", "city after city.", "But here's the weird part.", "Samoa and American Samoa", "are two islands", "about a hundred and twenty", "kilometres apart...",
           "and they're a whole day apart.", "So you count down in Samoa.", "Hug your friends.", "Watch the fireworks.", "Then the next morning,", "you hop on a", "thirty-five minute flight...",
           "and land back", "in twenty twenty-six.", "And you get to do", "the whole countdown again.", "From the very first place", "to the very last,", "it takes the planet",
           "twenty-six hours to get there.", "So whatever time", "it says on your phone", "right now..."]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = len(ph.split()); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        s_ = " ".join(w[0] for w in WORDS[a:b + 1]).rstrip(",").replace("...", "").rstrip(".,")
        c.select_font_face("Poppins", 0, 1); c.set_font_size(76); size = min(76, 76 * 820 / c.text_extents(s_)[2]); c.set_font_size(size); e = c.text_extents(s_); q = .9 + .1 * ease(cl((t - t0) / .1))
        c.save(); c.translate(540, 440); c.scale(q, q); rrect(c, -e[2] / 2 - 36, -66, e[2] / 2 + 36, 66, 32); c.set_source_rgba(.03, .03, .10, .93); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s_); c.restore(); return

TITLE_UNTIL = 3.1
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
SPLIT_T = 1.57                                                                    # frame 1 / loop: split screen, them in 2027 / you in 2026
def render_view(t, cx, cy, z, sy):
    import types
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s); c.set_line_join(1)
    c.translate(540, sy); c.scale(z, z); c.translate(-cx, -cy); V = types.SimpleNamespace(x=cx, y=cy, z=z, rot=0)
    BUBS.clear(); world(c, t, V); people(c, t, V); s.flush()
    return np.ndarray((CC.H, CC.W, 4), np.uint8, buffer=s.get_data()).copy()
def split_frame(t):
    img = render_view(t, ISX, 1150, .72, 470); img[905:] = render_view(t, TBX + 20, 1260, 1.0, 1412)[905:]
    img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
    c.set_source_rgb(*OLC); c.rectangle(0, 896, 1080, 18); c.fill()
    rrect(c, 30, 790, 1050, 1030, 40); c.set_source_rgba(*H_("#10142e"), .96); c.fill()
    outline_text(c, "SOMEONE IS ALREADY", 540, 885, 70, "#ffffff", 12); outline_text(c, "LIVING IN 2027", 540, 990, 84, "#ffd23f", 16)
    pill(c, 540, 1078, "YOU: STILL 2026", 1.0, 44, "#ff8a8a"); pill(c, 540, 56, "KIRITIMATI", 1.0, 40, "#ffd23f")
    s.flush(); return img
def frame(i):
    t = i / CC.FPS
    if t < SPLIT_T: return split_frame(t)
    if t >= 52.95: return split_frame(t - END)
    img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z
        if sp > 25 and not any(p <= t <= q for p, q in UIS): img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if t >= TITLE_UNTIL: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "beats":
        for (t0, d), (t1, _) in zip(BEATS, BEATS[1:] + [(END, "")]): print(f"{t0:5.2f}-{t1:5.2f} ({t1 - t0:3.1f}s) {d}{'  <-- TOO LONG' if t1 - t0 > 2.05 else ''}")
    elif a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite("/tmp/s27.png", np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "t27", "/home/claude/t27_v.mp4", only)
