"""You're taller in the morning (owner-approved script, 22 Dec 2026). Template: readaloud2.py (LEARNINGS 50/51).
One continuous world, camera flies: bedroom chart (night) > X-ray spine > bedroom (morning) > street > class > X-ray >
bedroom (night, bed, time-lapse, morning) > space station > home (twins) > kitchen (breakfast) > bedroom clone (loop).
python3 taller.py beats | sheet t.. | still t.. | render [ONLY=a,b]"""
import sys, os, math, json, random
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import readaloud as RA
from readaloud import (FY, cl, kf, q6, hand, phone, waves, msg, pop_text, blush, hearts, held_phone, room, ceiling, divider, desk,
                       HOLD, MHOLD, KIDS, MUMK)
import ctcam as CC
import side as SD
import numpy as np, cv2

JOB = "/home/claude/watchlumo-studio/jobs/2026-12-30-taller"; END = 52.6
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json")) if not w.startswith("[")]

# ======================================================== beats (hold rule: none longer than ~2 s)
BEATS = [(0.0, "night: at the height chart, head below this morning's mark (frame 1)"), (1.3, "hand on head, looks up at the gap"),
         (2.72, "push into the gap"), (4.0, "crash zoom: 2 cm bracket"), (6.0, "X-ray: spine bones stack up"), (8.2, "discs light up"),
         (9.6, "finger squishes a disc"), (10.72, "jelly disc close-up wobbling"), (12.0, "water sloshing inside"), (13.08, "morning: alarm, jumps out of bed"),
         (14.64, "GRAVITY arrows squash him"), (16.72, "walks to school"), (17.96, "slumps at his desk"), (19.24, "hauls a giant bag"),
         (20.76, "walks with bag, X-ray inset squishes each step"), (22.5, "X-ray: disc squeezed, water squirts"), (24.24, "X-ray body sinks under the line"),
         (25.36, "night chart: shrunk, sad"), (27.36, "flops into bed"), (29.17, "asleep, disc inset soaks water up"), (31.0, "wide: time-lapse in the window, inset stays"), (32.2, "disc turns into a sponge, swells"),
         (33.44, "jumps up, back at the mark: +2 cm"), (34.84, "days flip, he bobs up and down"), (36.44, "space station, astronaut floating"),
         (38.64, "astronaut stretches, grows"), (40.64, "close on ruler: +5 cm"), (42.08, "days-in-space counter"), (44.08, "home: twins hug"),
         (45.6, "side by side: 2 inches taller, brother shocked"), (48.08, "kitchen: mum with tape measure, toast"), (50.04, "stands tall at breakfast, thumbs up"),
         (51.28, "swipe back to the bedroom chart (loop)")]

# ======================================================== layout
BED = (-1650, 300); STREET = (300, 1900); CLASS = (1900, 3600); SPACE = (3600, 5400); HOME = (5400, 6900); KITCH = (6900, 8450)
DX = 8450 - BED[0]; BEDB = (BED[0] + DX, BED[1] + DX)
BEDX = -1150; CHARTX = -250; WINX = -800; CALX = -430
PJ = ME
SHORT = 1 - 55 / 694                                                  # cartoon "shrunk" scale
CBOY, CK1, CK2, BAGX = 2450, 2150, 2750, 3060
ASTX = 4400; ASTRO = guy(9, moutfit="tee", beard=None, top=H_("#2f5aa8"), pants=H_("#2f5aa8"), shoe=H_("#2a2d3a"))
TW1, TW2 = 5950, 6260; TWIN_A = ASTRO; TWIN_B = guy(9, moutfit="tee", beard=None, top=H_("#e2734a"), pants=H_("#2a2d3a"))
KCHART = 7820; KBOY, KMUM = KCHART, KCHART - 350; MUMK = dict(MUMK, top=H_("#7b5cff"))

def boy_top(sc, fy=FY + 20): return fy - 694 * sc          # head top of the kid at scale sc (calibrated)

# ======================================================== camera
F1 = (CHARTX, 1290, 2.0)
CAMK = [
    (0, *F1), (1.25, CHARTX, 1290, 2.1), (1.5, CHARTX - 40, 1330, 1.6), (2.6, CHARTX - 40, 1330, 1.65), (2.85, CHARTX - 90, 1170, 2.7), (3.9, CHARTX - 90, 1170, 2.85), (4.1, CHARTX + 80, 1200, 3.0), (5.9, CHARTX + 70, 1210, 3.15),
    (6.0, CHARTX + 70, 1210, 3.15), (13.0, BEDX - 20, 1420, 1.3),                                                   # (X-ray screen covers 6.0-13.1)
    (13.1, BEDX - 20, 1420, 1.3), (13.35, BEDX - 10, 1420, 1.3), (13.6, BEDX + 300, 1330, 1.3), (14.5, BEDX + 360, 1330, 1.32), (14.8, BEDX + 400, 1260, 1.5), (16.5, BEDX + 400, 1260, 1.56),
    (16.9, 700, 1300, 1.3), (17.85, 1050, 1300, 1.3), (18.15, CBOY + 40, 1300, 1.45), (19.1, CBOY + 40, 1300, 1.5), (19.45, BAGX - 80, 1280, 1.3), (20.6, BAGX - 80, 1270, 1.34),
    (20.9, BAGX, 1270, 1.3), (22.4, BAGX + 10, 1260, 1.34),                                                    # walking with the bag (X-ray 22.5-25.3)
    (25.3, CHARTX - 40, 1300, 1.7), (25.45, *F1[:2], 1.72), (27.2, CHARTX - 40, 1300, 1.8), (27.6, BEDX - 20, 1450, 1.3), (29.0, BEDX - 20, 1450, 1.34),
    (29.3, BEDX - 120, 1420, 1.75), (30.9, BEDX - 120, 1420, 1.85), (31.2, -1000, 1170, 1.0), (33.2, -1015, 1160, 1.05),
    (33.6, CHARTX - 30, 1300, 1.45), (34.7, CHARTX - 30, 1300, 1.5), (35.0, CHARTX - 170, 1250, 1.0), (36.3, CHARTX - 170, 1250, 1.04),
    (36.7, ASTX, 1150, 1.1), (37.4, ASTX, 1010, 1.1), (38.5, ASTX + 20, 900, 1.12), (38.8, ASTX + 80, 800, 1.2), (40.5, ASTX + 80, 800, 1.24), (40.8, ASTX + 190, 715, 1.65), (41.95, ASTX + 190, 715, 1.7),
    (42.25, ASTX + 360, 1280, 1.0), (43.9, ASTX + 360, 1270, 1.05), (44.3, (TW1 + TW2) / 2, 1150, 1.15), (45.4, (TW1 + TW2) / 2, 1150, 1.18), (45.8, (TW1 + TW2) / 2 + 40, 1100, 1.5), (46.45, (TW1 + TW2) / 2 + 40, 1100, 1.54), (46.9, (TW1 + TW2) / 2 + 5, 1080, 1.7), (47.9, (TW1 + TW2) / 2 + 5, 1080, 1.76),
    (48.3, (KMUM + KBOY) / 2, 1280, 1.25), (49.9, (KMUM + KBOY) / 2 + 20, 1270, 1.32), (50.25, KCHART + 100, 1240, 1.6), (51.1, KCHART + 100, 1240, 1.66),
    (51.7, F1[0] + DX, F1[1], F1[2]), (END, F1[0] + DX, F1[1], F1[2])]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        rot = 3 * math.sin(t * .8) if 36.6 < t < 44.1 else 0                      # floaty space camera
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(1.0, z), rot)
CAM = Cam()

