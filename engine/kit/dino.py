"""You wake up 66 million years ago (owner-approved script, 27 Dec 2026). Rule 74: NO HARD CUTS.
World: BEDROOM (upstairs, window onto the jungle) | JUNGLE with your house + a life-size T. rex | LAB.
Moves: push to the window, fly OUT through the window to the house, whip to the lab and back, dive back IN through the window,
zoom into the clock -> spinning Earth -> fossil shell (graphic zoom-throughs), pull out to the sky, glide back to frame 1.
python3 dino.py sheet t.. | board | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import bodyswap as B
from bodyswap import (T, H_, Art, OLC, cairo, act, POSE, held_phone, HOLD, P, R, RR, grad, font, ltxt, ctxt, sact, phone_body, pov_hands,
                      tag, outline_text, glow, punch, karaoke, cl, kf, FY, CC, np, cv2, ease, back, rr, win, lerp, AMBER)
import sneeze as S
import acting

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/66mya/words.json"))]
END = 39.1
HERO = T.HERO; SCI1, SCI2 = S.SCI1, S.SCI2
M_ = 485                                   # world units per metre (a person ~850 units)
BR0, BR1 = 0, 1500                         # bedroom
JG0, JG1 = 1500, 7000                      # jungle (house + T. rex)
LB0, LB1 = 7000, 8400                      # lab
WIN = (860, 680, 1380, 1340)               # bedroom window (x0, y0, x1, y1)
HSX0, HSX1, HTOP = 2300, 4700, FY - 3300   # your house outside
HWIN = (3700, FY - 2650, 4200, FY - 2050)  # your bedroom window from outside
TRX = (4235, FY - 2420)                    # T. rex head (snout tip) outside, at the window
F1 = (1110, 1150, 1.3)
PH = (18.7, 20.35); CLK = (22.85, 24.85); EARTH = (24.75, 27.3); SHELL = (27.2, 28.65)
# one picture per phrase (owner rule): eye at the window (hook) | asleep at night | wake + year counter | "same bed" close | "same room" wide |
# push to the window | fly OUT: the jungle | outside your window: breath on the glass | pull back: the whole T. rex | ...
CAMK = [(0, *F1), (1.0, 1110, 1150, 1.5), (1.25, 600, 1350, 1.55), (2.0, 610, 1345, 1.6), (2.3, 600, 1300, 1.3), (3.9, 610, 1295, 1.36),
        (4.15, 560, 1420, 2.1), (4.85, 565, 1415, 2.2), (5.1, 720, 1180, .92), (5.7, 730, 1175, .95), (6.3, 1120, 1010, 1.9), (7.1, 1125, 1005, 2.1),
        (7.35, 1125, 1000, 4.0), (7.36, 6000, FY - 1900, 1.2), (7.9, 6000, FY - 1800, .48), (8.15, 6010, FY - 1800, .5), (8.6, 4120, FY - 2360, 2.0), (10.4, 4130, FY - 2350, 2.2),
        (11.3, 4700, FY - 2150, .36), (11.65, 4690, FY - 2150, .37),
        (13.5, 4200, FY - 2450, 1.1), (13.75, 4210, FY - 2450, 1.12),
        (14.1, 7650, 1250, .95), (16.7, 7660, 1245, 1.0), (17.05, 4230, FY - 2450, 1.25), (18.5, 4220, FY - 2440, 1.35),
        (18.7, 640, 1250, 1.3), (20.3, 900, 1400, 1.5), (20.9, 1240, 1500, 2.6), (21.3, 1240, 1500, 2.7), (21.6, 1120, 1010, 1.9), (22.85, 1125, 1005, 2.0),
        (28.6, 1125, 1005, 2.0), (28.61, 4300, FY - 2700, .36), (29.9, 4300, FY - 2650, .4), (30.2, 4650, FY - 2650, .95), (31.0, 4660, FY - 2640, 1.0),
        (31.35, 1050, 1150, 1.5), (33.2, 1060, 1140, 1.6),
        (33.5, 700, 1260, 1.25), (34.7, 720, 1250, 1.3), (35.0, 700, 1220, 1.15), (35.8, 705, 1215, 1.2), (36.1, 620, 1340, 1.5), (38.2, 625, 1330, 1.62), (38.75, *F1), (END, *F1)]
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 11 * math.sin(t * 2.1) / max(.6, z), y + 9 * math.sin(t * 2.9) / max(.6, z), max(.3, z), 0)
CAM = Cam()
def ui_on(t, w): return w[0] <= t < w[1]

# ------------------------------------------------ the T. rex (facing left; anchored at the snout tip)
def trex(c, sx, sy, s, t, sniff=0.0, look_up=0.0, mouth=0.0):
    u = M_ * s; A = Art(c, 8, OLC); body, belly, dark = H_("#6f7b4c"), H_("#b3a874"), H_("#55603a")
    hx, hy = sx + 14 * math.sin(t * 1.3), sy + 10 * math.sin(t * 2.1); br = 3.6                 # breathing / head bob
    bx, by = hx + 4.2 * u, hy + 1.35 * u + 6 * math.sin(t * 2)
    # tail
    A.shape(lambda q: (q.move_to(bx + 1.0 * u, by - .9 * u), q.curve_to(bx + 4 * u, by - 1.2 * u, bx + 7 * u, by - .6 * u, bx + 9.5 * u, by - .2 * u),
                       q.curve_to(bx + 7 * u, by + .3 * u, bx + 4 * u, by + .6 * u, bx + 1.0 * u, by + 1.0 * u), q.close_path()), body)
    # far leg
    A.limb([(bx + .4 * u, by + .6 * u), (bx - .2 * u, by + 2.4 * u), (bx + .3 * u, FY - 0 * u)], .7 * u, dark)
    # body
    A.ell(bx, by, 2.6 * u, 1.45 * u, body)
    A.shape(lambda q: (q.move_to(bx - 2.3 * u, by + .3 * u), q.curve_to(bx - 1.5 * u, by + 1.4 * u, bx + .8 * u, by + 1.5 * u, bx + 1.6 * u, by + .9 * u),
                       q.curve_to(bx + .5 * u, by + 1.0 * u, bx - 1.2 * u, by + .9 * u, bx - 2.3 * u, by + .3 * u), q.close_path()), belly)
    for i in range(5): c.set_source_rgba(*dark, .7); c.set_line_width(.12 * u); c.new_path(); c.move_to(bx - 1.6 * u + i * .7 * u, by - 1.3 * u); c.curve_to(bx - 1.4 * u + i * .7 * u, by - .7 * u, bx - 1.5 * u + i * .7 * u, by - .4 * u, bx - 1.7 * u + i * .7 * u, by - .2 * u); c.stroke()
    # near leg
    A.limb([(bx + .2 * u, by + .4 * u), (bx - .6 * u, by + 2.0 * u), (bx - .1 * u, FY - .05 * u)], .95 * u, body)
    A.ell(bx - .35 * u, FY - .12 * u, .75 * u, .2 * u, dark)
    # neck
    nk = .35 * look_up
    A.shape(lambda q: (q.move_to(bx - 1.9 * u, by - .9 * u), q.curve_to(bx - 2.8 * u, by - 1.6 * u, hx + 1.9 * u, hy - .2 * u, hx + 1.4 * u, hy + .1 * u),
                       q.line_to(hx + 1.6 * u, hy + .9 * u), q.curve_to(hx + 2.4 * u, hy + 1.2 * u, bx - 2.5 * u, by - .1 * u, bx - 2.2 * u, by + .2 * u), q.close_path()), body)
    # tiny arm
    A.limb([(bx - 2.0 * u, by + .1 * u), (bx - 2.5 * u, by + .5 * u), (bx - 2.7 * u, by + .35 * u)], .22 * u, body)
    # head (rotates up when it looks at the sky)
    c.save(); c.translate(hx + 1.3 * u, hy + .45 * u); c.rotate(.55 * look_up); c.translate(-(hx + 1.3 * u), -(hy + .45 * u))
    jaw = .25 * mouth
    A.shape(lambda q: (q.move_to(hx, hy + .25 * u), q.curve_to(hx + .2 * u, hy - .25 * u, hx + 1.0 * u, hy - .45 * u, hx + 1.7 * u, hy - .3 * u),
                       q.curve_to(hx + 2.0 * u, hy + .1 * u, hx + 1.9 * u, hy + .55 * u, hx + 1.6 * u, hy + .6 * u), q.line_to(hx + .1 * u, hy + .45 * u), q.close_path()), body)
    c.save(); c.translate(hx + 1.5 * u, hy + .5 * u); c.rotate(jaw); c.translate(-(hx + 1.5 * u), -(hy + .5 * u))
    A.shape(lambda q: (q.move_to(hx + .15 * u, hy + .45 * u), q.line_to(hx + 1.6 * u, hy + .55 * u), q.curve_to(hx + 1.5 * u, hy + .85 * u, hx + .8 * u, hy + .85 * u, hx + .2 * u, hy + .6 * u), q.close_path()), belly)
    c.restore()
    for i in range(8):                                                                                      # teeth
        tx = hx + .25 * u + i * .17 * u; c.set_source_rgb(.97, .95, .88); c.new_path(); c.move_to(tx, hy + .44 * u); c.line_to(tx + .05 * u, hy + .56 * u); c.line_to(tx + .1 * u, hy + .45 * u); c.fill()
    A.ell(hx + 1.15 * u, hy - .12 * u, .17 * u, .14 * u, H_("#f2d35a")); c.set_source_rgb(.08, .08, .06); c.new_path(); c.arc(hx + 1.12 * u, hy - .12 * u, .06 * u, 0, 6.3); c.fill()
    c.set_source_rgb(*dark); c.set_line_width(.06 * u); c.new_path(); c.move_to(hx + .95 * u, hy - .3 * u); c.line_to(hx + 1.35 * u, hy - .26 * u); c.stroke()
    nf = .045 * u * (1 + .8 * sniff * (.5 + .5 * math.sin(t * 14)))
    c.set_source_rgb(.1, .1, .08); c.new_path(); c.ellipse = None; c.save(); c.translate(hx + .15 * u, hy - .02 * u); c.scale(1.6, 1); c.arc(0, 0, nf, 0, 6.3); c.restore(); c.fill()
    c.restore()
def eye_teeth(c, x0, x1, y):
    c.set_source_rgb(*H_("#6f7b4c")); c.rectangle(x0, y - 40, x1 - x0, 400); c.fill()
    for i in range(int((x1 - x0) / 60)):
        tx = x0 + 10 + i * 60; c.set_source_rgb(.97, .95, .88); c.new_path(); c.move_to(tx, y); c.line_to(tx + 22, y + 70); c.line_to(tx + 44, y); c.fill()
        c.set_source_rgb(*OLC); c.set_line_width(3); c.new_path(); c.move_to(tx, y); c.line_to(tx + 22, y + 70); c.line_to(tx + 44, y); c.stroke()
def big_eye(c, cx, cy, r, t):
    """Frame 1: a T. rex eye filling the window."""
    c.set_source_rgb(*H_("#6f7b4c")); c.new_path(); c.arc(cx, cy, r * 2.2, 0, 6.3); c.fill()
    for i in range(14): a = i * .45; c.set_source_rgba(.33, .38, .22, .8); c.new_path(); c.arc(cx + r * 1.6 * math.cos(a), cy + r * 1.4 * math.sin(a), r * .28, 0, 6.3); c.fill()
    pw = .22 - .1 * (.5 + .5 * math.sin(t * 3))
    dart = r * .35 * math.sin(t * 2.3) * math.cos(t * .9)
    A = Art(c, 8, OLC); A.ell(cx, cy, r, r * .82, H_("#f0c33c")); A.ell(cx + dart, cy, r * pw, r * .72, H_("#151510"))
    c.set_source_rgba(1, 1, 1, .8); c.new_path(); c.arc(cx - r * .35, cy - r * .3, r * .14, 0, 6.3); c.fill()
    lid = .5 + .5 * math.sin(t * .8); c.set_source_rgb(*H_("#5a6640")); c.new_path(); c.arc(cx, cy, r * 1.04, math.pi, 2 * math.pi); c.fill()
def fog(c, x, y, k):
    if k <= 0: return
    for j in range(5): c.set_source_rgba(1, 1, 1, .22 * k); c.new_path(); c.arc(x + (j - 2) * 45, y + (j % 2) * 20, 70 + 30 * k, 0, 6.3); c.fill()

# ------------------------------------------------ jungle pieces
def fern(c, x, fy, s, col="#4f7a3e"):
    A = Art(c, 5, OLC)
    for i in range(7):
        a = -math.pi / 2 + (i - 3) * .32; L = 260 * s * (1 - abs(i - 3) * .08)
        A.shape(lambda q, a=a, L=L: (q.move_to(x, fy), q.curve_to(x + math.cos(a - .2) * L * .6, fy + math.sin(a - .2) * L * .6, x + math.cos(a) * L, fy + math.sin(a) * L, x + math.cos(a + .15) * L * 1.05, fy + math.sin(a + .15) * L * 1.05),
                                       q.curve_to(x + math.cos(a + .3) * L * .5, fy + math.sin(a + .3) * L * .5, x, fy, x, fy), q.close_path()), H_(col))
def cycad(c, x, fy, s):
    A = Art(c, 6, OLC); A.poly([(x - 40 * s, fy), (x + 40 * s, fy), (x + 30 * s, fy - 500 * s), (x - 30 * s, fy - 500 * s)], H_("#7a5a3a"), smooth=False)
    for j in range(8):
        a = math.pi + j * math.pi / 7; L = 420 * s
        A.shape(lambda q, a=a: (q.move_to(x, fy - 500 * s), q.curve_to(x + math.cos(a) * L * .5, fy - 500 * s + math.sin(a) * L * .5 - 80 * s, x + math.cos(a) * L, fy - 500 * s + math.sin(a) * L * .4, x + math.cos(a) * L * 1.05, fy - 500 * s + math.sin(a) * L * .4 + 40 * s),
                                q.curve_to(x + math.cos(a) * L * .5, fy - 480 * s, x, fy - 490 * s, x, fy - 500 * s), q.close_path()), H_("#5f8a45"))
def conifer(c, x, fy, s, col="#3f6a45"):
    A = Art(c, 6, OLC); A.poly([(x - 30 * s, fy), (x + 30 * s, fy), (x + 30 * s, fy - 300 * s), (x - 30 * s, fy - 300 * s)], H_("#6a4a30"), smooth=False)
    for k in range(4): A.poly([(x - (420 - k * 80) * s, fy - (250 + k * 420) * s), (x + (420 - k * 80) * s, fy - (250 + k * 420) * s), (x, fy - (900 + k * 420) * s)], H_(col), smooth=False)
def pterosaur(c, x, y, s, t):
    fl = math.sin(t * 6 + x) * .5; c.set_source_rgb(.25, .22, .25); c.new_path()
    c.move_to(x - 120 * s, y - 40 * s * fl); c.line_to(x, y); c.line_to(x + 120 * s, y - 40 * s * fl); c.line_to(x + 20 * s, y + 10 * s); c.line_to(x - 20 * s, y + 10 * s); c.close_path(); c.fill()
def volcano(c, x, fy, s):
    A = Art(c, 6, OLC); A.poly([(x - 900 * s, fy), (x - 150 * s, fy - 900 * s), (x + 150 * s, fy - 900 * s), (x + 900 * s, fy)], H_("#6a5a5e"), smooth=False)
    for j in range(4): c.set_source_rgba(.75, .72, .72, .6); c.new_path(); c.arc(x + j * 60 * s, fy - 1000 * s - j * 120 * s, (80 + j * 40) * s, 0, 6.3); c.fill()
def asteroid_light(c, x, y, k, r=26):
    if k <= 0: return
    glow(c, x, y, r * 10 * k, "#ffb060", .7 * k)
    for j in range(6):
        w = r * (1.6 - j * .22) * k; c.set_source_rgba(1, .55 + .07 * j, .25 + .1 * j, .5 * k); c.set_line_width(w); c.set_line_cap(1); c.new_path()
        c.move_to(x, y); c.line_to(x + r * 14 * k * (1 - j * .1), y - r * 9 * k * (1 - j * .1)); c.stroke()
    c.set_source_rgba(1, 1, .9, k); c.new_path(); c.arc(x, y, r * (.6 + .8 * k), 0, 6.3); c.fill()
def jungle_view(c, x0, y0, x1, y1, t, light=0.0):
    """What you see through the bedroom window."""
    grad(c, x0, y0, x1, y1, "#e6b58a" if light > 0 else "#9fc9d6", "#f5e2b8")
    volcano(c, x0 + (x1 - x0) * .7, y0 + (y1 - y0) * .72, .45)
    for i in range(3): pterosaur(c, x0 + 90 + i * 150 + 30 * math.sin(t + i), y0 + 120 + 40 * i, .7, t)
    c.set_source_rgb(*H_("#4a6e3e")); c.rectangle(x0, y0 + (y1 - y0) * .72, x1 - x0, y1); c.fill()
    for i in range(5): cycad(c, x0 + 30 + i * 120, y0 + (y1 - y0) * .9, .42 + .08 * (i % 2))
    c.set_source_rgba(1, 1, 1, .25); c.rectangle(x0, y0 + (y1 - y0) * .62, x1 - x0, 60); c.fill()
    for i in range(7): fern(c, x0 + i * 85, y1 + 10, .55, "#4f7a3e" if i % 2 else "#5f8a45")
    if light > 0: asteroid_light(c, x0 + (x1 - x0) * .3, y0 + (y1 - y0) * .22, light, 30)
    if 21.3 < t < 22.95:
        u = (t - 21.3) / 1.65
        for j in range(6):
            uu = u - j * .03; sx = x0 + (x1 - x0) * uu; sy = y1 - (y1 - y0) * .9 * math.sin(math.pi * max(0, min(1, uu)))
            c.set_source_rgba(1, .9, .4, .9 - j * .14); c.new_path(); c.arc(sx, sy, 46 - j * 5, 0, 6.3); c.fill()

# ------------------------------------------------ sets
def sky(c, v, t):
    lo, hi = v.x - 700 / v.z, v.x + 700 / v.z; top = v.y - 1100 / v.z
    dawn = 28.5 < t < 31.3
    grad(c, lo, min(top, -4000), hi, FY + 50, "#d88a5e" if dawn else "#86b9d6", "#f6dcb0")
    c.set_source_rgb(*H_("#5a6e44")); c.rectangle(lo, FY, hi - lo, 5000); c.fill()
def bedroom(c, t):
    B.room2(c, BR0, BR1, "#c9bda6", "#b5a68a", "#6e5a48")
    x0, y0, x1, y1 = WIN
    R(c, x0 - 26, y0 - 26, x1 + 26, y1 + 26, "#efe8dc")
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    light = cl((t - 29.0) / 1.0) if 28.4 < t < 33.4 else 0
    jungle_view(c, x0, y0, x1, y1, t, light)
    if t < 1.15 or t > 38.3: big_eye(c, (x0 + x1) / 2, (y0 + y1) / 2 - 60, 160, t); eye_teeth(c, x0, x1, y1 - 120)
    if 8.2 < t < 10.5:                                                                                       # nostril at the bottom of the glass
        u = ease(cl((t - 8.2) / .8)); trex(c, x0 + 30, y1 + 260 - 330 * u, .62, t, sniff=1.0)
    c.restore()
    if 8.6 < t < 10.6:
        k = .5 + .5 * math.sin((t - 8.6) * 4.5); c.set_source_rgba(1, 1, 1, .28 * k); c.new_path(); c.save(); c.translate(x0 + 150, y1 - 200); c.scale(1.8, 1); c.arc(0, 0, 80 + 40 * k, 0, 6.3); c.restore(); c.fill()
    if t < 1.15 or t > 38.3: c.set_source_rgba(1, 1, 1, .2); c.new_path(); c.save(); c.translate((x0 + x1) / 2 - 120, y1 - 70); c.scale(2.2, 1); c.arc(0, 0, 70, 0, 6.3); c.restore(); c.fill()
    R(c, (x0 + x1) / 2 - 6, y0, (x0 + x1) / 2 + 6, y1, "#efe8dc"); R(c, x0, (y0 + y1) / 2 - 6, x1, (y0 + y1) / 2 + 6, "#efe8dc")
    R(c, x0 - 60, y1 + 26, x1 + 60, y1 + 56, "#d8cfbf")
    P.picture(c, 330, 820, .9, "landscape", "#5a4636"); P.picture(c, 560, 760, .7, "abstract", "#3a3a4a")
    R(c, 1150, 1560, 1330, 1590, "#6a5040"); R(c, 1160, 1590, 1320, FY, "#5a4234")                                # nightstand
    clock_prop(c, 1240, 1560, t)
    c.save(); c.translate(-80, 0); P.bed(c, 640, FY + 20, 1.9, "#4a5872", "#e6e2da", "#6a8fbf", "#5a4030", made=False); c.restore()
    if 28.4 < t < 33.4: c.set_source_rgba(1, .6, .3, .18 * cl((t - 29.5) / 1.0)); c.rectangle(BR0, CEIL_, BR1 - BR0, FY); c.fill()
def night(c, t):
    k = cl((t - 1.05) / .2) * (1 - cl((t - 2.0) / .3))
    if k > 0: c.set_source_rgba(.03, .04, .12, .62 * k); c.rectangle(BR0 - 50, -4000, BR1 - BR0 + 100, 9000); c.fill()
CEIL_ = 250
def clock_prop(c, x, by, t):
    RR(c, x - 60, by - 80, x + 60, by, 14, "#2a2d36", ol=OLC, lw=5)
    txt = "7:00" if t < 20.2 else ("??:??" if int(t * 6) % 2 else "23:31")
    ctxt(c, txt, x, by - 26, 36, "#ff5a4a")
def jungle(c, t, v):
    volcano(c, 6200, FY - 600, 1.4)
    for i in range(7): pterosaur(c, 2000 + i * 600 + 80 * math.sin(t * .6 + i), FY - 3800 - (i % 3) * 300, 1.6, t)
    for i, x in enumerate(range(1600, 7000, 700)):
        if i % 3 == 0: conifer(c, x, FY - 200, 1.4, "#3f6a45")
        else: cycad(c, x + 150, FY - 100, 2.6 + .4 * (i % 2))
    c.set_source_rgba(1, 1, 1, .22); c.rectangle(1500, FY - 1500, 5500, 160); c.fill()
    # your house
    R(c, HSX0, HTOP, HSX1, FY, "#c9a98a"); A = Art(c, 8, OLC); A.poly([(HSX0 - 200, HTOP), (HSX1 + 200, HTOP), ((HSX0 + HSX1) / 2, HTOP - 1200)], H_("#5a4036"), smooth=False)
    for wx in (2700, 3200): R(c, wx - 220, FY - 2650, wx + 220, FY - 2050, "#9fb4bd"); R(c, wx - 220, FY - 1300, wx + 220, FY - 700, "#9fb4bd")
    R(c, 3800, FY - 900, 4200, FY, "#6a4a36")
    x0, y0, x1, y1 = HWIN; R(c, x0, y0, x1, y1, "#e8d6a8")
    light = cl((t - 29.0) / 1.0) if 28.4 < t < 31.5 else 0
    if light: c.set_source_rgba(1, .7, .4, .5 * light); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    for i, x in enumerate(range(1600, 7000, 420)): cycad(c, x + 100, FY + 10, 1.3) if i % 3 == 0 else fern(c, x, FY + 10, 1.8, "#4f7a3e" if i % 2 else "#5f8a45")
    if light: asteroid_light(c, 3900, FY - 4300, light, 150)
def lab(c, t):
    B.room2(c, LB0, LB1, "#e3ecec", "#cfdcdc", "#7a8a8a")
    R(c, 7500, 1500, 7950, 1540, "#9aa4ab"); R(c, 7690, 1540, 7760, FY, "#8a949b")
    c.save(); c.translate(7350, 1210); c.scale(.55, .55); skull(c, 0, 0, t); c.restore()
    R(c, 7860, 640, 8120, 900, "#1f2a33"); ctxt(c, "SMELL", 7990, 700, 36, "#7fe0c0")
    for i in range(9): c.set_source_rgb(.5, .95, .75); h = 30 + 22 * (i % 4) + (80 if i == 7 else 0); c.rectangle(7880 + i * 26, 880 - h, 18, h); c.fill()
def skull(c, x, y, t):
    A = Art(c, 10, OLC); bone = H_("#e8dfc8")
    A.shape(lambda q: (q.move_to(x, y + 120), q.curve_to(x + 60, y - 80, x + 400, y - 200, x + 760, y - 150), q.curve_to(x + 900, y - 40, x + 900, y + 160, x + 760, y + 240), q.line_to(x + 40, y + 200), q.close_path()), bone)
    A.shape(lambda q: (q.move_to(x + 60, y + 210), q.line_to(x + 740, y + 250), q.curve_to(x + 700, y + 380, x + 300, y + 380, x + 80, y + 270), q.close_path()), bone)
    for hx_, hy_, r in ((x + 600, y - 20, 70), (x + 380, y + 20, 90), (x + 760, y + 40, 50)): c.set_source_rgb(.25, .22, .2); c.new_path(); c.arc(hx_, hy_, r, 0, 6.3); c.fill()
    for i in range(12): tx = x + 80 + i * 52; c.set_source_rgb(.97, .95, .88); c.new_path(); c.move_to(tx, y + 200); c.line_to(tx + 14, y + 260); c.line_to(tx + 28, y + 202); c.fill()
    k = .5 + .5 * math.sin(t * 6); glow(c, x + 140, y + 10, 180, "#7fe0c0", .5 + .3 * k)                    # the nose area glows

# ------------------------------------------------ people
def people(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    acting.LIGHT = dict(x=v.x + 300, shade=.22, rim=(1, .9, .72), rim_a=.38, rim_w=4)
    def vis(a, b): return hi > a - 300 and lo < b + 300
    if vis(BR0, BR1):
        if t < 1.1 or t > 38.3: pose, ex = POSE["CHEEKS"], "shocked"
        if t < 1.1 or t > 38.3:                                                                              # you, big in the foreground, lit yellow by the eye
            act(c, "man", HERO, 820 + 5 * math.sin(t * 33), 2330, 1.3, t, "shocked", POSE["CHEEKS"] if int(t * 1.5) % 2 == 0 else POSE["NERVOUS"], 1, face="right", shadow_w=False)
            glow(c, 900, 1350, 260, "#ffd35a", .25)
        elif t < 4.1: pose, ex = POSE["HANDS_UP"], "shocked"
        elif t < 4.9: pose, ex = dict(L=(20, 10, False), R=(60, 35, False)), "unsure"
        elif t < 5.7: pose, ex = POSE["SHRUG"], "unsure"
        elif t < 18.6: pose, ex = POSE["CHEEKS"], "scared"
        elif t < 20.3: pose, ex = HOLD, "unsure"
        elif t < 33.3: pose, ex = POSE["CHEEKS"], "shocked"
        elif t < 35.9: pose, ex = (POSE["GRAB"] if int(t * 3) % 2 else POSE["HANDS_UP"]), "scared"
        else: pose, ex = POSE["IDLE"], ("sleep" if (t * 1.4) % 1 > .55 else "tired")
        if 31.3 < t < 33.4:                                                                                  # at the window, looking out
            act(c, "man", HERO, 1120, 1840, 1.0, t, "shocked", POSE["CHEEKS"], 1, view="back" if False else "front", look_at=(1000, 700))
        elif 33.3 < t < 35.95:
            u = (t - 33.3); x = 640 + 220 * math.sin(u * 2.2)
            act(c, "man", HERO, x, 1800, 1.0, t, ex, pose, 1, bounce=14, face="right" if math.cos(u * 2.2) > 0 else "left")
        elif 1.1 < t < 2.05:                                                                                 # asleep tonight
            sact(c, "man", HERO, 560, 1800, .95, t, "sleep", POSE["IDLE"], 1, drop=430, clip=1640)
            for j in range(3): ltxt(c, "z", 690 + 30 * j, 1250 - 40 * j - 20 * ((t + j * .3) % 1), 44 + 8 * j, "#c9d3f0")
        elif t >= 2.05:
            sact(c, "man", HERO, 560 + 6 * math.sin(t * 2.7), 1800, .95, t, ex, pose, 1, drop=270, clip=1640, phone=pose is HOLD, bounce=8)
        if 1.1 <= t <= 38.3 and not (31.3 < t < 35.95):
            A = Art(c, 6, OLC); b = 3 * math.sin(t * 1.5)
            A.shape(lambda q: (q.move_to(70, 1580 - b), q.curve_to(280, 1540 - b, 730, 1540, 970, 1580), q.line_to(990, 1700), q.line_to(50, 1700), q.close_path()), H_("#6a8fbf"))
        if 33.4 < t < 35.9:                                                                                  # things to grab
            for i, (ox, oy, nm) in enumerate(((-250, -1050, "PHONE"), (0, -1170, "HOODIE"), (250, -1050, "SNACKS"))):
                k = cl((t - 33.5 - .3 * i) / .25)
                if k <= 0: continue
                cx_, cy_ = 640 + ox, 1800 + oy + 120; q = back(min(1, k / .35)); c.save(); c.translate(cx_, cy_); c.scale(q, q); A2 = Art(c, 6, OLC)
                if i == 0: RR(c, -45, -80, 45, 80, 14, "#22252f", ol=OLC, lw=5); RR(c, -36, -70, 36, 70, 8, "#3a5a8a")
                elif i == 1: A2.poly([(-90, -60), (90, -60), (110, 70), (-110, 70)], HERO["top"], smooth=False); A2.poly([(-30, -60), (30, -60), (20, -20), (-20, -20)], H_("#e9dccb"), smooth=False)
                else: A2.poly([(-60, -80), (60, -80), (70, 80), (-70, 80)], H_("#e0a040"), smooth=False); ctxt(c, "CHIPS", 0, 10, 30, "#8a2a1a")
                c.restore(); tag(c, cx_, cy_ - 130, nm + "?", k, 36, "#ffffff")
    if vis(JG0, JG1) and t > 8.2:
        sniff = 1.0 if (16.9 < t < 18.6 or 8.2 < t < 10.5) else .3
        c.save(); c.rectangle(JG0, -9000, JG1 - JG0, 20000); c.clip()
        trex(c, TRX[0], TRX[1], 1.0, t, sniff=sniff, look_up=cl((t - 29.3) / .8) if 28.5 < t < 31.5 else 0, mouth=.6 if 11.0 < t < 11.7 else .15)
        c.restore()
        if 8.3 < t < 10.6:                                                                                   # breath fogging your window
            k = .5 + .5 * math.sin((t - 8.3) * 4.5); x0w, y0w, x1w, y1w = HWIN
            c.set_source_rgba(1, 1, 1, .35 * k); c.new_path(); c.save(); c.translate(x1w - 120, (y0w + y1w) / 2 + 60); c.scale(1.5, 1); c.arc(0, 0, 110 + 40 * k, 0, 6.3); c.restore(); c.fill()
        if 8.3 < t < 18.6 or 28.5 < t < 31.4:                                                              # you in the window
            x0w, y0w, x1w, y1w = HWIN; c.save(); c.rectangle(x0w, y0w, x1w - x0w, y1w - y0w); c.clip()
            act(c, "man", HERO, 3940, FY - 1780, .78, t, "shocked", POSE["CHEEKS"], 1, shadow_w=False); c.restore()
        if 16.9 < t < 18.6:
            for j in range(4):
                ph = ((t - 16.9) * 1.2 + j * .25) % 1; c.set_source_rgba(.85, .9, .7, .8 * (1 - ph)); c.set_line_width(14); c.new_path()
                x_ = 4200 + 300 * ph; y_ = FY - 2350 + 30 * math.sin(ph * 8 + j); c.move_to(x_, y_); c.curve_to(x_ + 40, y_ - 30, x_ + 80, y_ + 30, x_ + 120, y_); c.stroke()
        if 12.0 < t < 13.75: tag(c, 4350, FY - 3050, "HEAD HEIGHT: 5 M", cl((t - 12.1) / .3), 90, AMBER)
    if vis(LB0, LB1):
        act(c, "man", SCI1, 7190, 1800, 1.0, t, "smug", dict(L=(20, 10, False), R=(70, 40, False)), 31, face="right")
        act(c, "mom", SCI2, 8110, 1800, 1.0, t, "happy", HOLD, 32, face="left")
        if t > 14.3: tag(c, 7560, 1520 - 760, "BEST NOSE", cl((t - 14.4) / .3), 56, "#7fe0c0")
def S_world(c, lt):
    v = CAM(lt); sky(c, v, lt); world(c, lt, v); people(c, lt, v)
    if v.x < BR1 + 200: night(c, lt)
def world(c, t, v):
    lo, hi = v.x - 640 / v.z, v.x + 640 / v.z
    def vis(a, b): return hi > a - 200 and lo < b + 200
    if vis(JG0, JG1): jungle(c, t, v)
    if vis(BR0, BR1): bedroom(c, t)
    if vis(LB0, LB1): lab(c, t)

# ------------------------------------------------ UI: phone, clock, Earth, shell, comment card
def ph(c, t):
    a, b = PH; rise = ease((t - a) / .3) * (1 - ease((t - (b - .3)) / .3)); c.set_source_rgba(.03, .04, .09, .75 * rise); c.paint()
    c.save(); c.translate(540, 880 + 1300 * (1 - rise)); c.scale(.82, .82); phone_body(c)
    c.save(); c.rectangle(-296, -550, 592, 1100); c.clip(); c.set_source_rgb(.96, .97, .99); c.paint()
    for i in range(4): c.set_source_rgb(.8, .82, .86) if i > -1 else None; R(c, 150 + i * 28, -470 - i * 14, 170 + i * 28, -440, (.8, .82, .86), ol=False)
    ctxt(c, "No Service", -120, -450, 38, "#1e2430")
    ctxt(c, "NO SIGNAL", 0, -40, 84, "#c0392b"); ctxt(c, "Searching" + "." * (1 + int(t * 3) % 3), 0, 60, 46, "#6a7383", False)
    c.restore(); pov_hands(c, 0, 0); c.restore()
def clock_ui(c, t):
    a, b = CLK; k = ease((t - a) / .35); zt = ease((t - 24.5) / .35)
    c.set_source_rgba(.05, .06, .12, .72 * k); c.paint()
    s = (.6 + .4 * k) * (1 + 6 * zt ** 2.5); c.save(); c.translate(540, 900); c.scale(s, s)
    A = Art(c, 12, OLC); A.ell(0, 0, 330, 330, H_("#f4f1ea"))
    for i in range(24):
        a_ = -math.pi / 2 + i * 2 * math.pi / 24; c.set_source_rgb(.2, .2, .25); c.set_line_width(8 if i % 6 == 0 else 4); c.new_path()
        c.move_to(290 * math.cos(a_), 290 * math.sin(a_)); c.line_to(318 * math.cos(a_), 318 * math.sin(a_)); c.stroke()
    miss = cl((t - 22.6) / .8)
    if miss > 0:
        c.set_source_rgba(.85, .2, .2, .85); c.new_path(); c.move_to(0, 0); c.arc(0, 0, 280, -math.pi / 2 - 2 * math.pi / 48 * miss, -math.pi / 2); c.close_path(); c.fill()
    spin = (t - a) * 9; c.set_source_rgb(.15, .15, .2); c.set_line_width(14); c.set_line_cap(1); c.new_path(); c.move_to(0, 0); c.line_to(220 * math.cos(spin), 220 * math.sin(spin)); c.stroke()
    c.set_line_width(10); c.new_path(); c.move_to(0, 0); c.line_to(150 * math.cos(spin / 12), 150 * math.sin(spin / 12)); c.stroke()
    c.restore()
    if 21.5 < t < 24.5: tag(c, 540, 380, "1 DAY = 23.5 HOURS", cl((t - 22.9) / .3), 70, AMBER)
    if zt > .5: c.set_source_rgba(.05, .06, .12, cl((zt - .5) / .5)); c.paint()
def earth_ui(c, t):
    a, b = EARTH; c.set_source_rgba(.05, .06, .12, .72); c.paint()
    k = ease((t - a) / .4); zt = ease((t - 26.95) / .35); r = 230 * k * (1 - .7 * zt)
    c.save(); c.translate(540, 880); c.scale(.82, .82); phone_body(c); c.save(); c.rectangle(-296, -550, 592, 1100); c.clip(); c.set_source_rgb(*H_("#0d1424")); c.paint()
    for i in range(40): c.set_source_rgba(1, 1, 1, .6); c.new_path(); c.arc(-290 + (i * 137) % 580, -540 + (i * 211) % 1080, 2 + i % 3, 0, 6.3); c.fill()
    c.restore(); pov_hands(c, 0, 0); c.restore()
    if r < 2: return
    c.save(); c.translate(540, 860); c.new_path(); c.arc(0, 0, r, 0, 6.3); c.clip()
    c.set_source_rgb(*H_("#2f6fa8")); c.paint()
    off = (t - a) * 900
    for i in range(6):
        cx_ = ((i * 260 - off) % 1560) - 780; c.set_source_rgb(*H_("#5f9a4e")); c.new_path(); c.save(); c.translate(cx_ * r / 330, (-120 + (i % 3) * 110) * r / 330); c.scale(1.6, 1); c.arc(0, 0, 70 * r / 330, 0, 6.3); c.restore(); c.fill()
    c.restore(); c.set_source_rgb(*OLC); c.set_line_width(8); c.new_path(); c.arc(540, 860, r, 0, 6.3); c.stroke()
    for j in range(4): c.set_source_rgba(1, 1, 1, .6); c.set_line_width(6); c.new_path(); c.arc(540, 860, r + 30 + j * 18, -2.6 + j * .1, -1.8 + j * .1); c.stroke()
    tag(c, 540, 380, "EARTH SPUN FASTER", cl((t - 25.8) / .3), 70, AMBER)
def shell_ui(c, t):
    a, b = SHELL; c.set_source_rgba(.05, .06, .12, .72); c.paint(); k = ease((t - a) / .35)
    c.save(); c.translate(540, 1100); c.scale(.82, .82); pov_hands(c, 0, 0); c.restore()
    c.save(); c.translate(540, 980); c.scale(.4 + .6 * k, .4 + .6 * k); A = Art(c, 10, OLC)
    A.shape(lambda q: (q.move_to(-300, 200), q.curve_to(-340, -200, -100, -360, 0, -360), q.curve_to(100, -360, 340, -200, 300, 200), q.curve_to(150, 260, -150, 260, -300, 200), q.close_path()), H_("#d9c6a0"))
    for i in range(18): c.set_source_rgba(.45, .36, .25, .8); c.set_line_width(3); c.new_path(); c.save(); c.translate(0, 200); c.scale(1, .82); c.arc(0, 0, 60 + i * 26, math.pi + .25, 2 * math.pi - .25); c.restore(); c.stroke()
    c.restore()
    glow(c, 690, 760, 170, "#ffffff", .3); c.set_source_rgb(*OLC); c.set_line_width(14); c.new_path(); c.arc(690, 760, 150, 0, 6.3); c.stroke(); c.move_to(800, 870); c.line_to(920, 990); c.stroke()
    tag(c, 540, 380, "DAILY GROWTH RINGS", cl((t - 27.4) / .3), 64, "#ffffff")
def comment_card(c, t):
    k = cl((t - 35.3) / .3) * (1 - cl((t - 35.9) / .1))
    if k <= 0: return
    q = back(min(1, k / .4)) * .92; c.save(); c.translate(540, 330); c.scale(q, q)
    rr(c, -430, -90, 430, 90, 50); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    c.translate(-50, 0); c.set_source_rgb(*H_("#4f8ef7")); rr(c, -340, -50, -240, 40, 22); c.fill(); c.move_to(-320, 40); c.line_to(-320, 70); c.line_to(-290, 40); c.fill()
    for dx in (-315, -290, -265): c.set_source_rgb(1, 1, 1); c.arc(dx, -5, 8, 0, 6.3); c.fill()
    ltxt(c, "WHAT WOULD YOU GRAB?", -215, 22, 50, "#1e2430"); c.restore()
def flash(c, t):
    for tt in (7.35, 28.6):
        if abs(t - tt) < .12: c.set_source_rgba(1, .98, .92, 1 - abs(t - tt) / .12); c.paint()
def year_counter(c, t):
    k = cl((t - 2.15) / .25) * (1 - cl((t - 3.95) / .15))
    if k <= 0: return
    u = ease(cl((t - 2.25) / 1.2)); n = int(round(66_000_000 * u ** 3))
    q = back(min(1, k / .4)); c.save(); c.translate(540, 620); c.scale(q, q)
    rr(c, -440, -120, 440, 150, 50); c.set_source_rgba(.04, .06, .15, .92); c.fill()
    outline_text(c, "{:,}".format(n), 0, 30, 120, AMBER, 12); outline_text(c, "YEARS AGO", 0, 115, 56, "#ffffff", 8); c.restore()
def U_world(c, t):
    year_counter(c, t)
    if ui_on(t, PH): ph(c, t)
    if ui_on(t, CLK): clock_ui(c, t)
    if ui_on(t, EARTH): earth_ui(c, t)
    if ui_on(t, SHELL): shell_ui(c, t)
    flash(c, t)
def title(c):
    rr(c, 30, 200, 1050, 470, 40); c.set_source_rgba(.04, .06, .15, .94); c.fill()
    outline_text(c, "YOU WAKE UP", 540, 312, 80, "#ffffff", 12); outline_text(c, "66 MILLION YEARS AGO", 540, 420, 78, AMBER, 14)

PHRASES = ["You go to sleep tonight...", "and wake up", "sixty-six million years ago.", "Same bed.", "Same room.", "But outside your window...", "there's a jungle.",
           "And something is breathing", "on the glass.", "A T. rex.", "Its head is right", "at your bedroom window.", "Scientists think", "it had the best nose",
           "of any dinosaur...", "and it can smell you.", "Your phone has no signal.", "Your clock is wrong...", "because a day here", "is only about", "twenty-three and a half",
           "hours long.", "That part's real.", "Earth spun faster back then.", "Fossil shells show it.", "Then you see a light", "in the sky", "that wasn't there yesterday...",
           "and you realise", "which morning this is.", "So what's the one thing", "you'd grab?", "Comment it.", "And whatever you do...", "don't fall asleep tonight.", "Because"]
def build_caps():
    out, i = [], 0
    for ph_ in PHRASES: n = T._n(ph_); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t): return karaoke(c, t, WORDS, CAP, END, y=1470 if any(ui_on(t, w) for w in (PH, CLK, EARTH, SHELL)) else 1420, maxw=720)

TITLE_UNTIL = 1.9
SH = [(0.0, "world", S_world, U_world), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
JUMPS = (7.355, 18.695, 28.605)
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35 and not any(abs(t - j) < .04 for j in JUMPS):
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z; dz = abs(b.z - a.z) / max(.3, b.z)
        if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
        if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
        if dz > .03: k = int(min(31, dz * 160)) | 1; img = cv2.GaussianBlur(img, (k, k), 0)
    img = T.cinematic(np.ascontiguousarray(img), .2)
    if t < END - .35:
        for TT in (10.6, 29.4): img = punch(img, t, TT)
    img = np.ascontiguousarray(img)
    if t < END - .35 and t >= TITLE_UNTIL:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s); comment_card(c, t); caption(c, t); s.flush()
    return img

BOARD = [(0.6, "You go to sleep tonight... and wake up 66 million years ago."), (4.7, "Same bed. Same room."), (7.0, "But outside your window... there's a jungle."),
         (9.3, "And something is breathing on the glass."), (10.3, "(push into the window)"), (11.2, "A T. rex. (fly out)"), (12.8, "Its head is right at your bedroom window."),
         (14.0, "(whip to the lab)"), (15.2, "Scientists think it had the best nose of any dinosaur..."), (17.6, "...and it can smell you."), (19.4, "Your phone has no signal."),
         (20.6, "Your clock is wrong..."), (23.4, "because a day here is only about 23.5 hours long."), (25.9, "That part's real. Earth spun faster back then."),
         (27.8, "Fossil shells show it."), (29.6, "Then you see a light in the sky that wasn't there yesterday..."), (32.2, "...and you realise which morning this is."),
         (34.4, "So what's the one thing you'd grab?"), (35.5, "Comment it."), (37.2, "And whatever you do... don't fall asleep tonight."), (38.6, "Because... (glide to frame 1)"), (39.0, "(loop = frame 1)")]

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/dn.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "board": B.make_board(BOARD, frame, os.environ.get("OUT", "/tmp/dboard.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "dino", "/home/claude/dino_v.mp4", only)
