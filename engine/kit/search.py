"""What if your search history went public for a day? (owner-approved script, 22 Dec 2026). Template: taller.py / readaloud2.py.
One continuous world, camera flies: billboard street > bedroom (7 a.m.) > kitchen (mom, egg) > school hall (screens, mirror) >
classroom (best friend, teacher, crush) > cafeteria > bedroom at night (the twist, phone) > billboard street (loop).
python3 search.py beats | sheet t.. | still t.. | render [ONLY=a,b]"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import readaloud as RA
from readaloud import (FY, cl, kf, q6, hand, phone, pop_text, blush, hearts, held_phone, room, ceiling, divider, desk, shades, thumb_at,
                       HOLD, MHOLD, POINTR, KIDS, MUMK, TEACHER, ADULTS)
import ctcam as CC
import side as SD
import numpy as np, cv2

JOB = "/home/claude/watchlumo-studio/jobs/2026-12-30-search"; END = 47.45
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json")) if not w.startswith("[")]
def WT(s, n=0): return [w[1] for w in WORDS if w[0].strip('.,?!"').lower() == s][n]

BEATS = [(0.0, "billboard: his searches, crowd points and films (frame 1)"), (1.5, "new row slides in, crowd laughs"), (2.95, "whip to bedroom, asleep"),
         (3.57, "7:00 alarm clock rings"), (4.6, "jumps up, grabs buzzing phone"), (5.3, "phone: ALERT, search history PUBLIC"), (6.3, "everyone's avatars flip to PUBLIC"),
         (7.08, "24:00:00 countdown"), (8.24, "kitchen: mom grins at her tablet, he walks in"), (10.0, "search 1 pops, mom giggles"), (11.56, "search 2, mom slaps the table laughing"),
         (13.36, "microwave: egg spins"), (14.16, "BOOM, egg explodes"), (15.28, "school hall: TVs show his search"), (16.48, "every screen, students film"),
         (17.6, "sunglasses, leans on locker"), (18.5, "slips, shades fly"), (19.47, "mirror: practises talking"), (20.8, "reflection, more gestures"),
         (22.0, "class: best friend's laptop"), (23.36, "friend's search pops, they lock hands"), (24.3, "friend slams his arm down"), (25.84, "teacher at the board"),
         (27.04, "teacher's search, sweating, points at the board"), (28.24, "class giggles"), (28.96, "crush looks at her phone"), (29.7, "she looks over at him"),
         (30.28, "her phone: she searched YOU, hearts"), (31.6, "cafeteria: nobody looks at anybody"), (32.6, "two glance, snap away"), (33.4, "everyone stares at the ceiling"),
         (34.24, "record scratch: night, in bed with phone"), (35.52, "phone: searches fly into SAVED cloud"), (36.84, "counter climbs"), (37.76, "NEW ACCOUNT, months fill"),
         (39.4, "every single one stamped KEPT"), (40.44, "18 MONTHS stamp"), (41.6, "OLDER ACCOUNT, months keep going"), (43.0, "thumb hits DELETE, rows poof"),
         (44.35, "6:59, thumb hovering over one search"), (45.6, "he looks at you"), (46.45, "7:00 flips, whip to the billboard (loop)")]

# ======================================================== layout
CITY = (-1700, 300); BED = (300, 1900); KITCH = (1900, 3500); HALL = (3500, 5450); CLASS = (5450, 7650); CAF = (7650, 9150)
BBX = -700                                                    # billboard
BEDX, NSX, WINB = 900, 1400, 520                              # bed, nightstand (alarm), window
TBX, MOMX, KIDK, MWX = 2450, 2450, 2800, 3130                 # kitchen table, mom, kid, microwave
TVS = (3800, 4110, 4420); S1, S2, LKX, MIRX = 3660, 4480, 4240, 4980
DSK, BFX, KDX, TCX, BOARD, CRX = 5850, 5740, 5960, 6420, (6520, 6940), 7280
CAFT = (8000, 8700)
FRIEND, CRUSH = KIDS[0], KIDS[4]; TEACHER = dict(TEACHER, beard=None, glasses=True)
LIE = (BEDX - 220, FY - 266)

# ======================================================== camera
F1 = (BBX, 1080, 1.0)
CAMK = [
    (0, *F1), (1.5, BBX, 1065, 1.05), (1.68, BBX + 400, 1250, 2.0), (3.25, BBX + 400, 1240, 2.12),
    (3.55, BEDX + 120, 1400, 1.35), (3.7, NSX - 20, 1430, 2.4), (4.5, NSX - 20, 1430, 2.55), (4.75, BEDX + 60, 1380, 1.45), (5.25, BEDX + 60, 1380, 1.5),
    (5.3, BEDX + 60, 1380, 1.5), (8.1, BEDX + 120, 1380, 1.5),                                  # phone UI covers 5.3-8.2
    (8.45, TBX + 120, 1300, 1.25), (9.9, TBX + 140, 1300, 1.3), (10.1, (MOMX + KIDK) / 2 - 20, 1250, 1.55), (11.4, (MOMX + KIDK) / 2 - 20, 1250, 1.6), (11.7, TBX + 170, 1280, 1.4), (13.2, TBX + 170, 1280, 1.45),
    (13.5, MWX - 20, 1340, 1.8), (14.1, MWX - 20, 1340, 1.9), (14.3, MWX - 20, 1330, 1.65), (15.1, MWX - 20, 1330, 1.68),
    (15.5, 3900, 1260, 1.2), (16.4, 4000, 1260, 1.22), (16.7, 4200, 1180, 1.5), (17.4, 4340, 1180, 1.5), (17.7, LKX + 20, 1320, 1.45), (18.45, LKX + 20, 1320, 1.5), (18.75, LKX - 300, 1650, 1.3), (19.3, LKX - 300, 1650, 1.33),
    (19.6, MIRX + 60, 1250, 1.45), (20.7, MIRX + 60, 1250, 1.5), (20.95, MIRX - 20, 1200, 1.8), (21.8, MIRX - 20, 1200, 1.85),
    (22.15, DSK, 1360, 1.3), (23.2, DSK, 1360, 1.34), (23.5, DSK, 1420, 1.75), (24.25, DSK, 1420, 1.8), (24.4, DSK, 1400, 2.05), (25.6, DSK, 1400, 1.95),
    (26.0, TCX + 160, 1250, 1.25), (26.9, TCX + 170, 1250, 1.28), (27.15, TCX + 200, 1220, 1.4), (28.1, TCX + 210, 1220, 1.44), (28.35, TCX - 280, 1350, 1.15), (28.85, TCX - 260, 1350, 1.17),
    (29.1, CRX, 1370, 1.6), (30.2, CRX - 20, 1350, 1.9),
    (31.75, CAFT[0] + 200, 1330, 1.12), (32.5, CAFT[0] + 260, 1330, 1.14), (32.75, CAFT[1] - 100, 1330, 1.45), (33.3, CAFT[1] - 100, 1330, 1.5), (33.55, (CAFT[0] + CAFT[1]) / 2, 1300, 1.0), (34.1, (CAFT[0] + CAFT[1]) / 2, 1300, 1.03),
    (34.45, BEDX + 40, 1380, 1.45), (35.4, BEDX + 60, 1380, 1.55), (36.7, BEDX + 60, 1380, 1.55), (36.85, BEDX - 60, 1150, 2.5), (37.65, BEDX - 60, 1140, 2.7), (41.55, BEDX - 60, 1140, 2.7), (41.65, BEDX - 40, 1190, 2.2), (42.35, BEDX - 50, 1170, 2.45), (44.2, BEDX - 50, 1170, 2.45),   # phone UI covers 35.5-44.3
    (44.45, BEDX + 190, 1380, 1.2), (45.5, BEDX + 200, 1370, 1.26), (45.75, NSX - 40, 1450, 2.3), (46.8, NSX - 40, 1450, 2.45),
    (47.08, *F1), (END, *F1)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        sh = 10 * math.exp(-max(0.0, t - 14.16) * 5) * math.sin(t * 60) if t > 14.16 else 0
        sh += 8 * math.exp(-max(0.0, t - 24.4) * 5) * math.sin(t * 60) if t > 24.4 else 0
        return CC.View(x + 2 * math.sin(t * .9) + sh, y + 2 * math.sin(t * 1.1), max(1.0, z), 0)
CAM = Cam()

# ======================================================== screen-space bubbles, pops, search bars
BUBS = []
def SP(wx, wy, dy, txt, k, size=58, col="#ffd23f"): BUBS.append(("p", wx, wy, 0, dy, txt, k, size, col))
def SS(wx, wy, dy, txt, k, size=40): BUBS.append(("s", wx, wy, 0, dy, txt, k, size, None))
def sbar(c, x, y, txt, k, size=40, avatar=None, clamp=True):
    """a search bar: white pill, magnifier, the search typed in"""
    if k <= 0: return
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt); h = size * 1.9; w = e[2] + h * 1.5 + (h * 1.1 if avatar else 0)
    if clamp: x = min(max(x, w / 2 + 22), 1058 - w / 2); y = max(y, 590)
    q = max(.01, back(min(1.0, k / .3), 1.8)); c.save(); c.translate(x, y); c.scale(q, q)
    rrect(c, -w / 2 + 6, -h / 2 + 10, w / 2 + 6, h / 2 + 10, h / 2); c.set_source_rgba(0, 0, 0, .25); c.fill()
    rrect(c, -w / 2, -h / 2, w / 2, h / 2, h / 2); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(5); c.stroke()
    mx = -w / 2 + h * .55; c.set_source_rgb(*H_("#8a8fa3")); c.set_line_width(5); c.new_path(); c.arc(mx - 3, -4, size * .3, 0, 6.3); c.stroke()
    c.new_path(); c.move_to(mx + size * .18, size * .18); c.line_to(mx + size * .42, size * .42); c.stroke()
    tx = -w / 2 + h * 1.0
    if avatar: avatar(c, tx + h * .42, 0, h * .42); tx += h * 1.1
    c.set_source_rgb(*OLC); c.move_to(tx, size * .36); c.show_text(txt); c.new_path(); c.restore()
def draw_bubs(c, t):
    v = CAM(t)
    for b in BUBS:
        kind, wx, wy, dx, dy, txt, k, size, col = b; sx, sy = (wx - v.x) * v.z + 540, (wy - v.y) * v.z + 960
        if not (-200 < sx < 1280 and -80 < sy < 2000): continue
        if kind == "s": sbar(c, sx + dx, sy + dy, txt, k, size)
        else: pop_text(c, min(max(sx, 170), 910), max(sy + dy, 680), txt, k, size, col)
def JY(t, t0, h, d=.5):
    u = (t - t0) / d
    return -h * 4 * u * (1 - u) if 0 < u < 1 else 0.0
def lerp_pose(a, b, u):
    u = cl(u); out = {}
    for s_ in ("L", "R"):
        A, B = a[s_], b[s_]; out[s_] = (A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, B[2] if u > .5 else A[2])
    if "legs" in a: out["legs"] = a["legs"]
    return out
def kid_face(c, x, y, r, st, exp, t=0.0):
    """a kid's head in a circle (avatars, reaction insets)"""
    c.save(); c.new_path(); c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*H_("#bfe3ff")); c.fill_preserve(); c.clip()
    s = r / 150; A_(c, "kid", st, x, y + 575 * s, s, t, exp, P0, 1); c.restore()
    c.new_path(); c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*OLC); c.set_line_width(max(3, r * .06)); c.stroke()