# ======================================================== screen-space bubbles + pops (from readaloud2)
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
        else:
            txt, k, size, col, edge = b[5:]
            if edge == "skip" and not (40 < sx < 1040): continue
            if kind == "q": pill_text(c, min(max(sx, 140), 940), sy + dy, txt, k, size, col)
            else: pop_text(c, min(max(sx, 170), 910), max(sy + dy, 680), txt, k, size, col)

def JY(t, t0, h, d=.5):
    u = (t - t0) / d
    return -h * 4 * u * (1 - u) if 0 < u < 1 else 0.0
def WT(s, n=0): return [w[1] for w in WORDS if w[0].strip('.,?!"').lower() == s][n]

# ======================================================== sets
def night_k(t):
    """0 = day, 1 = night, for the bedroom"""
    if t < 6.5 or t > 51: return 1.0
    if 25.2 < t < 31.0: return 1.0
    if 31.0 <= t < 33.4: return 1 - ease(cl((t - 31.6) / 1.6))
    if 34.84 <= t < 36.3: return .5 - .5 * math.cos(2 * math.pi * (t - 34.84) / .73)
    return 0.0
def mix(a, b, k): a, b = H_(a), H_(b); return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
def bedroom(c, t, ox):
    x0, x1 = BED[0] + ox, BED[1] + ox; n = night_k(t)
    top, bot = mix("#cfe3ff", "#2c2f5e", n), mix("#b5cdf2", "#3a3d70", n)
    c.set_source(lin(300, FY, (0, "#%02x%02x%02x" % tuple(int(v * 255) for v in top)), (1, "#%02x%02x%02x" % tuple(int(v * 255) for v in bot)))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    c.set_source_rgb(*mix("#c98f5e", "#5a4a6a", n)); c.rectangle(x0, FY, x1 - x0, 1000); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(x0, FY - 14, x1 - x0, 18); c.fill()
    ceiling(c, x0, x1, "#15162e" if n > .5 else "#8aa6d6", lamps=False); divider(c, x0, "#2c2f5e"); divider(c, x1, "#2c2f5e")
    # window: moon / sun
    P.window(c, WINX + ox, 1000, 1.05, time="night" if n > .5 else "day")
    if 31.0 < t < 33.5:                                                           # time-lapse: moon sets, sun rises
        u = cl((t - 31.0) / 2.3); c.save(); c.rectangle(WINX + ox - 120, 880, 240, 240); c.clip()
        A = Art(c, 5, OLC); A.ell(WINX + ox - 90 + 200 * u, 930 + 120 * u, 26, 26, (.95, .95, .85)) if u < .55 else A.ell(WINX + ox - 120 + 190 * (u - .5) * 2, 1110 - 150 * (u - .5) * 2, 34, 34, H_("#ffd23f")); c.restore()
    P.bed(c, BEDX + ox, FY, 1.6, "#7b5cff", "#ffffff", "#3fa7ff"); P.door(c, CHARTX + 330 + ox, FY, 1.25, "#b07a45")
    # the height chart on the wall
    A = Art(c, 6, OLC); cx = CHARTX + ox; A.shape(lambda q: rrect(q, cx - 170, 880, cx + 170, FY - 20, 14), H_("#fff6d8"))
    for cm in range(120, 175):                                                    # 27.5 px = 1 cm, so 7AM (147) to NOW (145) really is 2 cm
        y = boy_top(1.0) + (147 - cm) * 27.5
        if not 895 < y < FY - 30: continue
        c.set_source_rgb(*OLC); c.set_line_width(5 if cm % 5 == 0 else 3); c.new_path(); c.move_to(cx + 170, y); c.line_to(cx + (128 if cm % 5 == 0 else 148), y); c.stroke()
        if cm % 10 == 0: text(c, str(cm), cx - 118, y + 10, 26, OLC); c.new_path()
    if n > .02: c.set_source_rgba(.05, .05, .15, .25 * n); c.rectangle(x0, -600, x1 - x0, 3000); c.fill()
def street(c, t):
    x0, x1 = STREET; c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#e9f6ff"))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    for i, hx in enumerate(range(x0 + 120, x1 - 300, 330)): P.house(c, hx, FY - 120, .9) if hasattr(P, "house") else None
    c.set_source_rgb(*H_("#bdb7ab")); c.rectangle(x0, FY - 120, x1 - x0, 1200); c.fill(); c.set_source_rgb(*H_("#9b958a")); c.rectangle(x0, FY - 20, x1 - x0, 40); c.fill()
    P.tree(c, x0 + 900, FY - 110, 1.1); P.shop_front(c, x1 - 330, FY - 120, 1.1, name="SCHOOL", col="#7b5cff")
def classroom(c, t):
    x0, x1 = CLASS; room(c, x0, x1, "#f4e3c1", "#ead3a8", "#b98a5e"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    A = Art(c, 9, OLC); A.poly([(x0 + 120, 960), (x0 + 700, 960), (x0 + 700, 1300), (x0 + 120, 1300)], H_("#2f5d46"), smooth=False)
    c.set_source_rgba(1, 1, 1, .85); c.select_font_face("Poppins", 0, 1); c.set_font_size(54); c.move_to(x0 + 260, 1070); c.show_text("QUIZ TODAY"); c.new_path()
def space(c, t):
    x0, x1 = SPACE; c.set_source(lin(300, FY, (0, "#dfe6ee"), (1, "#c3ccd8"))); c.rectangle(x0, -900, x1 - x0, FY + 1800); c.fill()
    A = Art(c, 7, OLC)
    for px in range(int(x0) + 60, int(x1), 300):
        A.shape(lambda q, px=px: rrect(q, px, 820, px + 260, 1060, 20), H_("#eef2f6")); A.shape(lambda q, px=px: rrect(q, px, 1560, px + 260, 1760, 20), H_("#eef2f6"))
        A.ell(px + 60, 900, 12, 12, H_("#35a36a")); A.ell(px + 100, 900, 12, 12, H_("#e23b3b"))
    for hy in (1100, 1520): A.limb([(x0 + 40, hy), (x1 - 40, hy)], 12, H_("#9aa3b2"))           # handrails
    wx, wy = x0 + 400, 1300; A.ell(wx, wy, 150, 150, H_("#0c1230"))                              # window with Earth
    c.save(); c.arc(wx, wy, 140, 0, 6.3); c.clip(); c.set_source_rgb(.03, .04, .1); c.paint()
    for i in range(14): c.set_source_rgba(1, 1, 1, .9); c.new_path(); c.arc(wx - 120 + (i * 67) % 240, wy - 120 + (i * 41) % 160, 3 + i % 3, 0, 6.3); c.fill()
    A.ell(wx + 60, wy + 170, 230, 230, H_("#2a6fd6")); A.ell(wx + 20, wy + 120, 80, 50, H_("#35a36a")); c.restore()
    if 37.1 < t < 38.7:
        g = back(min(1.0, (t - 37.1) / .25), 1.6); c.save(); c.translate(x0 + 610, 735); c.scale(g, g); c.translate(-x0 - 610, -735)
        A.shape(lambda q: rrect(q, x0 + 470, 690, x0 + 750, 780, 16), H_("#1d1b33")); text(c, "GRAVITY: 0", x0 + 610, 750, 40, H_("#35e08a")); c.new_path(); c.restore()
    for i in range(4):                                                            # floating stuff
        u = t * .3 + i; bx_, by_ = ((x0 + 330, 1560), (x0 + 1300, 1010), (x0 + 1650, 1150), (x0 + 1290, 1560))[i]; fx, fy_ = bx_ + 30 * math.sin(u), by_ + 60 * math.sin(u * 1.3 + i)
        c.save(); c.translate(fx, fy_); c.rotate(u); A.shape(lambda q: rrect(q, -30, -18, 30, 18, 8), H_(("#ffd23f", "#e23b3b", "#7b5cff", "#2bb5a5")[i])); c.restore()
def floaters(c, t, cx, cy, pen=True):
    """loose things drifting around him in zero gravity: a water blob, a pen, a food pouch"""
    A = Art(c, 6, OLC); u = t * .8
    bx, by = cx - 330 + 20 * math.sin(u), cy - 120 + 30 * math.sin(u * 1.3); w = 1 + .12 * math.sin(t * 6)
    A.ell(bx, by, 36 * w, 36 / w, H_("#6fc3ff")); c.set_source_rgba(1, 1, 1, .8); c.new_path(); c.arc(bx - 10, by - 12, 8, 0, 6.3); c.fill()
    if pen: c.save(); c.translate(cx + 330 + 15 * math.sin(u * .9), cy + 160 + 25 * math.sin(u)); c.rotate(t * 1.1); A.shape(lambda q: rrect(q, -55, -9, 55, 9, 6), H_("#e23b3b")); c.restore() if pen else None
    c.save(); c.translate(cx - 300 + 20 * math.sin(u * .7), cy + 330 + 20 * math.cos(u)); c.rotate(-.4 + .3 * math.sin(u)); A.shape(lambda q: rrect(q, -36, -48, 36, 48, 12), H_("#ffd23f")); c.restore()
def counter(c, t):
    A = Art(c, 7, OLC); x0 = ASTX + 610; A.shape(lambda q: rrect(q, x0, 1180, x0 + 280, 1420, 18), H_("#1d1b33"))
    text(c, "DAYS IN SPACE", x0 + 140, 1240, 29, H_("#9fd6ff")); n = 1 if t < 42.1 else min(340, 1 + int((t - 42.1) / 1.4 * 339))
    q = 1 + .12 * math.sin(math.pi * cl(((t - 42.1) % .2) / .2)) if 42.1 < t < 43.5 else 1.0
    c.save(); c.translate(x0 + 140, 1335); c.scale(q, q); text(c, str(n), 0, 35, 100, H_("#35e08a")); c.restore(); c.new_path()
def home(c, t):
    x0, x1 = HOME; room(c, x0, x1, "#ffe9d2", "#f8d6b0", "#b98a5e"); ceiling(c, x0, x1, "#c98f5e"); divider(c, x0, "#3a3d70")
    P.sofa(c, x0 + 330, FY, 1.2, "#2bb5a5"); P.picture(c, x0 + 330, 1020, 1.0); P.window(c, x1 - 300, 1000, 1.0)
def kitchen(c, t):
    x0, x1 = KITCH; room(c, x0, x1, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    P.window(c, x0 + 260, 1000, 1.0); P.kitchen_unit(c, x0 + 330, FY, 1.6, "#2bb5a5", width=420, hob=True, sink=False); P.fridge(c, x1 - 200, FY, 1.5)
    A = Art(c, 6, OLC); cx = KCHART; A.shape(lambda q: rrect(q, cx - 90, 900, cx + 90, FY - 20, 12), H_("#fff6d8"))
    for i, y in enumerate(range(920, FY - 20, 20)):
        c.set_source_rgb(*OLC); c.set_line_width(3 if i % 5 else 5); c.new_path(); c.move_to(cx + 90, y); c.line_to(cx + (70 if i % 5 else 58), y); c.stroke()
def world(c, t, v):
    lo, hi = v.x - W / v.z - 150, v.x + W / v.z + 150
    def vis(r): return r[1] > lo and r[0] < hi
    if vis(BED): bedroom(c, t, 0)
    if vis(STREET): street(c, t)
    if vis(CLASS): classroom(c, t)
    if vis(SPACE): space(c, t)
    if vis(HOME): home(c, t)
    if vis(KITCH): kitchen(c, t)
    if vis(BEDB): bedroom(c, t, DX)

# ======================================================== people
CHEER = dict(L=(60, 120, False), R=(60, 120, False)); HEADPAT = dict(L=(180, 180, True), R=(20, 10, False))
CLUTCH = dict(L=(-80, 70, True), R=(-80, 70, True)); TOAST = dict(L=(20, 10, False), R=(10, 150, False)); THUMB = dict(L=(20, 10, False), R=(30, 180, False))
def mark(c, cx, y, label, k, col="#1d1b33", w=170, right=170):
    if k <= 0: return
    c.set_source_rgb(*H_(col)); c.set_line_width(8); c.new_path(); c.move_to(cx - w, y); c.line_to(cx - w + (w + right) * ease(min(1, k)), y); c.stroke()
    if k > .3 and label: text(c, label, cx - 128, y - 12, 34, H_(col)); c.new_path()
def bracket(c, x, y0, y1, k, col="#e23b3b"):
    if k <= 0: return
    c.set_source_rgb(*H_(col)); c.set_line_width(8); c.new_path(); yy = y0 + (y1 - y0) * ease(min(1, k))
    c.move_to(x - 20, y0); c.line_to(x + 20, y0); c.move_to(x, y0); c.line_to(x, yy); c.move_to(x - 20, yy); c.line_to(x + 20, yy); c.stroke()
def lerp_pose(a, b, u):
    u = cl(u); out = {}
    for s_ in ("L", "R"):
        A, B = a[s_], b[s_]; out[s_] = (A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, B[2] if u > .5 else A[2])
    return out
def squash(c, x, fy, sy):
    c.translate(x, fy); c.scale(1 / math.sqrt(sy), sy); c.translate(-x, -fy)
LIE = (BEDX - 220, FY - 266)
def lying(c, t, exp, ox=0):
    c.save(); c.translate(LIE[0] + ox, LIE[1]); c.rotate(-math.pi / 2 + .1); A_(c, "kid", PJ, 0, 572, 1.0, t, exp, dict(L=(3, 2, False), R=(3, 2, False)), 1); c.restore()
    nb = BEDX - 20 + ox; b = 5 * math.sin(t * 2); A = Art(c, 8, OLC)
    A.poly([(nb - 110, FY - 300 - b), (nb + 370, FY - 270), (nb + 378, FY - 48), (nb - 118, FY - 48)], H_("#3fa7ff"), smooth=False)
    A.poly([(nb - 110, FY - 300 - b), (nb - 40, FY - 298 - b), (nb - 46, FY - 48), (nb - 118, FY - 48)], (1, 1, 1), smooth=False)
def ghost(c, t, x):
    c.push_group(); A_(c, "kid", ME, x - 135, FY + 20, 1.0, t, "happy", P0, 1); c.pop_group_to_source(); c.paint_with_alpha(.42)
def chart_boy(c, t, ox, sc, exp, pose, marks=True, gap=0.0, plus=0.0, jy=0.0, st=PJ, bx=0.0, f1=False, **kw):
    fy = FY + 20; x = CHARTX + ox; lab = not (3.95 < t < 6.05)                    # the crash zoom would show cut-off labels
    if marks:
        mark(c, x, boy_top(1.0), "7AM" if lab else "", 1.0 if t < 1 or ox else cl((t - .2) / .3))
        if f1: mark(c, x, boy_top(SHORT), "", 1.0, "#e23b3b", 70)                # frame 1: NOW line only under the real kid
        else: mark(c, x, boy_top(SHORT), "NOW" if lab else "", 1.0 if t < 1 or ox else cl((t - .5) / .3), "#e23b3b")
    A_(c, "kid", st, x + bx, fy + jy, sc, t, exp, pose, 1, **kw)
    if gap > 0: bracket(c, x + 200, boy_top(1.0), boy_top(SHORT), gap); BUBS.append(("q", x + 200, boy_top(1.0), 0, 0, "2 cm", min(1.0, gap), 58, "#ff5a5a", ""))
    if plus > 0: BUBS.append(("q", x + 200, boy_top(1.0), 0, 0, "+2 cm", min(1.0, plus), 58, "#4be08f", ""))
def bed_people(c, t, ox):
    x = CHARTX + ox
    if t < 6.0 or t > 51.2:                                                       # frame 1 / loop end: shrunk at the chart
        if t < 1.3 or t > 51.2:
            ghost(c, t, CHARTX + ox); chart_boy(c, t, ox, SHORT, "shocked", P0, shake=1.6, gap=1.0, bx=60, f1=True)
        else: chart_boy(c, t, ox, SHORT, "unsure", HEADPAT, gap=(t - 4.0) / .3 if t > 4.0 else 0, bx=60 * (1 - ease(cl((t - 1.3) / .4))))
        return
    if 13.08 <= t < 16.72:                                                        # morning: alarm, out of bed, gravity
        if t < 13.4: lying(c, t, "sleep", ox); SP(WINX + 200, 1250, 0, "RING!", (t - 13.08) % .6 / .6 * 1.2, 60, "#e23b3b"); return
        bx = BEDX + 380; fy = FY + 20 + JY(t, 13.4, 90, .45)
        if t < 14.64: A_(c, "kid", PJ, bx, fy, 1.0, t, "happy", CHEER, 1); return
        k = ease(cl((t - 14.64) / .35)); sy = 1 - .15 * k + .03 * math.sin((t - 14.64) * 18) * k
        c.save(); squash(c, bx, fy, sy); A_(c, "kid", PJ, bx, fy, 1.0, t, "shocked", dict(L=(-25, 45, False), R=(-25, 45, False)), 1, shake=1.5); c.restore()
        for i, (dx, y0, y1) in enumerate(((-165, 1130, 1250), (165, 1130, 1250))):    # GRAVITY arrows pressing on his shoulders
            u = ((t - 14.64) * 1.8 + i / 2) % 1; ax = bx + dx; ay = y0 + (y1 - y0) * u
            A = Art(c, 7, OLC); A.poly([(ax - 22, ay - 80), (ax + 22, ay - 80), (ax + 22, ay), (ax + 48, ay), (ax, ay + 60), (ax - 48, ay), (ax - 22, ay)], H_("#e23b3b"), smooth=False)
        SP(bx, 1100, 0, "GRAVITY", min(1.0, (t - 14.64) / .3), 56, "#ffffff")
        return
    if 25.2 <= t < 27.45:                                                         # bedtime: shrunk
        chart_boy(c, t, ox, SHORT, "sad", HEADPAT, gap=1.0 if t > 25.6 else 0); return
    if 27.45 <= t < 33.44:                                                        # asleep, time-lapse
        lying(c, t, "sleep", ox); SP(LIE[0] + 60 + ox, LIE[1] - 200, 0, "z z z", (t - 27.5) % 1.3, 50, "#ffffff"); return
    if 33.44 <= t < 34.84:                                                        # wakes up taller
        chart_boy(c, t, ox, 1.0, "happy", CHEER, plus=(t - 33.7) / .3, jy=JY(t, 33.44, 60, .4)); return
    if 34.84 <= t < 36.4:                                                         # every single day: up, down, up, down
        day = night_k(t) < .5; chart_boy(c, t, ox, 1.0 if day else SHORT, "happy" if day else "tired", CHEER if day else P0); return
    lying(c, t, "sleep", ox)                                                      # otherwise he's in bed
def street_people(c, t, fy):
    if not (16.5 < t < 18.2): return
    u = cl((t - 16.6) / 1.4); x = 520 + 560 * u; per, spd = SD.gait("kid", ME, "walk")
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, x - 120, fy - 500, x - 30, fy - 300, 22), H_("#7b5cff"))   # school bag
    SD.draw(c, "kid", ME, x, abs(x) / spd, "walk", "happy", fy)
def class_people(c, t, fy):
    sfy = FY - 70
    for i, kx in enumerate((CK1, CK2)):
        A_(c, "kid", KIDS[i], kx, sfy, 1.0, t, "idle", dict(L=(20, 10, False), R=(q6(-15 + 8 * math.sin(t * 6 + i), 1), 100, False), legs="sit"), 40 + i); desk(c, kx)
    if t < 19.24:
        slump = ease(cl((t - 18.0) / .4)) * 40
        A_(c, "kid", ME, CBOY, sfy + slump, 1.0, t, "tired", dict(L=(-15, 100, False), R=(-15, 100, False), legs="sit"), 1); desk(c, CBOY)
        if t > 18.3: SP(CBOY, sfy - 640, 0, "sigh...", (t - 18.3) / 1.0, 46, "#ffffff")
        return
    A_(c, "kid", KIDS[2], CBOY, sfy, 1.0, t, "idle", dict(P0, legs="sit"), 43); desk(c, CBOY)
    if t < 20.76:                                                                 # hauls the giant bag off the hook
        STRAP = dict(L=(-40, 100, False), R=(-40, 100, False)); u = ease(cl((t - 19.3) / .35)); f2 = fy + 18 * u + JY(t, 19.3, -30, .35)
        A = Art(c, 8, OLC); bt = f2 - 560 - 200 * u                           # giant backpack swings up onto his back
        sway = 14 * math.sin((t - 19.3) * 7) * u; bx_ = BAGX + sway; f2 += 10 * abs(math.sin((t - 19.3) * 7)) * u; tilt = .05 * math.sin((t - 19.3) * 7) * u
        c.save(); c.translate(bx_, f2); c.rotate(tilt); c.translate(-bx_, -f2)
        A.limb([(bx_ - 70, bt + 4), (bx_, bt - 50), (bx_ + 70, bt + 4)], 18, H_("#4b36b0"))
        A.shape(lambda q: rrect(q, bx_ - 200, bt, bx_ + 200, bt + 520, 60), H_("#7b5cff")); A.shape(lambda q: rrect(q, bx_ - 150, bt + 40, bx_ + 150, bt + 150, 30), H_("#6a4ee0"))
        c.restore(); c.save(); squash(c, bx_, f2, 1 - .05 * u); A_(c, "kid", ME, bx_, f2, 1.0, t, "scared", STRAP, 1, shake=2.2)
        hh = hand("kid", ME, STRAP, f2, 1.0, bx_)
        for sx in (-1, 1): h_ = hh["L" if sx < 0 else "R"]; A.limb([(bx_ + sx * 82, f2 - 405), (h_[0], h_[1] - 8), (bx_ + sx * 96, f2 - 262)], 22, H_("#4b36b0"))
        for s_ in ("L", "R"): A.ell(hh[s_][0], hh[s_][1], 24, 26, ME["skin"])
        c.restore()
        SP(BAGX, fy - 830, 0, "HEAVY!", min(1.0, (t - 19.5) / .3), 60, "#e23b3b")
        return
    u = cl((t - 20.76) / 1.8); x = BAGX + 30 + 120 * u; per, spd = SD.gait("kid", ME, "walk")
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, x - 150, fy - 540, x - 20, fy - 260, 30), H_("#7b5cff"))
    ff = fy + 6 * abs(math.sin(t * 7)); SD.draw(c, "kid", ME, x, abs(x) / spd * .8, "walk", "tired", ff)
    if t > 20.9:                                                                  # scanner window on his body: the disc squashes every step
        k = back(min(1.0, (t - 20.9) / .25), 1.5); cx, cy = x + 8, ff - 390; c.save(); c.translate(cx, cy); c.scale(k, k)
        rrect(c, -95, -125, 95, 125, 26); c.set_source_rgba(*H_(XBG[0]), .95); c.fill_preserve(); c.save(); c.clip()
        st = abs(math.sin((t - 20.76) * 6.5)); c.scale(.24, .24); big_disc(c, t, 0, 0, 1 - .4 * st, .5, 0); c.restore()
        rrect(c, -95, -125, 95, 125, 26); c.set_source_rgb(*CYAN); c.set_line_width(7); c.stroke(); c.restore()
