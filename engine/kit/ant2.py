"""For 24 Hours You're The Size Of An Ant, REBUILT on flyworld (rule 74/84). Giant-scale sets side by side, one camera:
cat hook, nightstand clock + ant, bed mountain + blanket cliff, kitchen crumb, water drop, rug + cat/dinosaur, under the sofa + vacuum.
python3 ant2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import ant as AN
from bro import H_
from fx import outline_text
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/ant/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

FY, SC = 1830, .86
A_ = F.Q.styles.Art; OL = (.17, .14, .19)
IDLE, NERV, CHEEKS, HIPS = POSE["IDLE"], POSE["NERVOUS"], POSE["CHEEKS"], POSE["HIPS"]
B1, B2 = T("Boom"), T("Boom", 2)


def grad(c, y0, y1, c0, c1, x0=-60, x1=1140):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(c0)); g.add_color_stop_rgb(1, *H_(c1)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()


def wood(c, y0, y1, col="#c99a64", seams=(260, 820), seed=1):
    grad(c, y0, y1, col, "#a97844"); rnd = random.Random(seed)
    for x in seams: c.move_to(x, y0); c.line_to(x + 40, y1); c.set_source_rgba(.2, .12, .06, .5); c.set_line_width(10); c.stroke()
    for k in range(9):
        y = rnd.uniform(y0 + 20, y1); c.move_to(-60, y)
        c.curve_to(300, y + rnd.uniform(-30, 30), 700, y + rnd.uniform(-30, 30), 1140, y + rnd.uniform(-20, 20)); c.set_source_rgba(.35, .2, .1, .18); c.set_line_width(5); c.stroke()


def ant(c, x, fy, s, t, face=-1, seed=0):
    """a cartoon ant, side view, standing on fy; s=1 is about 560 long, 330 tall."""
    c.save(); c.translate(x, fy); c.scale(s * -face, s); A = A_(c, 6, OL); col, dk = H_("#5a2a22"), H_("#3b1a15")
    for i, lx in enumerate((-90, 0, 90)):
        w = 18 * math.sin(t * 9 + i * 2 + seed)
        for side, cc in ((1, dk), (-1, col)):
            A.limb([(lx, -170), (lx + 70 * side + w, -120), (lx + 90 * side + w, -10)], 14, cc)
    A.ell(-190, -200, 120, 90, col)                  # gaster (back)
    A.ell(-20, -190, 70, 52, col)                    # thorax
    A.ell(140, -230, 85, 75, col)                    # head
    A.ell(170, -250, 24, 26, H_("#ffffff")); A.ell(178, -248, 11, 13, H_("#111111"))
    for k, d in enumerate((1, -1)):
        a = math.sin(t * 5 + k) * 8
        A.limb([(160, -300), (190 + 10 * d, -390 + a), (270 + 20 * d, -420 + a)], 9, dk)
    c.move_to(205, -200); c.curve_to(220, -190, 230, -185, 240, -195); c.set_source_rgb(*OL); c.set_line_width(5); c.stroke()
    c.restore()


def boomfx(c, x, y, t0, t, n=12, col="#d8c6a8"):
    u = (t - t0) / .6
    if not 0 < u < 1: return
    rnd = random.Random(int(t0 * 10))
    for i in range(n):
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95); d = 80 + 420 * u * rnd.uniform(.6, 1.1)
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * .6 + 500 * u * u
        c.arc(px, py, (26 + 20 * rnd.random()) * (1 - u * .6), 0, 6.3); c.set_source_rgba(*H_(col), .85 * (1 - u)); c.fill()


def trex(c, x, y, s, t):
    """what the cat looks like to an ant: a T-rex head, jaws open, facing you."""
    c.save(); c.translate(x, y); c.scale(s, s); A = A_(c, 9, OL); g, dk, bel = H_("#5fa84a"), H_("#3f7a33"), H_("#d9e8a8")
    jaw = 40 + 30 * math.sin(t * 6)
    A.shape(lambda q: (q.move_to(-330, 120), q.curve_to(-360, 330 + jaw, 360, 330 + jaw, 330, 120), q.line_to(250, 160), q.curve_to(200, 250 + jaw, -200, 250 + jaw, -250, 160), q.close_path()), dk)
    A.shape(lambda q: (q.move_to(-250, 160), q.curve_to(-200, 250 + jaw, 200, 250 + jaw, 250, 160), q.close_path()), H_("#c2384a"))
    for k in range(7): tx = -210 + k * 70; A.poly([(tx - 22, 200 + jaw * .8 - abs(k - 3) * 12), (tx + 22, 200 + jaw * .8 - abs(k - 3) * 12), (tx, 150)], H_("#fffdf2"))
    A.shape(lambda q: (q.move_to(-380, 140), q.curve_to(-420, -120, -260, -380, 0, -390), q.curve_to(260, -380, 420, -120, 380, 140), q.curve_to(200, 190, -200, 190, -380, 140), q.close_path()), g)
    for k in range(8): tx = -245 + k * 70; A.poly([(tx - 24, 150), (tx + 24, 150), (tx, 215)], H_("#fffdf2"))
    for sx in (-1, 1):
        A.shape(lambda q, sx=sx: (q.move_to(sx * 90, -200), q.curve_to(sx * 160, -270, sx * 280, -260, sx * 320, -190), q.close_path()), dk)
        A.ell(sx * 200, -150, 62, 52, H_("#ffd23f")); A.ell(sx * 200, -150, 14, 46, H_("#111111"))
        A.ell(sx * 70, 20, 20, 14, dk)
    for k in range(6): A.ell(-150 + k * 60, -320 + (k % 2) * 30, 16, 12, dk)
    c.restore()


# ---------------------------------------------------------------- sets
def s_hook(c, t):
    grad(c, 0, 1500, "#f3dcb8", "#e7c596"); c.set_source_rgb(*H_("#fff4dc")); c.rectangle(-60, 1380, 1200, 120); c.fill()
    wood(c, 1500, 1920, seams=(140, 700), seed=3)
    AN.cat_face(c, 540, 820, 1.25, t * 2, .9 < t < 1.02)
    for x, y, r in ((120, 1750, 26), (930, 1700, 18)): A_(c, 5, OL).ell(x, y, r, r * .7, H_("#e5b36a"))      # crumbs (giant to you)


def s_clock(c, t):
    grad(c, 0, 1320, "#dfe9f2", "#c5d3e0")
    for x in (-40, 320, 680, 1040): c.set_source_rgba(1, 1, 1, .35); c.rectangle(x, 0, 160, 1320); c.fill()        # giant wallpaper stripes
    A = A_(c, 8, OL)
    A.poly([(70, 260), (1010, 260), (1010, 1260), (70, 1260)], H_("#2c3350")); A.poly([(140, 360), (940, 360), (940, 900), (140, 900)], H_("#0d0f1a"))
    u = max(0.0, t - 1.6); sec = 59 - int(u) % 60
    txt = "24:00:00" if t < 1.6 else f"23:59:{sec:02d}"
    c.select_font_face("DejaVu Sans Mono", 0, 1); c.set_font_size(128); e = c.text_extents(txt)
    c.move_to(540 - e[2] / 2 - e[0], 690); c.set_source_rgb(*H_("#ff4d4d")); c.show_text(txt)
    c.set_font_size(58); e = c.text_extents("HOURS LEFT"); c.move_to(540 - e[2] / 2, 820); c.set_source_rgb(*H_("#ff9b9b")); c.show_text("HOURS LEFT")
    for bx in (300, 540, 780): A.ell(bx, 1060, 60, 60, H_("#3e4770"))
    A.poly([(120, 1260), (240, 1260), (240, 1320), (120, 1320)], H_("#1d2238")); A.poly([(840, 1260), (960, 1260), (960, 1320), (840, 1320)], H_("#1d2238"))
    wood(c, 1320, 1920, "#b98255", seams=(420,), seed=5)
    A.limb([(-60, 1320), (1140, 1320)], 10, H_("#7a4f2b"))


def s_bed(c, t):
    grad(c, 0, 1920, "#ffe7c4", "#f6cfa0")
    A = A_(c, 8, OL)
    A.poly([(700, 80), (1140, 80), (1140, 700), (700, 700)], H_("#bfe6ff")); A.limb([(920, 80), (920, 700)], 16, H_("#ffffff")); A.limb([(700, 390), (1140, 390)], 16, H_("#ffffff"))
    A.ell(900, 230, 80, 80, H_("#fff2a8"))                                                            # morning sun in the window
    A.poly([(-80, 520), (420, 520), (420, 1200), (-80, 1200)], H_("#9a6438")); A.poly([(-40, 580), (370, 580), (370, 1150), (-40, 1150)], H_("#b57a47"))   # headboard
    quilt = H_("#4f7fd1")
    A.shape(lambda q: (q.move_to(-80, 1930), q.line_to(-80, 1250), q.curve_to(80, 1120, 200, 980, 330, 930), q.curve_to(420, 900, 520, 930, 600, 1020),
                       q.curve_to(650, 1080, 690, 1140, 720, 1160), q.line_to(1160, 1160), q.line_to(1160, 1930), q.close_path()), quilt)
    for k in range(5):                                                                                # quilt stitching on the slopes
        c.move_to(-80 + k * 70, 1930); c.curve_to(60 + k * 60, 1500, 200 + k * 40, 1200, 300 + k * 30, 990 + k * 10); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(6); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    A.shape(lambda q: (q.move_to(160, 1010), q.curve_to(200, 880, 330, 830, 420, 860), q.curve_to(520, 880, 560, 960, 540, 1010), q.close_path()), H_("#ffffff"))   # pillow snowcap
    A.poly([(720, 1160), (1160, 1160), (1160, 1880), (720, 1880)], H_("#3f6cbd"))                   # the hanging blanket = the cliff
    for y in range(1230, 1880, 120):
        c.move_to(720, y); c.line_to(1160, y); c.set_source_rgba(1, 1, 1, .3); c.set_line_width(6); c.set_dash([18, 14]); c.stroke(); c.set_dash([])
    for x in range(740, 1160, 46): A.limb([(x, 1870), (x + 6, 1905)], 10, H_("#f2d36b"))            # fringe
    c.set_source_rgb(*H_("#8d5a33")); c.rectangle(-80, 1880, 1240, 60); c.fill()
    c.move_to(790, 1140); c.curve_to(800, 1400, 770, 1600, 800, 1890); c.set_source_rgb(*H_("#f2d36b")); c.set_line_width(12); c.stroke()   # a loose thread = your rope


def s_crumb(c, t):
    grad(c, 0, 1250, "#f4efe4", "#e6ddca")
    A = A_(c, 8, OL); A.poly([(-60, 1050), (1140, 1050), (1140, 1250), (-60, 1250)], H_("#2f5d50"))  # kickboard of the cupboards
    A.poly([(-60, 0), (1140, 0), (1140, 1050), (-60, 1050)], H_("#3d7a68"))
    for x in (230, 850): A.ell(x, 600, 34, 34, H_("#d9b46a"))
    c.set_source_rgb(*H_("#efe6d4")); c.rectangle(-60, 1250, 1200, 700); c.fill()
    for x in (-60, 480, 1020): c.set_source_rgb(*H_("#ddd1b8")); c.rectangle(x, 1250, 540, 700); c.fill() if (x // 540) % 2 == 0 else None
    for y in (1250, 1560): c.move_to(-60, y); c.line_to(1140, y); c.set_source_rgba(0, 0, 0, .18); c.set_line_width(8); c.stroke()
    A.poly([(20, -40), (190, -40), (190, 1500), (20, 1500)], H_("#8a5a33"))                          # giant table leg
    A.ell(420, 1320, 120, 40, H_("#e8b04a")); A.ell(420, 1320, 60, 18, H_("#efe6d4"))                 # a cereal hoop, lying down
    AN.crumb(c, 690, 1620, .95)
    if t > T("whole") - .1:
        for k in range(6):
            u = (t - T("whole") + .1 + k * .17) % 1.0; A.ell(600 + 40 * k * u, 1420 - 260 * u + 300 * u * u, 14, 11, H_("#e5b36a"))


def s_drop(c, t):
    grad(c, 0, 1250, "#e9f2f0", "#d5e6e2")
    A = A_(c, 8, OL); A.poly([(-60, 0), (1140, 0), (1140, 1050), (-60, 1050)], H_("#f2f2f2")); A.poly([(-60, 1050), (1140, 1050), (1140, 1250), (-60, 1250)], H_("#c9d3d6"))
    A.poly([(700, -40), (900, -40), (900, 380), (700, 380)], H_("#b7c3c9")); A.ell(800, 380, 40, 30, H_("#9fb0b8"))       # the tap, far above
    c.set_source_rgb(*H_("#e2ecef")); c.rectangle(-60, 1250, 1200, 700); c.fill()
    for x in (420, 960): c.move_to(x, 1250); c.line_to(x + 60, 1920); c.set_source_rgba(0, 0, 0, .14); c.set_line_width(8); c.stroke()
    c.move_to(-60, 1560); c.line_to(1140, 1560); c.stroke()
    for x, y, r in ((160, 1380, 60), (980, 1700, 90)): AN.drop_big(c, x, y, r)


def s_rug(c, t):
    grad(c, 0, 1300, "#f0d9b5", "#e3c293")
    c.set_source_rgb(*H_("#c0483f")); c.rectangle(-60, 1300, 1200, 650); c.fill()      # the rug
    rnd = random.Random(9)
    for i in range(70):                                                                  # rug fibres, tall as grass to you
        x = rnd.uniform(-40, 1120); y = rnd.uniform(1300, 1500); h = rnd.uniform(60, 120); sw = 8 * math.sin(t * 2 + i)
        if (t > T("floor") and t < B2 + .8): sw += 18 * math.sin(t * 40 + i) * cl(1 - (t - T("shakes")) / 3)
        c.move_to(x, y + h); c.curve_to(x, y + h * .5, x + sw, y + h * .3, x + sw * 1.4, y); c.set_source_rgb(*H_("#d9665c" if i % 2 else "#a83a33")); c.set_line_width(10); c.stroke()
    A = A_(c, 9, OL); dino = t > T("dinosaur") - .15
    fur, fur2 = (H_("#5fa84a"), H_("#4a8f3a")) if dino else (H_("#f0a04b"), H_("#d98a38"))
    if t > T("your", 3) - 2.5:                                                           # the cat: body, face and the stomping legs
        A.shape(lambda q: (q.move_to(160, 1300), q.curve_to(100, 900, 280, 560, 540, 560), q.curve_to(800, 560, 980, 900, 920, 1300), q.close_path()), fur)
        A.ell(540, 900, 200, 280, H_("#d9e8a8") if dino else H_("#fbe3c0"))
        if dino: trex(c, 540, 470, 1.0, t)
        else: AN.cat_face(c, 540, 420, 1.0, t * 2, 18.6 < t < 18.72)
    for k, (x, t0) in enumerate(((850, B1), (230, B2))):
        u = ease((t - t0 + .14) / .14); yb = 700 + (1830 - 700) * u
        if t < t0 - .14: yb = 700
        A.poly([(x - 150, 500), (x + 150, 500), (x + 160, yb - 90), (x - 160, yb - 90)], fur2 if k else fur)
        A.ell(x, yb - 90, 190, 110, fur2 if k else fur)
        for dx in (-110, -37, 37, 110):
            A.ell(x + dx, yb - 40, 46, 38, fur2 if k else fur)
            if dino: A.poly([(x + dx - 18, yb - 10), (x + dx + 18, yb - 10), (x + dx, yb + 40)], H_("#f4f0e0"))
        boomfx(c, x, 1830, t0, t)


def s_sofa(c, t):
    grad(c, 0, 1920, "#4a4257", "#2e2938")
    c.set_source_rgb(*H_("#5a5166")); c.rectangle(-60, 1300, 1200, 650); c.fill()
    for y in (1420, 1600): c.move_to(-60, y); c.line_to(1140, y); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(8); c.stroke()
    A = A_(c, 8, OL)
    vx = 1500 - 620 * ease((t - T("vacuum") + .2) / .8) if t > T("vacuum") - .2 else 1500
    if vx < 1400:
        A.poly([(vx - 60, -40), (vx + 60, -40), (vx + 60, 1300), (vx - 60, 1300)], H_("#8d93a3"))
        A.poly([(vx - 380, 1300), (vx + 420, 1300), (vx + 460, 1790), (vx - 400, 1790)], H_("#e23b3b"))
        A.shape(lambda q: (q.move_to(vx - 380, 1300), q.curve_to(vx - 300, 1180, vx + 340, 1180, vx + 420, 1300), q.close_path()), H_("#5b5e78"))   # hood
        A.poly([(vx - 380, 1430), (vx + 440, 1430), (vx + 444, 1470), (vx - 380, 1470)], H_("#ffffff"))
        A.poly([(vx - 380, 1520), (vx - 180, 1520), (vx - 180, 1790), (vx - 380, 1790)], H_("#15121c"))          # the mouth
        for wx in (vx + 80, vx + 330): A.ell(wx, 1790, 70, 70, H_("#2b2a35")); A.ell(wx, 1790, 26, 26, H_("#8d93a3"))
        for i in range(9): A.limb([(vx - 380 + i * 90, 1790), (vx - 380 + i * 90, 1830)], 10, H_("#22202a"))
        if t > T("vacuum") + .3:                                                       # suction lines
            for i in range(7):
                u = (t * 2.2 + i / 7) % 1; y = 1380 + i * 60; x0 = vx - 380 - 700 * (1 - u)
                c.move_to(x0, y); c.line_to(x0 + 160, y + 10); c.set_source_rgba(1, 1, 1, .35 * (1 - u)); c.set_line_width(7); c.stroke()
    A.poly([(-60, -40), (1140, -40), (1140, 640), (-60, 640)], H_("#6b4f7a"))         # the sofa's underside, far above you
    for x in range(-60, 1140, 90): A.poly([(x, 620), (x + 80, 620), (x + 70, 900 + 20 * math.sin(x)), (x + 10, 900 + 20 * math.sin(x))], H_("#80608f"))   # skirt
    A.poly([(60, 880), (240, 880), (240, 1830), (60, 1830)], H_("#8a5a33"))            # sofa leg
    suck = cl((t - T("vacuum") - .3) / 1.5) if t > T("vacuum") else 0
    rnd = random.Random(4)
    for i in range(7):
        x, y, r = rnd.uniform(300, 1080), rnd.uniform(1450, 1800), rnd.uniform(70, 130)
        x += 500 * suck * (1 + i * .1) * (1 if x > 350 else 0)
        for j in range(10):
            a = j * .63; c.arc(x + math.cos(a) * r * .5, y + math.sin(a) * r * .35 + 6 * math.sin(t * 2 + i), r * .45, 0, 6.3); c.set_source_rgba(.68, .66, .72, .7); c.fill()
    A.ell(760, 1800, 150, 40, H_("#d8b24a")); A.ell(760, 1790, 110, 24, H_("#e9c868"))   # a lost coin


SETS = [s_hook, s_clock, s_bed, s_crumb, s_drop, s_rug, s_sofa]


def actors(c, t, i):
    if i == 0:
        act(c, "man", HERO, 330, FY, .62, t, "scared", NERV, 3, look_at=(540, 700))
        ant(c, 770, FY, .8, t, face=1)
    elif i == 1:
        if t < T("You") + .3:
            sh = t > T("ant") - .05
            act(c, "man", HERO, 380, FY, SC, t, "shocked" if sh else "unsure", CHEEKS if sh else IDLE, 3, face="right" if sh else None)
            ax = 1300 - 540 * ease((t - T("size") + .3) / 1.0)
            ant(c, ax, FY, .9, t, face=1, seed=2)
    elif i == 2:
        up = T("up")
        if t < T("You", 2) + .2:
            ex = "sleep" if t < up - .1 else ("shocked" if t > T("mountain") - .2 else "happy")
            pose = IDLE if t < up - .1 else (POSE["CHEER"] if t < T("mountain") - .2 else CHEEKS)
            act(c, "man", HERO, 380, 925, .5, t, ex, pose, 3)
        else:
            u = ease((t - T("climb")) / 2.0); fy = 1330 + 470 * u
            act(c, "man", HERO, 800, fy, .62, t, "scared", dict(L=(150, 165, False), R=(120, 150, False), legs="kick"), 3, shadow_w=False)
    elif i == 3:
        bite = t > T("whole") - .15
        act(c, "man", HERO, 330, FY, SC, t, "happy", POSE["HUG_R"] if bite else POSE["POINT_R"], 3, face="right")
    elif i == 4:
        swal = T("swallows") - .25
        if t < swal:
            act(c, "man", HERO, 170, FY, SC, t, "happy", POSE["REACH"], 3, face="right")
        else:
            act(c, "man", HERO, 400, FY, SC, t, "shocked", dict(L=(70, 40, False), R=(80, 60, False), legs="crouch"), 3, face="right")
        c.save(); c.translate(620, 1440); c.scale(1, 390 / 400)                      # the drop, drawn OVER you (see-through)
        c.arc(0, 0, 400, 0, 6.3); c.restore(); c.set_source_rgba(.55, .82, 1, .45); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(7); c.stroke()
        A_(c, 0, OL).ell(800, 1180, 60, 34, H_("#ffffff"))
        if t > swal + .2:
            for k in range(5):
                u = (t * 1.4 + k / 5) % 1; c.arc(480 + 30 * math.sin(k * 2 + t * 3), 1150 - 80 * u, 12 + 6 * k % 3, 0, 6.3); c.set_source_rgba(1, 1, 1, .8 * (1 - u)); c.fill()
    elif i == 5:
        sh = T("floor") < t
        stag = 30 * math.sin(t * 20) * cl(1 - (t - T("shakes")) / 1.5) if t > T("shakes") else 0
        cow = t > B1 - .1
        pose = dict(L=(25, 165, True), R=(25, 165, True), legs="crouch") if cow else (NERV if sh else IDLE)
        act(c, "man", HERO, 540 + stag, FY, SC, t, "scared" if sh else "unsure", pose, 3, look_at=(540, 400) if t > T("cat") - .3 else None)
    elif i == 6:
        t0 = T("run"); u = ease((t - t0 + .2) / 1.1)
        if t < T("hide"):
            x = -200 + 560 * u; ph = t * 17
            pose = dict(L=(40 + 30 * math.sin(ph), 90, False), R=(40 - 30 * math.sin(ph), 90, False), legs="walk", walkph=ph)
            act(c, "man", HERO, x, FY, SC, t, "scared", pose, 3, face="right")
        elif t < T("you", 2) - .1:
            calm = t > T("safe") - .2
            act(c, "man", HERO, 380, FY, SC, t, "happy" if calm else "scared", HIPS if calm else dict(L=(40, -60, True), R=(40, -60, True), legs="crouch"), 3)
            if not calm:
                rnd = random.Random(12)
                for j in range(12):
                    a = j * .52; c.arc(430 + math.cos(a) * 120, 1720 + math.sin(a) * 60, 80, 0, 6.3); c.set_source_rgba(.7, .68, .74, .9); c.fill()
        elif t < T("vacuum") + .4:
            act(c, "man", HERO, 380, FY, SC, t, "shocked", CHEEKS, 3, face="right")
        else:
            lean = 30 * math.sin(t * 25)
            act(c, "man", HERO, 360 + lean * .3, FY, SC, t, "scared", dict(L=(95, 100, False), R=(100, 115, False), legs="kick"), 3, face="left")


class ShakeCam(F.Cam):
    def __call__(s, t):
        x, y, z = super().__call__(t)
        for t0, a in ((T("shakes"), 10), (B1, 26), (B2, 30)):
            if 0 < t - t0 < .5: k = 1 - (t - t0) / .5; x += a * k * math.sin((t - t0) * 60); y += a * k * math.cos((t - t0) * 47)
        return x, y, z


CAMK = [(0, SX(0, 540), 1060, 1.0), (1.0, SX(0, 540), 1080, 1.06),
        (1.35, SX(1, 540), 700, 1.4), (T("youre") - .05, SX(1, 540), 710, 1.42),
        (T("youre") + .4, SX(1, 580), 1330, 1.15), (T("ant") - .05, SX(1, 600), 1350, 1.2), (T("ant") + .35, SX(1, 600), 1330, 1.15), (T("You") - .05, SX(1, 600), 1330, 1.18),
        (T("You") + .35, SX(2, 400), 700, 1.75), (T("is") - .05, SX(2, 400), 700, 1.8), (T("is") + .45, SX(2, 540), 1000, 1.0), (T("You", 2) - .05, SX(2, 560), 1000, 1.02),
        (T("You", 2) + .35, SX(2, 790), 1180, 1.55), (T("A") - .1, SX(2, 790), 1560, 1.6),
        (T("A") + .3, SX(3, 560), 1380, 1.2), (T("whole") - .15, SX(3, 560), 1380, 1.24), (T("whole") + .3, SX(3, 560), 1420, 1.65), (T("You", 3) - .05, SX(3, 560), 1420, 1.7),
        (T("You", 3) + .35, SX(4, 480), 1400, 1.25), (T("swallows") - .3, SX(4, 480), 1400, 1.3), (T("swallows") + .15, SX(4, 450), 1250, 1.9), (T("Then") - .05, SX(4, 450), 1250, 1.95),
        (T("Then") + .35, SX(5, 540), 1380, 1.45), (B1 - .05, SX(5, 540), 1380, 1.5), (B2 + .35, SX(5, 540), 1330, 1.35),
        (T("cat") + .55, SX(5, 540), 640, 1.5), (T("dinosaur") - .35, SX(5, 540), 660, 1.5), (T("dinosaur") + .35, SX(5, 560), 960, 1.0), (T("You", 4) - .05, SX(5, 560), 960, 1.02),
        (T("You", 4) + .35, SX(6, 540), 1380, 1.2), (T("safe") - .1, SX(6, 500), 1380, 1.25), (T("safe") + .35, SX(6, 400), 1330, 1.75), (T("vacuum") - .05, SX(6, 400), 1330, 1.8),
        (T("vacuum") + .4, SX(6, 700), 1400, 1.25), (T("How") - .05, SX(6, 640), 1400, 1.2), (T("How") + .4, SX(6, 540), 1320, 1.05), (END, SX(6, 540), 1320, 1.08)]
CAM = ShakeCam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("SAME SIZE AS AN ANT", T("ant") - .05, T("You") - .1); tag("MOUNT BED", T("mountain") - .1, T("You", 2) - .1, col="#ffffff")
    tag("1 CRUMB = BREAKFAST", T("whole") - .1, T("You", 3) - .1)
    tag("VACUUM!", T("vacuum"), T("How") - .1, col="#ff6b6b")
    d = T("dinosaur") - .15
    if abs(t - d) < .12: c.set_source_rgba(1, 1, 1, .8 * (1 - abs(t - d) / .12)); c.rectangle(0, 0, 1080, 1920); c.fill()
    for t0, x, rot in ((B1, 620, -.12), (B2, 420, .1)):
        if 0 < t - t0 < .75:
            q = F.back(cl((t - t0) / .18)) * (1 - cl((t - t0 - .55) / .2)); c.save(); c.translate(x, 470); c.rotate(rot); c.scale(q, q)
            outline_text(c, "BOOM!", 0, 0, 190, "#ffd23f", 22); c.restore()
    if t > T("How"):
        q = F.back(cl((t - T("How")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "HOW WOULD YOU", 0, -60, 100, "#ffffff", 14); outline_text(c, "SURVIVE?", 0, 70, 130, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "FOR 24 HOURS", 0, -60, 100, "#ffffff", 14); outline_text(c, "YOU'RE AN ANT", 0, 70, 118, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/ant2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("ant"), T("mountain"), T("whole"), T("dinosaur")], dings=[T("How")], thuds=[B1, B2, T("swallows")]))
    elif a[1] == "render": FILM.render("ant2", "/home/claude/ant2_v.mp4")