def me_avatar(c, x, y, r): kid_face(c, x, y, r, ME, "happy")

# ======================================================== sets
SEARCHES = ["why do i smell like soup", "can you sneeze in your sleep", "how to pretend you read the book", "is it weird to talk to my dog"]
def billboard(c, t):
    x0, x1, y0, y1 = BBX - 535, BBX + 535, 590, 1070; A = Art(c, 9, OLC)
    for px in (BBX - 300, BBX + 300): A.shape(lambda q, px=px: rrect(q, px - 26, y1, px + 26, FY, 8), H_("#5a6070"))
    A.shape(lambda q: rrect(q, x0 - 20, y0 - 20, x1 + 20, y1 + 20, 26), H_("#2a2d3a")); A.shape(lambda q: rrect(q, x0, y0, x1, y1, 16), H_("#eaf3ff"))
    me_avatar(c, x0 + 120, y0 + 200, 100); text(c, "YOU", x0 + 120, y0 + 345, 40, OLC); c.new_path()
    if (t * 2) % 1 < .6: c.set_source_rgb(*H_("#e23b3b")); c.new_path(); c.arc(x0 + 60, y0 + 40, 12, 0, 6.3); c.fill()
    text(c, "LIVE", x0 + 112, y0 + 51, 30, H_("#e23b3b")); c.new_path()
    c.save(); c.rectangle(x0 + 235, y0 + 10, x1 - x0 - 245, y1 - y0 - 20); c.clip()
    c.save(); c.translate(x0 + 245, y0 + 70); sb_world(c, SEARCHES[0], 50); c.restore()                # the big one
    for i, s_ in enumerate(SEARCHES[1:]):
        c.save(); c.translate(x0 + 245, y0 + 200 + i * 88); sb_world(c, s_, 34); c.restore()
    c.restore()
def multi_pill(c, lines, size):
    """one search bar wrapped onto several lines (left-anchored, world space)"""
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); w = max(c.text_extents(l)[2] for l in lines) + size * 2.8; lh = size * 1.3; h = lh * len(lines) + size * .8
    rrect(c, 0, 0, w, h, size * .9); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(4); c.stroke()
    c.set_source_rgb(*H_("#8a8fa3")); c.set_line_width(4); c.new_path(); c.arc(size * .95, size * 1.0, size * .28, 0, 6.3); c.stroke()
    for i, l in enumerate(lines): c.set_source_rgb(*OLC); c.move_to(size * 1.8, size * .4 + lh * (i + .75)); c.show_text(l); c.new_path()