def float_astro(c, t, x, fy, sc, exp, pose, rot):
    cy = fy - 420 * sc; c.save(); c.translate(x, cy); c.rotate(rot); c.translate(-x, -cy); A_(c, "man", ASTRO, x, fy, sc, t, exp, pose, 9); c.restore()
def space_people(c, t, fy):
    lift = ease(cl((t - 36.62) / .95)); ffy = FY + 20 - 420 * lift + 22 * math.sin((t - 36.85) * 2.2) * lift
    if t < 38.64:
        arm = 40 * lift; float_astro(c, t, ASTX, ffy, 1.0, "shocked" if 36.8 < t < 37.6 else "happy", dict(L=(arm, 60 * lift, False), R=(arm, 60 * lift, False)), .2 * math.sin((t - 36.85) * 1.1) * lift)
        if lift > .05: floaters(c, t, ASTX, ffy - 450)
        if 37.0 < t < 38.6: SP(ASTX + 330, ffy - 820, 0, "WHOA!", min(1.0, (t - 37.0) / .3), 54, "#2a6fd6")
        counter(c, t); return
    if t < 42.08:
        g = ease(cl((t - 38.7) / .7)); sc = 1.0 + .05 * g; ffy = FY - 400 + 22 * math.sin((t - 36.85) * 2.2); rb = FY - 400
        rx = ASTX + 230; A = Art(c, 6, OLC); A.shape(lambda q: rrect(q, rx - 50, rb - 980, rx + 50, rb, 12), H_("#fff6d8"))
        for i, y in enumerate(range(int(rb) - 960, int(rb), 20)): c.set_source_rgb(*OLC); c.set_line_width(3 if i % 5 else 5); c.new_path(); c.move_to(rx - 50, y); c.line_to(rx - (32 if i % 5 else 20), y); c.stroke()
        top0, top1 = ffy - 852, ffy - 852 * sc
        c.set_dash([16, 10]); c.set_source_rgb(*OLC); c.set_line_width(5); c.new_path(); c.move_to(ASTX + 120, top0); c.line_to(rx + 50, top0); c.stroke(); c.set_dash([])
        float_astro(c, t, ASTX, ffy, sc, "happy" if t > 39.3 else "shocked", CHEER, .05 * math.sin((t - 38.6) * 1.3)); floaters(c, t, ASTX - 60, ffy - 450, pen=False)
        if t > 39.4: bracket(c, rx + 70, top0, top1, (t - 39.4) / .3, "#35a36a"); SP(rx + 215, top0 + 10, 0, "+5 cm", min(1.0, (t - 39.6) / .4), 66, "#35a36a")
        counter(c, t); return
    if t < 44.3: float_astro(c, t, ASTX + 260, FY - 60, .8, "happy", CHEER, (t - 42.08) * 2.9)            # a slow somersault while the days fly by
    counter(c, t)
def home_people(c, t, fy):
    if not t > 43.9: return
    if t < 45.6:
        jy = JY(t, 44.1, 70, .45)
        A_(c, "man", TWIN_B, TW2, fy, 1.0, t, "happy", dict(L=(-5, 5, False), R=(10, 15, False)), 6, hop=int(10 * abs(math.sin(t * 8))))
        A_(c, "man", TWIN_A, TW1, fy + jy, 1.06, t, "happy", dict(L=(70, 160 + 18 * math.sin(t * 12), False), R=(10, 15, False)), 5)
        SP(TW1 - 60, fy - 960, 0, "I'M BACK!", min(1.0, (t - 44.3) / .4), 56, "#ffd23f"); return
    tip = 16 * ease(cl((t - 46.3) / .25)) * (1 - ease(cl((t - 47.55) / .2))) + (3 * math.sin(t * 40) if 46.55 < t < 47.5 else 0)
    A_(c, "man", TWIN_A, TW1, fy, 1.06, t, "smug", dict(L=(15, 30, False), R=(15, 30, False)), 5, lean=-4 * ease(cl((t - 45.8) / .4)))
    A_(c, "man", TWIN_B, TW2, fy - tip, 1.0, t, "shocked" if t < 46.3 or t > 47.6 else "scared", dict(L=(-10, 20, False), R=(-10, 20, False)), 6, shake=1.2 if 46.3 < t < 47.6 else 0)
    t1, t2 = fy - 852 * 1.06, fy - 852
    c.set_dash([14, 9]); c.set_source_rgb(*OLC); c.set_line_width(5); c.new_path(); c.move_to(TW1 - 100, t1); c.line_to(TW2 + 130, t1); c.move_to(TW2 - 100, t2); c.line_to(TW2 + 130, t2); c.stroke(); c.set_dash([])
    bracket(c, TW2 + 145, t1, t2, (t - 45.9) / .3); SP((TW1 + TW2) / 2, t1 - 40, 0, "2 INCHES (5 cm)", min(1.0, (t - 46.1) / .4), 50, "#e23b3b")