def sb_world(c, txt, size):
    """a left-anchored search row drawn in world space"""
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(txt); h = size * 1.9; w = e[2] + h * 1.4
    rrect(c, 0, 0, w, h, h / 2); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(4); c.stroke()
    c.set_source_rgb(*H_("#8a8fa3")); c.set_line_width(4); c.new_path(); c.arc(h * .5, h * .46, size * .28, 0, 6.3); c.stroke()
    c.set_source_rgb(*OLC); c.move_to(h * .95, h * .5 + size * .36); c.show_text(txt); c.new_path()
def city(c, t):
    x0, x1 = CITY; c.set_source(lin(-200, FY, (0, "#7cc4ee"), (1, "#e9f6ff"))); c.rectangle(x0, -600, x1 - x0, FY + 600); c.fill()
    A = Art(c, 7, OLC)
    for i, bx in enumerate(range(x0 + 40, x1, 230)):                              # far buildings
        hgt = 520 + 180 * ((i * 37) % 3); A.shape(lambda q, bx=bx, hgt=hgt: rrect(q, bx, FY - 120 - hgt, bx + 200, FY - 100, 8), H_(("#b9c3d6", "#a7b4cb", "#c6cfdf")[i % 3]))
        for wy in range(int(FY - 80 - hgt), FY - 160, 70):
            for wx in (bx + 30, bx + 90, bx + 150): c.set_source_rgba(1, 1, 1, .55); c.rectangle(wx - 14, wy, 28, 36); c.fill()
    c.set_source_rgb(*H_("#c9c3b8")); c.rectangle(x0, FY - 110, x1 - x0, 1200); c.fill(); c.set_source_rgb(*H_("#9b958a")); c.rectangle(x0, FY - 14, x1 - x0, 30); c.fill()
    P.street_light(c, BBX - 760, FY - 100, 1.1); P.tree(c, BBX + 720, FY - 100, 1.0)
    billboard(c, t)
def bedroom(c, t):
    x0, x1 = BED; n = 1.0 if t > 34.2 and t < 46.42 else 0.0
    room(c, x0, x1, "#cfe3ff" if n < .5 else "#2c2f5e", "#b5cdf2" if n < .5 else "#3a3d70", "#c98f5e" if n < .5 else "#5a4a6a")
    ceiling(c, x0, x1, "#8aa6d6" if n < .5 else "#15162e", lamps=False); divider(c, x0, "#2c2f5e")
    P.window(c, WINB, 1000, 1.05, time="night" if n > .5 else "day"); P.bed(c, BEDX, FY, 1.6, "#7b5cff", "#ffffff", "#3fa7ff")
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, NSX - 90, FY - 300, NSX + 90, FY, 14), H_("#b07a45")); A.shape(lambda q: rrect(q, NSX - 70, FY - 260, NSX + 70, FY - 170, 10), H_("#8a5a2b"))
    alarm_clock(c, t, NSX, FY - 300)
    if n > .5: c.set_source_rgba(.05, .05, .15, .2); c.rectangle(x0, -600, x1 - x0, 3000); c.fill()
def alarm_clock(c, t, x, by):
    ring = 3.57 < t < 4.7 or 46.42 < t < 46.95; sh = 6 * math.sin(t * 70) if ring else 0; A = Art(c, 6, OLC)
    c.save(); c.translate(x + sh, by)
    A.shape(lambda q: rrect(q, -80, -120, 80, 0, 20), H_("#e23b3b")); A.shape(lambda q: rrect(q, -62, -102, 62, -22, 10), H_("#10142e"))
    if t < 4.7: hh = "6:59" if t < 3.57 else "7:00"
    elif 44.2 < t < 46.42: hh = "6:59"
    else: hh = "7:00" if t >= 46.42 else ("9:41" if t < 34 else "11:58")
    c.select_font_face("Poppins", 0, 1); c.set_font_size(48); e = c.text_extents(hh); c.set_source_rgb(*H_("#ff4d4d")); c.move_to(-e[2] / 2 - e[0], -45); c.show_text(hh); c.new_path(); c.restore()
    if ring: RA.waves(c, x + 95, by - 60, t, 1.0, 1, 160)