def kitchen_people(c, t, fy):
    if not t > 47.9: return
    MEAS = dict(L=(20, 10, False), R=(95, 135, False)); u = ease(cl((t - 48.45) / .35)) * (1 - ease(cl((t - 49.85) / .25)))
    mpose = lerp_pose(P0, MEAS, u)
    if t > 48.9: mark(c, KCHART, boy_top(1.0), "", cl((t - 48.9) / .3), "#35a36a", 90, 90)
    A_(c, "mom", MUMK, KMUM, fy, 1.0, t, "happy", mpose if t < 50.0 else CLUTCH, 12, hop=int(8 * abs(math.sin(t * 7))) if t > 50.2 else 0)
    if t < 50.04:
        A_(c, "kid", ME, KBOY, fy, 1.0, t, "happy", TOAST, 1)
        h = hand("kid", ME, TOAST, fy, 1.0, KBOY)["R"]; A = Art(c, 6, OLC); A.shape(lambda q: rrect(q, h[0] - 34, h[1] - 70, h[0] + 34, h[1], 14), H_("#e2a85a")); A.ell(h[0], h[1], 26, 28, ME["skin"])
        return
    jy = JY(t, 50.05, 30, .3); A_(c, "kid", ME, KCHART, fy + jy, 1.0, t, "happy", TOAST, 1)
    h = hand("kid", ME, TOAST, fy + jy, 1.0, KCHART)["R"]; A = Art(c, 6, OLC); A.shape(lambda q: rrect(q, h[0] - 34, h[1] - 70, h[0] + 34, h[1], 14), H_("#e2a85a")); A.ell(h[0], h[1], 26, 28, ME["skin"])
    SP(KCHART, boy_top(1.0) - 30, 0, "TALLEST!", min(1.0, (t - 50.2) / .4), 58, "#35a36a")