def kitchen(c, t):
    x0, x1 = KITCH; room(c, x0, x1, "#ffe7c2", "#ffd59a", "#c98f5e"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    P.window(c, x0 + 220, 1000, 1.0)
    A = Art(c, 8, OLC); A.shape(lambda q: rrect(q, MWX - 280, FY - 470, MWX + 280, FY, 10), H_("#2bb5a5")); A.shape(lambda q: rrect(q, MWX - 300, FY - 500, MWX + 300, FY - 465, 8), H_("#f2efe6"))
    microwave(c, t, MWX, FY - 500)
def microwave(c, t, x, by):
    A = Art(c, 8, OLC); boom = t > 14.16 and t < 34; k = ease(cl((t - 14.16) / .15)) if boom else 0
    A.shape(lambda q: rrect(q, x - 200, by - 250, x + 200, by, 22), H_("#dfe4ec")); A.shape(lambda q: rrect(q, x + 100, by - 225, x + 180, by - 25, 12), H_("#b9c0cc"))
    for i in range(3): A.ell(x + 140, by - 190 + i * 50, 14, 14, H_("#6a7080"))
    c.save(); rrect(c, x - 180, by - 230, x + 80, by - 20, 14); c.set_source_rgb(*H_("#ffe9a6" if 13.3 < t < 14.2 else "#2a2d3a")); c.fill_preserve(); c.clip()
    if t < 14.16 or not boom:
        a = (t - 13.3) * 4; ex = x - 50 + 50 * math.cos(a); A.ell(ex, by - 75, 32, 40, H_("#fff6e6"))
    else:
        for i in range(9): ang = i * .7; r_ = 30 + 70 * k; A.ell(x - 50 + r_ * math.cos(ang), by - 120 + r_ * .7 * math.sin(ang), 34, 26, H_("#ffd23f"))
        A.ell(x - 50, by - 120, 60, 44, H_("#ffffff"))
    c.restore()
    if boom:
        for i in range(10):                                                       # yolk flying out
            u = cl((t - 14.16) / .6); ang = -2.6 + i * .25; d = 80 + 420 * ease(u)
            A.ell(x - 50 + d * math.cos(ang), by - 120 + d * math.sin(ang) + 300 * u * u, 22 * (1 - .4 * u), 18 * (1 - .4 * u), H_("#ffd23f"))
def hall(c, t):
    x0, x1 = HALL; room(c, x0, x1, "#dfe8f2", "#c8d5e4", "#9aa6b5"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    A = Art(c, 7, OLC)
    for lx in range(x0 + 60, 4580, 130):                                          # lockers
        A.shape(lambda q, lx=lx: rrect(q, lx, 1180, lx + 120, FY - 20, 8), H_("#4f7fd9")); c.set_source_rgb(*OLC); c.set_line_width(4)
        for vy in (1230, 1250, 1270): c.new_path(); c.move_to(lx + 30, vy); c.line_to(lx + 90, vy); c.stroke()
        A.ell(lx + 100, 1480, 8, 8, H_("#d9e2f0"))
    for i, tx in enumerate(TVS): tv_screen(c, t, tx, 1075, i)
    c.set_source_rgb(*H_("#e9f2f2")); c.rectangle(4700, -600, x1 - 4700, FY + 600); c.fill()          # school toilets: tiles + mirror + sink + stalls
    c.set_source_rgba(.6, .7, .75, .5); c.set_line_width(2)
    for gx in range(4700, int(x1), 60): c.new_path(); c.move_to(gx, 700); c.line_to(gx, FY); c.stroke()
    for gy in range(700, FY, 60): c.new_path(); c.move_to(4700, gy); c.line_to(x1, gy); c.stroke()
    divider(c, 4700, "#3a3d70")
    A.shape(lambda q: rrect(q, MIRX - 230, 860, MIRX + 230, 1420, 30), H_("#c9ccd4")); A.shape(lambda q: rrect(q, MIRX - 205, 885, MIRX + 205, 1395, 20), H_("#d8f0ff"))
    A.shape(lambda q: rrect(q, MIRX - 200, 1500, MIRX + 200, 1560, 20), H_("#ffffff")); A.limb([(MIRX, 1560), (MIRX, FY)], 40, H_("#c9ccd4"))
    for sx_ in (4720, 5270):                                                      # toilet stalls either side
        A.shape(lambda q, sx_=sx_: rrect(q, sx_, 900, sx_ + 170, FY - 40, 10), H_("#7fb3d9")); A.ell(sx_ + (30 if sx_ > 5000 else 140), 1380, 10, 10, H_("#d9e2f0"))
    text(c, "TOILETS", MIRX, 820, 40, H_("#2a6fd6")); c.new_path()
TVTXT = ["how to look cool without trying", "is it normal to practise talking in the mirror"]
def tv_screen(c, t, x, y, i):
    A = Art(c, 7, OLC); A.shape(lambda q: rrect(q, x - 140, y - 90, x + 140, y + 90, 14), H_("#1d1b33"))
    c.save(); rrect(c, x - 125, y - 75, x + 125, y + 75, 8); c.set_source_rgb(*H_("#eaf3ff")); c.fill_preserve(); c.clip()
    if t > 15.28: kid_face(c, x - 75, y - 10, 42, ME, "shocked" if t < 17.5 else "smug", t); text(c, "SEARCHED:", x + 45, y - 35, 20, H_("#e23b3b")); c.new_path()
    s_ = TVTXT[0] if t < 19.4 else TVTXT[1]; c.select_font_face("Poppins", 0, 1); c.set_font_size(19)
    lines, cur = [], ""
    for w_ in s_.split():
        if c.text_extents((cur + " " + w_).strip())[2] > 140: lines.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    lines.append(cur)
    for j, ln in enumerate(lines[:4]): c.set_source_rgb(*OLC); c.move_to(x - 28, y + j * 22); c.show_text(ln)
    c.restore(); c.new_path()
def classroom(c, t):
    x0, x1 = CLASS; room(c, x0, x1, "#f4e3c1", "#ead3a8", "#b98a5e"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    A = Art(c, 9, OLC); b0, b1 = BOARD; A.shape(lambda q: rrect(q, b0, 880, b1, 1250, 16), H_("#2f5d46"))
    if t < 26.3: c.set_source_rgba(1, 1, 1, .85); c.select_font_face("Poppins", 0, 1); c.set_font_size(44); c.move_to(b0 + 60, 1000); c.show_text("2 + 2 = ?"); c.new_path()
    else:
        c.save(); c.translate((b0 + b1) / 2, 1060); q = max(.01, back(min(1.0, (t - 26.3) / .3), 1.6)); c.scale(q, q)
        c.set_source_rgb(*H_("#2a6fd6")); rrect(c, -210, -150, 210, 150, 14); c.fill(); text(c, "TEACHER SEARCHED:", 0, -95, 28, (1, 1, 1)); c.new_path()
        c.translate(-190, -60); multi_pill(c, ["how to look like you", "know the answer"], 28); c.restore()
    P.window(c, x0 + 160, 1000, .9); P.wall_clock(c, x1 - 160, 1000, .9, 11, 50)
def cafeteria(c, t):
    x0, x1 = CAF; room(c, x0, x1, "#e8f0d8", "#d8e4c0", "#b8a888"); ceiling(c, x0, x1); divider(c, x0, "#3a3d70")
    A = Art(c, 8, OLC); A.shape(lambda q: rrect(q, x0 + 200, 980, x0 + 700, 1150, 16), H_("#e2734a")); text(c, "LUNCH", x0 + 450, 1085, 60, (1, 1, 1)); c.new_path()
    P.window(c, x1 - 300, 1000, 1.0)
def world(c, t, v):
    lo, hi = v.x - W / v.z - 150, v.x + W / v.z + 150
    def vis(r): return r[1] > lo and r[0] < hi
    for r, fn in ((CITY, city), (BED, bedroom), (KITCH, kitchen), (HALL, hall), (CLASS, classroom), (CAF, cafeteria)):
        if vis(r): fn(c, t)

# ======================================================== people
CHEER = dict(L=(60, 120, False), R=(60, 120, False)); UP = dict(L=(20, 10, False), R=(135, 0, False)); UPL = dict(L=(135, 0, False), R=(20, 10, False))
WAVE = dict(L=(70, 160, False), R=(10, 15, False)); SIT = dict(P0, legs="sit")
def lying(c, t, exp):
    c.save(); c.translate(LIE[0], LIE[1]); c.rotate(-math.pi / 2 + .1); A_(c, "kid", ME, 0, 572, 1.0, t, exp, dict(L=(3, 2, False), R=(3, 2, False)), 1); c.restore()
    nb = BEDX - 20; b = 5 * math.sin(t * 2); A = Art(c, 8, OLC)
    A.poly([(nb - 110, FY - 300 - b), (nb + 370, FY - 270), (nb + 378, FY - 48), (nb - 118, FY - 48)], H_("#3fa7ff"), smooth=False)
    A.poly([(nb - 110, FY - 300 - b), (nb - 40, FY - 298 - b), (nb - 46, FY - 48), (nb - 118, FY - 48)], (1, 1, 1), smooth=False)
def bed_sit(c, t, exp, phone_on=True, jy=0.0):
    """sitting up in bed, legs under the blanket, phone in hand"""
    sfy = FY - 110 + jy; A_(c, "kid", ME, BEDX - 60, sfy, 1.0, t, exp, dict(HOLD, legs="sit"), 1, shake=1.2 if 34.24 < t < 34.7 else 0)
    if phone_on: held_phone(c, t, "kid", ME, BEDX - 60, sfy, HOLD, sit=True, thumb=True)
    nb = BEDX - 20; A = Art(c, 8, OLC); A.poly([(nb - 170, FY - 330), (nb + 370, FY - 300), (nb + 378, FY - 48), (nb - 180, FY - 48)], H_("#3fa7ff"), smooth=False)
def city_people(c, t, fy):
    FILM = dict(L=(20, 10, False), R=(140, 160, False)); FILML = dict(L=(140, 160, False), R=(20, 10, False)); PT = dict(L=(150, 175, False), R=(20, 10, False))
    crowd = [(BBX - 420, KIDS[2], FILM, "happy"), (BBX - 150, KIDS[5], PT, "happy"), (BBX + 120, KIDS[1], FILML, "happy")]
    for i, (x, st, pose, exp) in enumerate(crowd):
        hop = int(10 * abs(math.sin(t * 7 + i))); A_(c, "kid", st, x, fy - hop, 1.0, t, exp, pose, 30 + i)
        if pose is not PT:                                                        # phone held up, filming the billboard (we see its back)
            hp = hand("kid", st, pose, fy - hop, 1.0, x)["R" if pose is FILM else "L"]; A = Art(c, 6, OLC)
            A.shape(lambda q: rrect(q, hp[0] - 38, hp[1] - 150, hp[0] + 38, hp[1] - 10, 12), H_("#2a2d3a")); A.ell(hp[0] - 14, hp[1] - 122, 9, 9, H_("#555566")); A.ell(hp[0], hp[1], 24, 26, st["skin"])
            if ((t + i * .3) % .7) < .08: c.set_source_rgba(1, 1, .85, .95); c.new_path(); c.arc(hp[0] + 12, hp[1] - 122, 26, 0, 6.3); c.fill()
    A_(c, "kid", ME, BBX + 400, fy, 1.0, t, "shocked" if t < 1.6 or t > 46.5 else "scared", dict(L=(180, 180, True), R=(180, 180, True)), 1, shake=1.6)
def bed_people(c, t):
    if t < 3.57: lying(c, t, "sleep"); return
    if t < 4.6: lying(c, t, "shocked" if t > 3.8 else "sleep"); return
    if t < 8.4: bed_sit(c, t, "shocked", True, JY(t, 4.6, 80, .4)); return
    if 34.0 < t < 46.6:
        exp = "shocked" if t < 35.5 else ("scared" if t < 45.6 else "unsure")
        bed_sit(c, t, exp)
        if 34.3 < t < 35.4: SP(BEDX - 300, FY - 700, 0, "?!", min(1.0, (t - 34.3) / .25), 70, "#ffd23f")
        if 44.4 < t < 45.7: SP(BEDX + 140, FY - 780, 0, "...", ((t - 44.4) % .9) / .9 * 1.3, 60, "#ffffff")
        return
    lying(c, t, "sleep")
def kitchen_people(c, t, fy):
    tab = hand("mom", MUMK, MHOLD, fy, 1.0, MOMX)["R"]
    laugh = t > 10.1; hop = int(10 * abs(math.sin(t * 8))) if laugh else 0
    slap = 11.7 < t < 13.3 and ((t - 11.7) % .5) < .25
    pose = dict(MHOLD, L=(20, 10, False) if not laugh else (-60, 110, True))
    A_(c, "mom", MUMK, MOMX, fy, 1.0, t, "smug" if t < 10.0 else "happy", pose, 12, hop=hop)
    A = Art(c, 7, OLC); tx, ty = tab[0] - 40, tab[1] - 30
    A.shape(lambda q: rrect(q, tx - 140, ty - 95, tx + 140, ty + 95, 16), H_("#2a2d3a")); A.shape(lambda q: rrect(q, tx - 126, ty - 81, tx + 126, ty + 81, 8), H_("#f4f7fb"), ol=False)
    srch = "how to boil an egg" if t < 11.56 else "how long do you boil an egg"
    c.save(); c.translate(tx - 118, ty - 70); text(c, "MY SON'S SEARCHES", 118, 22, 17, H_("#e23b3b"), "c"); c.new_path()
    if t > 9.95: c.translate(0, 40); sbw = .5; c.scale(sbw, sbw); sb_world(c, srch, 30)
    c.restore()
    A.ell(tab[0], tab[1], 24, 26, MUMK["skin"])
    P.table(c, TBX, FY, 1.3, "#b07a45", w=460)
    if t < 9.3:
        u = cl((t - 8.3) / 1.0); x = 3050 - 250 * u; per, spd = SD.gait("kid", ME, "walk"); (walk_l(c, x, abs(x) / spd, fy) if u < 1 else A_(c, "kid", ME, KIDK, fy, 1.0, t, "happy", P0, 1))
    elif t < 13.36:
        st_ = 40 * ease(cl((t - 11.6) / .3)); A_(c, "kid", ME, KIDK + st_, fy + JY(t, 11.6, 30, .3), 1.0, t, "shocked" if t < 10.5 else "scared", dict(L=(-20, 40, False), R=(-20, 40, False)), 1, shake=1.0, lean=-6 * ease(cl((t - 10.3) / .4)))
        blush(c, KIDK + st_, fy - 535, cl((t - 10.2) / .4))
    if 14.16 <= t < 15.28: SP(MWX - 50, FY - 650, 0, "BOOM!", min(1.0, (t - 14.16) / .3), 80, "#ff5a2a")
def walk_l(c, x, ph, fy):
    c.save(); c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0); SD.draw(c, "kid", ME, x, ph, "walk", "happy", fy); c.restore()
def hall_people(c, t, fy):
    for i, (x, st) in enumerate(((S1, KIDS[1]), (S2, KIDS[3]))):
        if 15.3 < t < 19.4: A_(c, "kid", st, x, fy, 1.0, t, "happy", HOLD, 50 + i, hop=int(8 * abs(math.sin(t * 7 + i)))); held_phone(c, t, "kid", st, x, fy, HOLD, thumb=False)
        else: A_(c, "kid", st, x, fy, 1.0, t, "idle", P0, 50 + i)
    if t < 16.5:
        u = cl((t - 15.3) / 1.1); x = 3800 + 320 * u; per, spd = SD.gait("kid", ME, "walk"); SD.draw(c, "kid", ME, x, abs(x) / spd, "walk", "happy", fy)
    elif t < 17.6: A_(c, "kid", ME, 4120, fy, 1.0, t, "shocked", P0, 1, shake=1.2); blush(c, 4120, fy - 535, 1.0)
    elif t < 19.47:
        fall = ease(cl((t - 18.45) / .32)) if t > 18.45 else 0.0
        c.save(); c.translate(LKX, fy - 10); c.rotate(.12 - 1.66 * fall); c.translate(-LKX, -(fy - 10))
        A_(c, "kid", ME, LKX, fy, 1.0, t, "smug" if fall < .2 else "scared", dict(L=(20, 10, False), R=(-30, 40, False)) if fall < .2 else CHEER, 1)
        if fall < .2: shades(c, LKX, fy - 548)
        c.restore()
        if fall >= .2:                                                            # shades spin off in an arc
            u = cl((t - 18.5) / .7); c.save(); c.translate(LKX - 150 - 250 * u, fy - 560 - 300 * math.sin(math.pi * u) + 520 * u); c.rotate(u * 9); shades(c, 0, 0); c.restore()
        if t > 18.78:
            SP(LKX - 360, fy - 330, 0, "THUD!", min(1.0, (t - 18.78) / .3), 70, "#e23b3b")
            for i in range(4): c.set_source_rgba(1, 1, 1, .9 * (1 - cl((t - 18.78) / .5))); c.set_line_width(8); c.new_path(); c.move_to(LKX - 600 + i * 120, fy - 230); c.line_to(LKX - 620 + i * 120, fy - 300); c.stroke()
    if 19.47 <= t < 22.0:
        talk = math.sin(t * 14) > 0; arm = dict(L=(20, 10, False), R=(40 + 25 * math.sin(t * 5), 80, False))
        c.save(); rrect(c, MIRX - 205, 885, MIRX + 205, 1395, 20); c.clip(); c.translate(MIRX, 0); c.scale(-1, 1); c.translate(-MIRX, 0)
        c.push_group(); A_(c, "kid", ME, MIRX + 95, fy - 70, .92, t, "happy" if talk else "idle", arm, 1); c.pop_group_to_source(); c.paint_with_alpha(.85); c.restore()
        A_(c, "kid", ME, MIRX + 200, fy + 60, 1.0, t, "idle", arm, 1, view="back")
        if t > 20.8: SP(MIRX + 110, 1100, 0, "hey... what's up?", min(1.0, (t - 20.85) / .3), 36, "#ffffff")
WR_UP = None
def class_people(c, t, fy):
    sfy = FY - 70
    # best friend + kid at one desk: arm wrestle
    ww = cl((t - 23.4) / .3); slam = ease(cl((t - 24.3) / .2))
    if t < 23.4 or t > 26.0:
        A_(c, "kid", FRIEND, BFX, sfy, 1.0, t, "smug" if t > 22.6 else "idle", dict(L=(20, 10, False), R=(-20, 60, True), legs="sit"), 61)
        A_(c, "kid", ME, KDX, sfy, 1.0, t, "shocked" if 22.7 < t < 26.0 else "idle", SIT, 1)
    else:
        A_(c, "kid", FRIEND, BFX, sfy, 1.0, t, "smug" if slam < .5 else "happy", SIT, 61, shake=1.5 if slam < .1 else 0)
        A_(c, "kid", ME, KDX, sfy, 1.0, t, "scared" if slam < .5 else "sad", SIT, 1, shake=1.5 if slam < .1 else 0)
    desk(c, BFX); desk(c, KDX); laptop(c, t, BFX - 60, FY - 300)
    if 23.4 <= t <= 26.0:                                                         # arm wrestle on the desks
        wob = 8 * math.sin(t * 30) * (1 - slam); hx, hy = DSK + 130 * slam + wob, FY - 365 + 45 * slam; A = Art(c, 8, OLC)
        A.limb([(DSK - 120, FY - 315), (hx - 10, hy + 10)], 54, FRIEND["top"]); A.limb([(DSK + 120, FY - 315), (hx + 10, hy + 10)], 54, ME["top"])
        A.ell(hx - 18, hy, 40, 44, FRIEND["skin"]); A.ell(hx + 18, hy + 4, 40, 44, ME["skin"])
        if slam > .5: SP(DSK + 130, FY - 240, 0, "SLAM!", min(1.0, (t - 24.4) / .3), 70, "#e23b3b")
    if 23.36 <= t < 25.8: SS(BFX, FY - 1020, 0, "how to beat my best friend at everything", min(1.0, (t - 23.36) / .3), 34)
    # teacher
    tp = POINTR
    A_(c, "man", TEACHER, TCX, fy, 1.0, t, "happy" if t < 26.3 else "scared", tp, 70, shake=1.2 if 27.0 < t < 28.3 else 0)
    if 27.3 <= t < 28.22: SP(TCX + 230, 1450, 0, "uh... YES!", min(1.0, (t - 27.4) / .3), 48, "#ffffff")
    # crush
    look = t > 29.65; cr = dict(CRUSH, look=(-12, -2) if look else (6, 10))
    A_(c, "kid", cr, CRX, sfy, 1.0, t, "unsure" if not look else "idle", dict(HOLD, legs="sit"), 42); desk(c, CRX)
    held_phone(c, t, "kid", CRUSH, CRX, sfy, HOLD, sit=True, thumb=28.9 < t < 29.6)
    if look: blush(c, CRX, sfy - 410, cl((t - 29.7) / .3)); hearts(c, CRX - 200, sfy - 700, cl((t - 29.75) / .6))
    if 28.24 < t < 28.95:
        for i, kx in enumerate((KDX + 120, BFX - 160)): SP(kx, sfy - 760, 0, "hehe", min(1.0, (t - 28.3 - i * .1) / .25), 44, "#ffffff")
def laptop(c, t, x, y):
    A = Art(c, 6, OLC); A.shape(lambda q: rrect(q, x - 130, y - 170, x + 130, y - 6, 10), H_("#2a2d3a")); A.shape(lambda q: rrect(q, x - 118, y - 158, x + 118, y - 18, 6), H_("#f4f7fb"), ol=False)
    A.shape(lambda q: rrect(q, x - 150, y - 8, x + 150, y + 4, 4), H_("#9aa3b2"))
    if t > 22.3:
        c.save(); text(c, "HIS SEARCHES", x, y - 132, 17, H_("#e23b3b")); c.new_path(); c.translate(x - 110, y - 112); c.scale(.5, .5); multi_pill(c, ["how to beat my best", "friend at everything"], 30); c.restore()
def caf_people(c, t, fy):
    sfy = FY - 70
    seats = [(CAFT[0] - 160, KIDS[1], "front"), (CAFT[0] + 160, ME, "front"), (CAFT[1] - 160, KIDS[3], "front"), (CAFT[1] + 160, KIDS[2], "front")]
    for i, (x, st, view) in enumerate(seats):
        glance = 32.6 < t < 33.4 and i in (1, 2)
        lk = (14 if i % 2 else -14, -6) if not glance else ((10, 0) if i == 1 else (-10, 0))
        if t > 33.4: lk = (0, -12)
        s2 = dict(st, look=lk)
        A_(c, "kid", s2, x, sfy, 1.0, t, "unsure", SIT, 80 + i, view=view if not (glance and view == "back") else "front", shake=1.0 if glance and ((t - 32.6) % .4) < .2 else 0)
        if t > 31.7 and view == "front": blush(c, x, sfy - 410, .6)
    for tx in CAFT:
        P.table(c, tx, FY, 1.2, "#e9e2d0", w=560)
        for dx in (-160, 160):
            A = Art(c, 5, OLC); A.shape(lambda q, dx=dx: rrect(q, tx + dx - 80, FY - 212, tx + dx + 80, FY - 188, 6), H_("#9fd6ff"))
            A.ell(tx + dx - 35, FY - 222, 26, 14, H_("#ffd23f")); A.ell(tx + dx + 30, FY - 222, 30, 15, H_("#35a36a"))
    if t > 33.4: SP((CAFT[0] + CAFT[1]) / 2, FY - 900, 0, "...", ((t - 33.4) % .8) / .8 * 1.3, 70, "#ffffff")
def people(c, t, v):
    fy = FY + 20; vx = v.x
    if vx < 400: city_people(c, t, fy)
    if 0 < vx < 2200: bed_people(c, t)
    if 1700 < vx < 3700: kitchen_people(c, t, fy)
    if 3300 < vx < 5400: hall_people(c, t, fy)
    if 5000 < vx < 7300: class_people(c, t, fy)
    if 6900 < vx < 8800: caf_people(c, t, fy)

# ======================================================== phone screens (screen space)
def phone_frame(c, t, k, t0):
    c.set_source_rgba(.03, .03, .1, .9 * k); c.paint(); q = (.85 + .15 * ease(k)) * (1 + .05 * math.sin((t - t0) * 1.7)); c.translate(540 + 25 * math.sin((t - t0) * 1.1), 1030); c.rotate(.035 * math.sin((t - t0) * 1.2)); c.scale(q, q)
    A = Art(c, 12, OLC); A.shape(lambda q_: rrect(q_, -330, -540, 330, 540, 70), H_("#2a2d3a")); A.shape(lambda q_: rrect(q_, -290, -480, 290, 480, 40), H_("#f4f7fb"), ol=False)
    return A
AVC = [ME, KIDS[0], KIDS[1], KIDS[2], KIDS[3], KIDS[4], KIDS[5], dict(KIDS[2], top=H_("#7b5cff")), dict(KIDS[0], top=H_("#e23b3b"))]
def ui(c, t):
    # ---- 5.3-8.2: the alert on his phone
    k = min(cl((t - 5.3) / .2), cl((8.2 - t) / .2))
    if k > 0:
        c.save(); A = phone_frame(c, t, k, 5.3)
        if t < 6.3:
            u = max(.01, back(min(1.0, (t - 5.35) / .3), 1.6)); c.save(); c.scale(u, u); A.shape(lambda q: rrect(q, -260, -420, 260, -170, 30), H_("#e23b3b"))
            text(c, "ALERT", 0, -350, 60, (1, 1, 1)); text(c, "ALL SEARCH HISTORY", 0, -275, 38, (1, 1, 1)); text(c, "IS NOW PUBLIC", 0, -222, 38, H_("#ffd23f")); c.restore(); c.new_path()
            o = ease(cl((t - 5.7) / .4)); A.shape(lambda q: rrect(q, -90, 0, 90, 150, 20), H_("#ffd23f"))           # padlock pops open
            c.set_source_rgb(*OLC); c.set_line_width(22); c.new_path(); c.arc(0 + 60 * o, -20 - 40 * o, 62, math.pi, 0); c.stroke()
        elif t < 7.06:
            text(c, "EVERYONE'S SEARCHES:", 0, -390, 36, OLC); c.new_path()
            for i in range(9):
                gx, gy = -165 + (i % 3) * 165, -230 + (i // 3) * 200; kid_face(c, gx, gy, 70, AVC[i], "shocked", t) if i % 4 else kid_face(c, gx, gy, 70, AVC[i], "scared", t)
                if t > 6.35 + i * .08: tg = back(min(1.0, (t - 6.35 - i * .08) / .2), 1.6); c.save(); c.translate(gx, gy + 78); c.scale(tg, tg); A.shape(lambda q: rrect(q, -62, -20, 62, 20, 10), H_("#e23b3b")); text(c, "PUBLIC", 0, 11, 24, (1, 1, 1)); c.restore(); c.new_path()
        else:
            text(c, "PUBLIC FOR", 0, -260, 50, OLC); text(c, "ONE DAY", 0, -190, 64, H_("#e23b3b")); c.new_path()
            left = max(0, 24 * 3600 - int(max(0.0, t - 7.1) * 30)); hh, mm, ss = left // 3600, (left // 60) % 60, left % 60
            A.shape(lambda q: rrect(q, -250, -60, 250, 120, 30), H_("#10142e")); text(c, "%02d:%02d:%02d" % (hh, mm, ss), 0, 60, 88, H_("#4be08f")); c.new_path()
        c.restore()
        if 5.5 < t < 8.1: thumb_at(c, 640 + 30 * math.sin(t * 2), 1420 + 20 * math.sin(t * 3))
    # ---- 30.25-31.5: her phone: she searched YOU
    k = min(cl((t - 30.22) / .15), cl((31.55 - t) / .12))
    if k > 0:
        c.save(); A = phone_frame(c, t, k, 30.2); text(c, "RECENT SEARCHES", 0, -380, 36, H_("#8a8fa3")); c.new_path()
        c.save(); c.translate(-250, -300); sb_world(c, "cute puppies", 30); c.translate(0, 90); sb_world(c, "how to braid hair", 30); c.restore()
        u = back(min(1.0, (t - 30.3) / .3), 1.7); c.save(); c.translate(0, 40); c.scale(1.25 * u, 1.25 * u)
        rrect(c, -230, -60, 230, 60, 60); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*H_("#e23b5a")); c.set_line_width(7); c.stroke()
        me_avatar(c, -165, 0, 46); text(c, "YOUR NAME", 50, 14, 40, OLC); c.restore(); c.new_path()
        hearts(c, 0, -60, cl((t - 30.6) / .8)); hearts(c, 180, 200, cl((t - 30.8) / .7))
        c.restore()
    # ---- 35.5-44.3: the twist
    k = max(min(cl((t - 35.45) / .2), cl((36.8 - t) / .1)), min(cl((t - 37.7) / .12), cl((41.6 - t) / .1)), min(cl((t - 42.4) / .12), cl((44.32 - t) / .15)))
    if 36.8 <= t < 37.7 or 41.6 <= t < 42.4: k = 0.0
    if k > 0:
        zz = 1.0 + (.3 * back(min(1.0, (t - 40.44) / .25), 1.4) if 40.44 < t < 41.6 else 0) + (.25 * ease(cl((t - 42.8) / .3)) if t > 42.8 else 0)
        c.save(); c.translate(540, 1030 + (300 * ease(cl((t - 42.8) / .3)) if t > 42.8 else 0) + (150 if 40.44 < t < 41.6 else 0)); c.rotate(-.06 if 40.44 < t < 41.6 else 0); c.scale(zz, zz); c.translate(-540, -1030)
        A = phone_frame(c, t, k, 35.5); twist(c, t, A); c.restore()
        if 42.8 < t < 44.2: tp = ease(cl((t - 42.8) / .3)); thumb_at(c, 560 + 120 * (1 - tp), 1730 - 60 * tp + 200 * (1 - tp))
        if (35.6 < t < 36.8 or 37.7 < t < 41.6 or 42.4 < t < 42.8):              # his face reacting, bottom corner
            ex = "shocked" if t < 37.7 else ("scared" if t < 43.2 else "happy")
            r_ = 120 * back(min(1.0, (t - 35.6) / .3), 1.6); kid_face(c, 900, 1700, r_, ME, ex, t)
def twist(c, t, A):
    rows = ["why do i smell like soup", "how to boil an egg", "how to look cool", "is it weird to talk to my dog", "how to whistle"]
    if t < 37.76:
        text(c, "SEARCH HISTORY", 0, -400, 40, OLC); c.new_path()
        pulse = 1 + .12 * max(0.0, math.sin(math.pi * (((t - 35.7) / .3) % 1))) if t > 35.7 else 1.0; c.save(); c.translate(0, -240); c.scale(pulse, pulse); c.translate(0, 240)
        for pass_ in (0, 1):
            for (cx_, cy_, rx_, ry_) in ((0, -255, 120, 72), (-95, -225, 75, 52), (95, -225, 75, 52)):
                c.save(); c.translate(cx_, cy_); c.scale(rx_ + (7 if pass_ == 0 else 0), ry_ + (7 if pass_ == 0 else 0)); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore()
                c.set_source_rgb(*(OLC if pass_ == 0 else H_("#bfe3ff"))); c.fill()
        text(c, "SAVED", 0, -222, 36, H_("#2a6fd6")); c.new_path(); c.restore()
        n = int(1284 * ease(cl((t - 35.95) / 1.6))); text(c, "SAVED: {:,}".format(n), 0, -110, 40, H_("#e23b3b")); c.new_path()
        for i, r in enumerate(rows):
            u = cl((t - 35.7 - i * .2) / .45); y = 40 + i * 78 - 300 * ease(u); a = 1 - u
            if a > .02: c.save(); c.translate(-250, y); c.push_group(); sb_world(c, r, 28); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        return
    old = t > 41.6; text(c, "OLDER ACCOUNT" if old else "NEW ACCOUNT", 0, -400, 42, H_("#e2734a") if old else H_("#2a6fd6")); c.new_path()
    if not old: months = int(18 * ease(cl((t - 38.8) / 1.7))) if t > 38.8 else 0
    else: months = 18 + int((t - 41.6) * 14)
    show = min(months, 24)
    for i in range(24):                                                           # a calendar of months, filling up (DELETE wipes it row by row)
        gx, gy = -225 + (i % 6) * 90, -310 + (i // 6) * 90; filled = i < show; wiped = t > 43.05 + (i // 6) * .12
        A.shape(lambda q, gx=gx, gy=gy: rrect(q, gx - 38, gy - 34, gx + 38, gy + 34, 10), H_("#e3e8f0") if wiped or not (filled and (i < 18 or old)) else H_("#4be08f"))
        pu = cl((t - 43.05 - (i // 6) * .12) / .35)
        if 0 < pu < 1: c.set_source_rgba(.75, .78, .85, 1 - pu); c.new_path(); c.arc(gx, gy, 20 + 40 * pu, 0, 6.3); c.fill()
    if not old: text(c, "KEPT: %d MONTHS" % months, 0, 120, 46, OLC); c.new_path()
    else: text(c, "KEPT: %d MONTHS..." % months if t < 43.0 else ("KEPT UNTIL YOU" if t < 43.6 else "DELETED"), 0, 120, 44 if t < 43.6 else 64, OLC if t < 43.6 else H_("#35a36a")); c.new_path()
    if old and 43.0 < t < 43.6: text(c, "DELETE THEM", 0, 175, 44, H_("#e23b3b")); c.new_path()
    if t > 43.6: A.ell(0, 220, 46, 46, H_("#35a36a")); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.new_path(); c.move_to(-20, 220); c.line_to(-4, 238); c.line_to(24, 200); c.stroke()
    if 40.44 < t < 41.6:
        u = back(min(1.0, (t - 40.44) / .25), 1.8); c.save(); c.translate(0, -120); c.rotate(-.15); c.scale(u, u)
        rrect(c, -230, -70, 230, 70, 20); c.set_source_rgba(1, 1, 1, .9); c.fill_preserve(); c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(10); c.stroke(); text(c, "18 MONTHS", 0, 25, 70, H_("#e23b3b")); c.restore(); c.new_path()
    if 39.2 < t < 40.4:
        for i in range(3): c.save(); c.translate(-250, 230 + i * 78); sb_world(c, rows[i], 26); c.restore(); text(c, "KEPT", 200, 268 + i * 78, 30, H_("#e23b3b")); c.new_path()
    dk = 43.0 < t
    if old: A.shape(lambda q: rrect(q, -170, 300, 170, 400, 40), H_("#e23b3b") if not dk or ((t - 43.0) % .3) > .15 else H_("#ff8a8a")); text(c, "DELETE", 0, 366, 46, (1, 1, 1)) if old else None; c.new_path()
    if dk:
        for i in range(12): u = cl((t - 43.15) / .7); ang = i * .52; d = 80 + 300 * u; c.set_source_rgba(.6, .6, .7, 1 - u); c.new_path(); c.arc(d * math.cos(ang), -140 + d * math.sin(ang), 14 * (1 - u) + 2, 0, 6.3); c.fill()

def S_world(c, lt): BUBS.clear(); v = CAM(lt); world(c, lt, v); people(c, lt, v)
def U_world(c, lt): draw_bubs(c, lt); ui(c, lt)
def title(c):
    rrect(c, 30, 150, 1050, 410, 40); c.set_source_rgba(*H_("#10142e"), .94); c.fill()
    outline_text(c, "EVERY SEARCH YOU'VE EVER MADE", 540, 255, 56, "#ffffff", 12); outline_text(c, "IS ON A BILLBOARD", 540, 365, 80, "#ffd23f", 16)

# ======================================================== captions
PHRASES = ["Every search you've ever made", "is now on a billboard.", "At seven a.m.,", "everyone's search history", "went public.", "For one day.", "Your mom sees yours first.",
           "\"How to boil an egg.\"", "\"How long do you boil an egg.\"", "\"Why did my egg explode.\"", "At school,", "it's on every screen.", "\"How to look cool", "without trying.\"",
           "\"Is it normal to practise", "talking in the mirror.\"", "Your best friend's says,", "\"How to beat my best friend", "at everything.\"", "Your teacher's says,",
           "\"How to look like", "you know the answer.\"", "And your crush...", "searched your name.", "By lunch,", "nobody can look", "at anybody.", "But here's the twist.",
           "Your searches are", "already being saved.", "On newer accounts,", "every single one", "is kept for", "eighteen months.", "On older ones...", "until you delete them.",
           "So what's the first search", "you'd delete before seven a.m.?"]
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = len(ph.split()); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        s_ = " ".join(w[0] for w in WORDS[a:b + 1]).replace('"', ""); s_ = s_.rstrip(","); s_ = s_ if s_.endswith("a.m.") or s_.endswith("a.m.?") else s_.rstrip(".,")
        c.select_font_face("Poppins", 0, 1); c.set_font_size(76); size = min(76, 76 * 820 / c.text_extents(s_)[2]); c.set_font_size(size); e = c.text_extents(s_); q = .9 + .1 * ease(cl((t - t0) / .1))
        c.save(); c.translate(540, 440); c.scale(q, q); rrect(c, -e[2] / 2 - 36, -66, e[2] / 2 + 36, 66, 32); c.set_source_rgba(.03, .03, .10, .93); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s_); c.restore(); return

TITLE_UNTIL = 3.3
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
UIS = ((5.3, 8.2), (30.22, 31.55), (35.45, 36.8), (37.7, 41.6), (42.4, 44.32))
def frame(i):
    t = i / CC.FPS; img = _base(i)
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
        cv2.imwrite("/tmp/ss.png", np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "search", "/home/claude/search_v.mp4", only)