def people(c, t, v):
    fy = FY + 20; vx = v.x
    if -1600 < vx < 400 and t < 51.0: bed_people(c, t, 0)
    if 200 < vx < 2000: street_people(c, t, fy)
    if 1800 < vx < 3700: class_people(c, t, fy)
    if 3500 < vx < 5500: space_people(c, t, fy)
    if 5300 < vx < 7000: home_people(c, t, fy)
    if 6800 < vx < 8500: kitchen_people(c, t, fy)
    if vx > 8350 and t > 50.8: bed_people(c, t, DX)

# ======================================================== the X-ray screens (screen space)
XBG = ("#0b1e2e", "#12384a"); BONE = H_("#f2efe6"); DISC = H_("#4fb3ff"); CYAN = (.55, .9, 1.0)
def xbg(c, k):
    c.set_source(lin(0, 1920, (0, XBG[0]), (1, XBG[1]))); c.paint_with_alpha(k)
    c.set_source_rgba(*CYAN, .07 * k); c.set_line_width(2)
    for gx in range(0, 1080, 90): c.new_path(); c.move_to(gx, 0); c.line_to(gx, 1920); c.stroke()
    for gy in range(0, 1920, 90): c.new_path(); c.move_to(0, gy); c.line_to(1080, gy); c.stroke()
def xgrid(c, k):
    c.set_source_rgba(*CYAN, .07 * k); c.set_line_width(2)
    for gx in range(-1080, 2160, 90): c.new_path(); c.move_to(gx, -1000); c.line_to(gx, 3000); c.stroke()
    for gy in range(-990, 3000, 90): c.new_path(); c.move_to(-1080, gy); c.line_to(2160, gy); c.stroke()
def silhouette(c, cx, top, s, a=1.0):
    c.save(); c.translate(cx, top); c.scale(s, s); c.set_source_rgba(*CYAN, .14 * a); c.set_line_width(7)
    c.new_path(); c.arc(0, 120, 115, 0, 6.3); c.fill_preserve(); c.set_source_rgba(*CYAN, .8 * a); c.stroke()
    c.new_path(); rrect(c, -150, 250, 150, 800, 90); c.set_source_rgba(*CYAN, .14 * a); c.fill_preserve(); c.set_source_rgba(*CYAN, .8 * a); c.stroke()
    for sx in (-1, 1):
        c.new_path(); rrect(c, sx * 200 - 40, 270, sx * 200 + 40, 760, 40); c.set_source_rgba(*CYAN, .14 * a); c.fill_preserve(); c.set_source_rgba(*CYAN, .8 * a); c.stroke()
        c.new_path(); rrect(c, sx * 40 - 55, 760, sx * 40 + 55, 1260, 50); c.set_source_rgba(*CYAN, .14 * a); c.fill_preserve(); c.set_source_rgba(*CYAN, .8 * a); c.stroke()
    c.restore()
def spine(c, cx, y0, y1, n, t, appear=1.0, glow=0.0, poke=-1, squish=0.0, sweep=None):
    A = Art(c, 6, OLC); h = (y1 - y0) / n
    for i in range(n):
        k = cl(appear * n - (n - 1 - i)) if appear < 1 else 1.0
        if k <= 0: continue
        yb = y1 - (i + .5) * h; q = back(min(1, k), 1.6)
        A.shape(lambda qq, yb=yb, q=q: rrect(qq, cx - 62 * q, yb - h * .3, cx + 62 * q, yb + h * .3, 12), BONE)
        if i < n - 1 and k >= 1:
            yd = yb - h * .5; sq = (1 - .45 * squish) if i == poke else 1.0
            if sweep is not None: glow = cl((sweep - (n - 2 - i) * .11) / .15)
            wob = 1 + .06 * math.sin(t * 12 + i) * glow
            A.ell(cx, yd, 58 * wob / sq ** .5, h * .2 * sq, DISC if glow > 0 else H_("#8fb8d6"))
            if glow > 0: c.set_source_rgba(.4, .8, 1, .35 * glow); c.new_path(); c.arc(cx, yd, 80, 0, 6.3); c.fill()
def big_disc(c, t, cx, cy, sy=1.0, water=1.0, wob=1.0):
    """one disc close-up, sandwiched between two vertebrae"""
    A = Art(c, 10, OLC); hy = 150 * sy
    def vert(y0, y1):                                                             # a vertebra: body + side wings
        ym = (y0 + y1) / 2; A.shape(lambda q: rrect(q, cx - 470, ym - 34, cx + 470, ym + 34, 30), H_("#e4ddcc")); A.shape(lambda q: rrect(q, cx - 360, y0, cx + 360, y1, 60), BONE)
    for k in (1, 2):                                                              # the rest of the stack, above and below
        o = k * 560; A.ell(cx, cy - o, 330, 150, H_("#5c93c4")); A.ell(cx, cy + o, 330, 150, H_("#5c93c4"))
        vert(cy - o - 410, cy - o - 180); vert(cy + o + 180, cy + o + 410)
    vert(cy - hy - 260, cy - hy - 30); vert(cy + hy + 30, cy + hy + 260)
    w = 1 + .05 * math.sin(t * 11) * wob; A.ell(cx, cy, 330 * w / sy ** .3, hy, H_("#7fc4ff"))
    A.ell(cx, cy, 210 * w / sy ** .3, hy * .66, H_("#bfe6ff"))                                     # jelly middle
    c.set_source_rgba(1, 1, 1, .7); c.new_path(); c.arc(cx - 90, cy - hy * .35, 24, 0, 6.3); c.fill()
    if water > 0:
        c.set_source_rgba(.15, .5, .95, .55 * water); c.set_line_width(7)
        for k in range(2):
            c.new_path(); yy = cy + hy * (.05 + .25 * k)
            for i in range(41): xx = cx - 170 + i * 8.5; c.line_to(xx, yy + 10 * math.sin(i * .5 + t * 7 + k))
            c.stroke()
def drop(c, x, y, s, a=1.0):
    if s < .02 or a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(0, -34); c.curve_to(22, -6, 26, 10, 0, 26); c.curve_to(-26, 10, -22, -6, 0, -34)
    c.set_source_rgba(.2, .6, 1, a); c.fill_preserve(); c.set_source_rgba(*OLC, a); c.set_line_width(5); c.stroke(); c.restore()
XC1 = [(6.0, 540, 1150, 1.0, 0.0), (7.7, 540, 1180, 1.15, .03), (8.15, 515, 1150, 1.28, 0.0), (9.5, 565, 1150, 1.3, -.03), (9.8, 595, 1140, 1.27, 0.0), (10.72, 610, 1150, 1.3, .035)]
XC2 = [(10.72, 540, 1150, 1.0, 0.0), (11.9, 525, 1110, 1.06, -.05), (12.35, 545, 1180, 1.08, .03), (13.1, 560, 1160, 1.1, .06)]
def xcam(t, K): return tuple(kf([(a[0], a[j]) for a in K], t) for j in (1, 2, 3, 4))
XKS, XKF = 1.9, 2010; SP0, SP1 = 1250, 1640                                         # kid in the scanner: scale, feet; spine top/bottom
def xmap(t, x, y):
    fx_, fy2, z, r = xcam(t, XC1); dx, dy = (x - fx_) * z, (y - fy2) * z
    return 540 + dx * math.cos(r) - dy * math.sin(r), 1150 + dx * math.sin(r) + dy * math.cos(r)
def arrow(c, x0, y0, x1, y1, k):
    if k <= 0: return
    c.set_source_rgba(1, 1, 1, min(1.0, k)); c.set_line_width(6); c.new_path(); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    a = math.atan2(y1 - y0, x1 - x0); c.new_path(); c.move_to(x1, y1)
    for s_ in (-1, 1): c.line_to(x1 - 26 * math.cos(a + s_ * .5), y1 - 26 * math.sin(a + s_ * .5))
    c.close_path(); c.fill()
def pill_text(c, x, y, txt, k, size, col):
    if k <= 0: return
    q = back(min(1, k / .3), 1.8); y2 = y - 40 * k; c.save(); c.translate(x, y2); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt)
    rrect(c, -e[2] / 2 - 34, -size * .95, e[2] / 2 + 34, size * .4, 28); c.set_source_rgba(.03, .08, .14, .9); c.fill(); c.restore()
    pop_text(c, x, y, txt, k, size, col)
def xray_ui(c, t):
    # ---- 6.0-13.1: the spine, the discs, one disc close-up
    if 5.95 < t < 13.1:
        k = min(cl((t - 5.95) / .2), cl((13.1 - t) / .15)); c.save(); c.set_source(lin(0, 1920, (0, XBG[0]), (1, XBG[1]))); c.paint_with_alpha(k)
        if t < 10.72:
            fx_, fy2, z, r = xcam(t, XC1); c.save(); c.translate(540, 1150); c.rotate(r); c.scale(z, z); c.translate(-fx_, -fy2)
            xgrid(c, k)
            sq = max(0.0, math.sin(math.pi * cl((t - 9.7) / .7))) if t > 9.6 else 0.0
            exp = "unsure" if t < 7.4 else ("shocked" if t < 9.7 else ("scared" if t < 10.0 else "happy"))
            A_(c, "kid", ME, 540, XKF, XKS, t, exp, dict(L=(28, 25, False), R=(28, 25, False)), 1, shake=2.0 if 9.7 < t < 10.1 else 0)
            c.save(); rrect(c, 540 - 150, SP0 - 25, 540 + 150, SP1 + 20, 34); c.set_source_rgba(*H_(XBG[0]), .94 * k); c.fill_preserve(); c.clip()
            c.set_source_rgba(*CYAN, .18); c.set_line_width(3)
            for gy in range(int(SP0) - 20, int(SP1) + 20, 24): c.new_path(); c.move_to(390, gy); c.line_to(690, gy); c.stroke()
            ys = SP0 - 25 + (SP1 - SP0 + 45) * (((t - 6.0) * .7) % 1); c.set_source_rgba(*CYAN, .35); c.rectangle(390, ys - 6, 300, 12); c.fill()   # scan line
            spine(c, 540, SP0, SP1, 12, t, cl((t - 6.05) / 1.6), cl((t - 8.15) / 1.4), poke=6, squish=sq, sweep=t - 8.15 if t > 8.1 else -1)
            c.restore(); c.new_path(); rrect(c, 540 - 150, SP0 - 25, 540 + 150, SP1 + 20, 34); c.set_source_rgba(*CYAN, k); c.set_line_width(8); c.stroke()
            if t > 9.6:                                                           # a finger pokes one disc
                hs = SP1 - SP0; yd = SP1 - 6.5 * hs / 12 - hs / 24; tx = 540 + 66 - 18 * sq; A = Art(c, 7, OLC)
                A.limb([(tx + 460, yd + 260), (tx + 210, yd + 80)], 96, H_("#e9eef7")); A.limb([(tx + 230, yd + 92), (tx + 150, yd + 40)], 70, ME["skin"]); A.ell(tx + 130, yd + 30, 62, 52, ME["skin"])
                A.limb([(tx + 100, yd + 6), (tx, yd)], 30, ME["skin"]); A.ell(tx + 14, yd - 2, 9, 7, H_("#f7d9c4"))
            c.restore()
            def lab(txt, wx, wy, sx, col, k2):
                X, Y = xmap(t, wx, wy); pill_text(c, X + sx, Y + 22, txt, k2, 50, col)
                c.set_source_rgba(1, 1, 1, min(1.0, k2)); c.set_line_width(4); c.new_path(); c.move_to(X + sx * .55, Y); c.line_to(X + 8 * (1 if sx > 0 else -1), Y); c.stroke()
            if 7.0 < t < 9.6: lab("BONES", 602, SP0 + 60, 210, "#f2efe6", min(1.0, (t - 7.0) / .3))
            if 8.4 < t < 9.6: lab("DISCS", 482, SP1 - 140, -190, "#7fd0ff", min(1.0, (t - 8.4) / .3))
            if t > 9.85 and sq > .05: X, Y = xmap(t, 560, SP1 - 6.5 * (SP1 - SP0) / 12); pill_text(c, X + 40, Y - 120, "squish!", min(1.0, (t - 9.85) / .3), 60, "#ffd23f")
        else:
            fx_, fy2, z, r = xcam(t, XC2); z *= .8 + .2 * ease(cl((t - 10.72) / .3)); c.save(); c.translate(540, 1150); c.rotate(r); c.scale(z, z); c.translate(-fx_, -fy2)
            xgrid(c, k)
            boing = math.exp(-max(0.0, t - 10.8) * 2.2) * math.sin((t - 10.8) * 14) if t > 10.8 else 0
            c.translate(540, 1150); c.scale(.62, .62); c.translate(-540, -1150)
            big_disc(c, t, 540, 1150, 1.0 + .22 * boing, cl((t - 11.9) / .4), wob=1.6)
            if t > 12.0:
                for i in range(5): drop(c, 260 + i * 140, 1150 + 40 * math.sin(t * 6 + i), .9 * cl((t - 12.0 - i * .08) / .2))
                for i in range(7):                                                # bubbles rising inside the jelly
                    u = ((t - 12.0) * .9 + i / 7) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - u)); c.new_path(); c.arc(400 + i * 45, 1230 - 160 * u, 9 + 4 * (i % 3), 0, 6.3); c.fill()
            c.restore()
            if t > 11.0:
                k2 = min(1.0, (t - 11.0) / .3); pill_text(c, 135, 1080, "JELLY", k2, 50, "#bfe6ff"); pill_text(c, 135, 1145, "CUSHION", k2, 50, "#bfe6ff")
                arrow(c, 160, 1190, 268, 1165, k2)
            if t > 12.0: k2 = min(1.0, (t - 12.1) / .3); pill_text(c, 945, 1250, "WATER", k2, 56, "#7fd0ff"); arrow(c, 900, 1260, 700, 1190, k2)
        c.restore()
    # ---- 20.76-22.5: inset while he walks: the disc squashes on every step
    if False:
        k = min(cl((t - 20.9) / .2), 1.0); r = 190 * back(k, 1.5); c.save(); c.translate(270, 790)
        c.new_path(); c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*H_(XBG[0])); c.fill(); c.new_path(); c.arc(0, 0, r, 0, 6.3); c.clip()
        st = abs(math.sin((t - 20.76) * 6.5)); c.scale(.42, .42); big_disc(c, t, 0, 0, 1 - .35 * st, .5, 0); c.restore()
        c.new_path(); c.arc(270, 790, r, 0, 6.3); c.set_source_rgb(*CYAN); c.set_line_width(10); c.stroke()
    # ---- 22.5-24.24: squeezed, water squirts out
    if 22.45 < t < 24.3:
        k = min(cl((t - 22.45) / .15), cl((24.3 - t) / .1)); c.save(); xbg(c, k)
        ph = ((t - 22.5) / .55) % 1; sq = math.sin(math.pi * min(1, ph / .5)) if ph < .5 else 0; base = 1 - .38 * ease(cl((t - 22.5) / 1.6))
        big_disc(c, t, 540, 1150, base - .18 * sq, .4 * base, 0)
        for i in range(8):
            u = cl((ph - .08) / .6); side = -1 if i % 2 else 1
            if 0 < u < 1: drop(c, 540 + side * (300 + 330 * u), 1150 - 170 * math.sin(math.pi * u) + (i // 2) * 34 - 50, 1.8, 1 - u)
        pop_text(c, 540, 760, "SQUEEZE!", (t - 22.6) % .55 / .55 * 1.3, 64, "#ffd23f")
        c.restore()
    # ---- 24.24-25.36: you sink
    if 24.2 < t < 25.45:
        k = min(cl((t - 24.2) / .1), cl((25.45 - t) / .15)); c.save(); xbg(c, k)
        s_ = ease(cl((t - 24.4) / .5)) * 70; silhouette(c, 540, 600 + s_, .95, k); spine(c, 540, 870 + s_, 1380 + s_, 12, t, 1, 0)
        c.set_dash([20, 12]); c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(6); c.new_path(); c.move_to(220, 640); c.line_to(860, 640); c.stroke(); c.set_dash([])
        pop_text(c, 540, 620, "THIS MORNING", 1.0, 44, "#ffd23f")
        if t > 24.8: pop_text(c, 870, 680, "-2 cm", min(1.0, (t - 24.8) / .3), 66, "#e23b3b")
        c.restore()
    # ---- 29.17-31.0: asleep: the disc soaks the water back up
    if 29.3 < t < 33.4:
        k = min(cl((t - 29.3) / .2), cl((33.4 - t) / .15)); r = 230 * back(min(1, k), 1.5); c.save(); c.translate(770, 1300)
        c.new_path(); c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*H_(XBG[0])); c.fill(); c.new_path(); c.arc(0, 0, r, 0, 6.3); c.clip()
        g = ease(cl((t - 29.4) / 1.4)); c.scale(.5, .5); big_disc(c, t, 0, 0, .6 + .4 * g, g, .3)
        for i in range(6):
            u = ((t - 29.3) * 1.2 + i / 6) % 1; ang = i * 1.05; drop(c, math.cos(ang) * 420 * (1 - u), math.sin(ang) * 300 * (1 - u), .8, 1 - .3 * u)
        if t > 32.15:                                                             # ...like a sponge
            sk = ease(cl((t - 32.15) / .3)); sw = 1 + .14 * ease(cl((t - 32.4) / .7)) + .03 * math.sin(t * 9); c.save(); c.scale(sw, sw); A = Art(c, 9, OLC)
            c.push_group(); A.shape(lambda q: rrect(q, -330, -150, 330, 190, 50), H_("#ffd23f")); A.shape(lambda q: rrect(q, -330, -210, 330, -120, 30), H_("#35a36a"))
            for hx, hy, hr in ((-210, -40, 26), (-70, -60, 14), (80, -30, 30), (240, -55, 16), (-250, 90, 18), (-100, 70, 34), (70, 125, 14), (215, 80, 28), (-10, 15, 12), (150, 10, 10), (-160, 140, 11)):
                A.ell(hx, hy, hr, hr * .8, H_("#e0a400"))
            c.pop_group_to_source(); c.paint_with_alpha(sk); c.restore()
        c.restore(); c.new_path(); c.arc(770, 1300, r, 0, 6.3); c.set_source_rgb(*CYAN); c.set_line_width(10); c.stroke()
        if 29.6 < t < 32.2: pop_text(c, 770, 1640, "SOAKING UP", min(1.0, (t - 29.6) / .3), 46, "#9fd6ff")
        if t > 32.25: pop_text(c, 770, 1640, "SPONGE!", min(1.0, (t - 32.25) / .3), 54, "#ffd23f")

def S_world(c, lt): BUBS.clear(); v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt): draw_bubs(c, lt); xray_ui(c, lt)
def title(c):
    rrect(c, 30, 230, 1050, 520, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "YOU'RE SHORTER RIGHT NOW", 540, 350, 66, "#ffffff", 14); outline_text(c, "THAN THIS MORNING", 540, 470, 78, "#ffd23f", 16)

# ======================================================== captions
PHRASES = ["You're shorter right now", "than you were this morning.", "Not a tiny bit.", "Almost two centimetres.", "Your spine is", "a stack of bones,",
           "and between each one", "is a squishy disc,", "like a little jelly cushion", "full of water.", "The second you", "get out of bed,", "gravity starts pressing down.",
           "Walking to school.", "Sitting in class.", "Carrying your bag.", "Every step squeezes", "a bit of water", "out of those discs...", "and you sink.", "By bedtime,",
           "you've shrunk.", "But then you lie down.", "And all night,", "the discs soak", "the water back up,", "like sponges.", "You wake up taller.", "Every single day.",
           "Now take gravity away", "completely.", "Astronauts in space", "can grow up", "to five centimetres.", "One astronaut", "spent a year in space", "and came home",
           "two inches taller", "than his identical", "twin brother.", "So if you ever", "need to be measured...", "do it at breakfast.", "Because right now..."]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = len(ph.split()); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        s_ = " ".join(w[0] for w in WORDS[a:b + 1]).rstrip(".,")
        c.select_font_face("Poppins", 0, 1); c.set_font_size(76); size = min(76, 76 * 820 / c.text_extents(s_)[2]); c.set_font_size(size); e = c.text_extents(s_); q = .9 + .1 * ease(cl((t - t0) / .1))
        c.save(); c.translate(540, 440); c.scale(q, q); rrect(c, -e[2] / 2 - 36, -66, e[2] / 2 + 36, 66, 32); c.set_source_rgba(.03, .03, .10, .93); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s_); c.restore(); return

TITLE_UNTIL = 2.68
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
XRAY = ((6.05, 13.05), (22.5, 24.25), (24.25, 25.4))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z
        if sp > 25 and not any(p <= t <= q for p, q in XRAY): img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        img = np.ascontiguousarray(img); s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if t >= TITLE_UNTIL: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "beats":
        for (t0, d), (t1, _) in zip(BEATS, BEATS[1:] + [(END, "")]): print(f"{t0:5.2f}-{t1:5.2f} ({t1 - t0:3.1f}s) {d}{'  <-- TOO LONG' if t1 - t0 > 2.05 else ''}")
    elif a[1] == "still": CC.stills(frame, a[2:], "/tmp/tl.png")
    elif a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite("/tmp/ts.png", np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "taller", "/home/claude/taller_v.mp4", only)
