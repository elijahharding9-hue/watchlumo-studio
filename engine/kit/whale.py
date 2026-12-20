"""A Whale Just Swallowed You (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
from bro import MAN
import run
OUT = "/home/claude/whale"; END = 29.6
NAVY, NAV2, GROOVE = "#33507f", "#24395e", "#dfe9f5"
KAY = dict(guy(14), top=H_("#ffd23f")); DAD = dict(guy(14), top=H_("#3fa7ff"), hair=H_("#8d8f98"))
SIT = dict(L=(20, 10, False), R=(20, 10, False), legs="sit")

def sea(c, y, lt, deep=True, top=("#7cc4ee", "#e9f7ff")):
    sky(c, (0, top[0]), (1, top[1]), y1=y); waves(c, y - 14, lt, "#ffffff", 14, 320, 60, bottom=y + 50); waves(c, y, lt, "#3f93cf", 14, 320, 60); waves(c, y + 150, lt + 2, "#2f7db8", 16, 380, -50)
    if deep: waves(c, y + 330, lt + 4, "#24669c", 16, 420, 40)
def whale(c, x, y, s, op=1.0, lt=0, look=0, bulge=0, flip=1, rot=0, inner=None):
    """Side-on humpback head facing right. op 0..1 = how far the mouth is open. inner(c) is drawn between the jaws."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s); A = Art(c, 10, OLC); u = 105 - 255 * op; d = 170 * op; b = 60 * bulge * (1 + .15 * math.sin(lt * 14))
    if True:
        A.shape(lambda k: (k.move_to(-260, -20), k.line_to(395, -110 + u), k.line_to(330, 120 + d), k.line_to(-200, 160), k.close_path()), H_("#7d2740")); A.shape(lambda k: (k.move_to(-200, 90), k.curve_to(0, 20 + d * .5, 180, 40 + d * .9, 315, 130 + d), k.line_to(250, 220 + d), k.line_to(-220, 220), k.close_path()), H_("#f08aa0"))
        c.set_line_cap(1)
        for i in range(13 if op > .3 else 0): q = i / 12; xx = -150 + 520 * q; yy = -48 + (-110 + u + 40) * q; c.move_to(xx, yy - 10); c.line_to(xx - 12, yy + 80 + 26 * op); c.set_source_rgb(*H_("#e9dfc6")); c.set_line_width(26); c.stroke()
        if inner: inner(c)
    # lower jaw with grooves
    A.shape(lambda k: (k.move_to(-420, 60), k.line_to(-170, 70), k.curve_to(0, 60 + d * .6, 200, 100 + d, 345, 70 + d), k.curve_to(380, 120 + d, 300, 260 + d + b, 60, 330 + d * .7 + b * 1.4), k.curve_to(-160, 370 + b, -420, 330, -620, 240), k.close_path()), H_(GROOVE)); c.set_source_rgba(*H_("#9fb4cf"), 1); c.set_line_width(9)
    for i in range(5): q = (i + 1) / 6; c.move_to(310 - 30 * q, 92 + d + 50 * q); c.curve_to(200 - 60 * q, 130 + d + 160 * q + b * q, -100, 110 + d * .6 + 210 * q + b * q, -430, 90 + 190 * q); c.stroke()
    # top of head + body
    A.shape(lambda k: (k.move_to(-420, 90), k.line_to(-190, 72), k.curve_to(0, 20 + u * .5, 200, -20 + u, 400, -70 + u), k.curve_to(420, -120 + u, 380, -160 + u, 320, -168 + u), k.curve_to(120, -210 + u * .8, -120, -300, -420, -300), k.curve_to(-640, -300, -900, -200, -1000, -60), k.line_to(-1000, 120), k.curve_to(-800, 200, -600, 180, -420, 90)), H_(NAVY))
    for i in range(7): q = i / 6; A.ell(60 + 270 * q, -175 + u * (.55 + .4 * q) + 30 * (q - .3) ** 2, 15, 12, H_(NAV2), ol=False)
    A.ell(-215, -8, 36, 34, (1, 1, 1)); A.ell(-208 + 12 * look, -4, 17, 19, OLC, ol=False); c.set_source_rgb(*OLC); c.set_line_width(10); c.set_line_cap(1); c.move_to(-262, -56); c.line_to(-172, -62 - 16 * bulge); c.stroke()
    A.shape(lambda k: (k.move_to(-400, 140), k.curve_to(-330, 260, -300, 420, -340, 520), k.curve_to(-440, 470, -540, 330, -560, 170), k.close_path()), H_(NAV2)); c.restore()
def mouth(c, lt, hole=True):
    """Inside the mouth, looking at the throat."""
    c.set_source(lin(0, H, (0, "#5a1a33"), (1, "#8c2c4a"))); c.paint(); A = Art(c, 12, OLC)
    for i, (rx, ry, col) in enumerate(((560, 640, "#a33a58"), (430, 480, "#8c2c4a"), (300, 330, "#742140"))): c.save(); c.translate(540, 1130); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgb(*H_(col)); c.fill()
    if hole: A.ell(540, 1140, 62 + 4 * math.sin(lt * 3), 70 + 4 * math.sin(lt * 3), H_("#1a0610"))
    for i in range(16):
        x = 20 + i * 70; h = 560 + 170 * abs(i - 7.5) / 7.5; A.shape(lambda k: (k.move_to(x - 30, -60), k.line_to(x + 30, -60), k.line_to(x + 22, h - 40), k.curve_to(x + 10, h + 10, x - 10, h + 10, x - 22, h - 40), k.close_path()), H_("#e0d3b4" if i % 2 else "#cfc09c"))
    b = 8 * math.sin(lt * 2); A.shape(lambda k: (k.move_to(-60, 2000), k.line_to(-60, 1560), k.curve_to(120, 1440 + b, 330, 1400 + b, 540, 1440 + b), k.curve_to(750, 1400 + b, 960, 1440 + b, 1140, 1560), k.line_to(1140, 2000), k.close_path()), H_("#f08aa0")); c.move_to(540, 1470 + b); c.curve_to(550, 1600, 530, 1750, 540, 1950); c.set_source_rgba(.75, .3, .42, .6); c.set_line_width(16); c.stroke()
FC = ("#ffb43f", "#7fd3ff", "#b8c4d6", "#9bdf7a", "#ff8f6b")
def fishes(c, lt, n=11, seed=3):
    r = random.Random(seed)
    for i in range(n): x = 90 + (i * 271) % 930; y = (860, 1010, 1180)[i % 3] + r.uniform(-50, 50); fish_(c, x + 18 * math.sin(lt * 1.2 + i), y, r.uniform(.55, .85), FC[i % 5], lt + i, -1 if x > 540 else 1)
from sungone import fish as fish_
def jk(c, x, fy, sc, lt, exp, pose=P0, mul=(.86, .84, .95), **kw): lit(c, lambda k: actor(k, 'kid', ME, x, fy, sc, [(0, dict(exp=exp, pose=pose, **kw))], lt, 1), mul)
def kayak(c, x, y, s, rot=0, st=KAY, exp="shocked", lt=0, pose=None, col="#ff7a1a"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 9, OLC); c.save(); c.rectangle(-400, -800, 800, 770); c.clip(); actor(c, "man", st, 0, 330, .85, [(0, dict(exp=exp, pose=pose or UP))], lt, 2); c.restore()
    A.shape(lambda k: (k.move_to(-330, -60), k.curve_to(-160, -40, 160, -40, 330, -60), k.curve_to(220, 60, -220, 60, -330, -60)), H_(col)); c.restore()
def peaks(c, y):
    A = Art(c, 8, OLC)
    for x, h, w in ((120, 420, 300), (880, 470, 330), (480, 330, 300)): A.poly([(x - w, y + 30), (x, y - h), (x + w, y + 30)], H_("#8296b5"), smooth=False); A.poly([(x - w * .28, y - h * .68), (x, y - h), (x + w * .28, y - h * .68), (x + w * .1, y - h * .6), (x, y - h * .7), (x - w * .12, y - h * .58)], (1, 1, 1), smooth=False)
def splash(c, x, y, lt, n=16, p=1.0):
    r = random.Random(6)
    for i in range(n): a = -math.pi * r.uniform(.12, .88); v = r.uniform(350, 800) * p; t = (lt * .9 + r.random() * .25) % 1.1; Art(c, 5, OLC).ell(x + math.cos(a) * v * t, y + math.sin(a) * v * t + 620 * t * t, r.uniform(10, 24), r.uniform(12, 28), H_("#bfe6ff"))

# ---------- shots ----------
def S_hook(c, lt, k):                    # A humpback whale just swallowed you.
    sea(c, 1500, lt); inn = lambda q: (actor(q, "kid", ME, 150, 268, .48, [(0, dict(exp="scared", pose=dict(L=(150, 168, False), R=(150, 168, False)), shake=3))], lt, 1)); whale(c, 430, 1330 + 10 * math.sin(lt * 2), 1.22, 1 + .06 * math.sin(lt * 4), lt, 1, inner=inn); waves(c, 1640, lt + 2, "#2f7db8", 16, 380, -50); waves(c, 1780, lt + 4, "#24669c", 16, 420, 40); splash(c, 880, 1640, lt + .4, 12, .7)
def title(c): outline_text(c, "SWALLOWED", 540, 610, 150, "#ffd23f", 28); outline_text(c, "BY A WHALE", 540, 755, 122, "#ffffff", 26)
def S_cant(c, lt, k):                    # Except... it can't.
    sea(c, 1450, lt); whale(c, 440, 1330, 1.12, .12, lt, .5, bulge=.6); waves(c, 1640, lt + 2, "#2f7db8", 16, 380, -50); waves(c, 1780, lt + 4, "#24669c", 16, 420, 40); react(c, 560, 930, "?", .3 + .1 * math.sin(lt * 2), 1.2) if lt < .95 else tag(c, "IT CAN'T", 540, 720, 140, lt - .95, "#ffffff", "#d8232f")
def S_ten(c, lt, k):                     # Its mouth is ten feet wide.
    sea(c, 1620, lt); whale(c, 350, 1270, 1.1, ease(cl((lt + .2) / .5)), lt, 1); waves(c, 1720, lt + 2, "#2f7db8", 16, 380, -50); q = ease(cl((lt - .4) / .4)); arrow(c, 880, 1250, 880, 1250 - 250 * q, 1, 22, (1, .85, .2)); arrow(c, 880, 1250, 880, 1250 + 220 * q, 1, 22, (1, .85, .2)); tag(c, "10 FEET", 540, 690, 140, lt - .65, "#1d1b33", "#ffd23f")
def S_throat(c, lt, k):                  # But its throat? About the size of your fist.
    mouth(c, lt); jk(c, 250, 1850, 1.0, lt, "unsure" if lt < .9 else "shocked", dict(L=(42, -55, False), R=(128, 130, False))); c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(14); c.set_dash([34, 22], -lt * 60); c.new_path(); c.arc(540, 1140, 118, 0, 6.3); c.stroke(); c.set_dash([])
    if lt > .85: arrow(c, 830, 930, 680, 1060, 1, 22, (1, .85, .2)); tag(c, "FIST SIZED", 540, 720, 124, lt - .85, "#1d1b33", "#ffd23f")
def S_tongue(c, lt, k): mouth(c, lt, False); jk(c, 540, 1770, 1.15, lt, "unsure", dict(SHR, legs="sit"))
def S_dark(c, lt, k):                    # In the dark.
    c.set_source_rgb(.02, .01, .04); c.paint(); A = Art(c, 6, OLC); bl = .55 < lt < .63
    for sg in (-1, 1):
        if bl: c.rectangle(540 + sg * 62 - 40, 1096, 80, 10); c.set_source_rgb(1, 1, 1); c.fill()
        else: A.ell(540 + sg * 62, 1100, 46, 54, (1, 1, 1)); A.ell(540 + sg * 62 + 12 * math.sin(lt * 5), 1104, 18, 22, OLC, ol=False)
def S_fish(c, lt, k):                    # With about a thousand fish.
    mouth(c, lt, False); fishes(c, lt, 14); jk(c, 540, 1770, 1.15, lt, "shocked", dict(SHR, legs="sit")); fish_(c, 170, 1500, 1.0, FC[0], lt, 1); fish_(c, 920, 1480, 1.05, FC[1], lt, -1); tag(c, "1,000 FISH", 540, 720, 122, lt - .4, "#ffffff", "#1f7fd0")
def S_quiet(c, lt, k):                   # Nobody's talking.
    mouth(c, lt, False); jk(c, 540, 2080, 1.6, lt, "unsure"); fish_(c, 150, 1240, 1.35, FC[0], lt * .3, 1); fish_(c, 935, 1300, 1.3, FC[1], lt * .3, -1); fish_(c, 905, 1580, 1.15, FC[3], lt * .3, -1)
    for x, t0 in ((170, .1), (900, .45)): bubble(c, x, 1040, "...", min(1, max(0, lt - t0) / .3), 100, (0, 1))
def S_real(c, lt, k):                    # And this really happened.
    sky(c, (0, "#9fc4dd"), (1, "#eaf4fa"), y1=1450); peaks(c, 1450); waves(c, 1450, lt, "#3f7fa8", 12, 320, 60); kayak(c, 540, 1520 + 10 * math.sin(lt * 2), .95, .03 * math.sin(lt * 2), exp="happy", lt=lt, pose=HIP); waves(c, 1580, lt + 2, "#34709a", 14, 380, -50); waves(c, 1740, lt + 4, "#2a5f86", 16, 420, 40)
    tag(c, "THIS REALLY", 540, 660, 112, lt, "#ffffff", "#2f8f4f"); tag(c, "HAPPENED", 540, 830, 112, lt - .3, "#ffffff", "#2f8f4f")
def S_chile(c, lt, k):
    S_real(c, 9 + lt, 0) if False else None; sky(c, (0, "#9fc4dd"), (1, "#eaf4fa"), y1=1450); peaks(c, 1450); waves(c, 1450, lt + 1.5, "#3f7fa8", 12, 320, 60); kayak(c, 540, 1520 + 10 * math.sin(lt * 2 + 3), .95, .03 * math.sin(lt * 2 + 3), exp="happy" if lt < 1.5 else "unsure", lt=lt, pose=HIP); waves(c, 1580, lt + 3.5, "#34709a", 14, 380, -50)
    c.save(); g = ease(cl((lt - .7) / 1.2)); c.translate(540, 1800); c.scale(420 * g + 1, 90 * g + 1); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(.04, .08, .2, .6); c.fill(); waves(c, 1830, lt + 5.5, "#2a5f86", 16, 420, 40); tag(c, "CHILE, 2025", 540, 690, 124, lt - .2, "#1d1b33", "#ffd23f")
def S_scoop(c, lt, k):                   # scooped up a kayaker...
    sky(c, (0, "#9fc4dd"), (1, "#eaf4fa"), y1=1500); peaks(c, 1500); waves(c, 1500, lt, "#3f7fa8", 12, 320, 60); up = ease(cl((lt + .1) / .55)); cls = ease(cl((lt - .75) / .3))
    whale(c, 560, 1980 - 560 * up, 1.0, 1 - .9 * cls, lt, 1, rot=-.95, inner=lambda q: (q.save(), q.translate(150, 130), q.rotate(.95), kayak(q, 0, 0, .50, .1, lt=lt), q.restore())); waves(c, 1700, lt + 2, "#34709a", 16, 380, -50); waves(c, 1830, lt + 4, "#2a5f86", 16, 420, 40); splash(c, 560, 1700, lt, 18, 1.1)
def S_spat(c, lt, k):                    # and spat him straight back out.
    sky(c, (0, "#9fc4dd"), (1, "#eaf4fa"), y1=1500); peaks(c, 1500); waves(c, 1500, lt, "#3f7fa8", 12, 320, 60); q = cl((lt - .25) / 1.2); whale(c, 190, 1500, .85, .9 if lt > .2 else .2, lt, 1, rot=-.25); x, y = 560 + 270 * q, 1270 - 420 * math.sin(q * 2.6) * .8
    if lt > .2: kayak(c, x, y, .62, 1.4 * q - .3, lt=lt)
    for i in range(8): z = (lt * 1.6 + i / 8) % 1; Art(c, 5, OLC).ell(480 + 420 * z, 1330 - 260 * math.sin(z * 2.6) + 36 * (i % 3 - 1), 15, 18, H_("#bfe6ff"))
    waves(c, 1690, lt + 2, "#34709a", 16, 380, -50); waves(c, 1830, lt + 4, "#2a5f86", 16, 420, 40); tag(c, "SPAT OUT", 540, 690, 130, lt - .5, "#ffffff", "#d8232f")
def S_dad(c, lt, k):                     # His dad filmed the whole thing.
    sky(c, (0, "#9fc4dd"), (1, "#eaf4fa"), y1=1500); peaks(c, 1500); waves(c, 1500, lt, "#3f7fa8", 12, 320, 60); P_ = dict(L=(42, -55, False), R=(95, 120, False)); kayak(c, 520, 1640, 1.25, .02 * math.sin(lt * 2), DAD, "shocked", lt, P_, "#2bb5a5"); import handpos
    waves(c, 1720, lt + 2, "#34709a", 16, 380, -50); waves(c, 1850, lt + 4, "#2a5f86", 16, 420, 40); A = Art(c, 8, OLC); hx, hy = 925, 1195; A.poly([(hx - 48, hy - 95), (hx + 48, hy - 95), (hx + 48, hy + 85), (hx - 48, hy + 85)], H_("#20222e"), smooth=False); A.ell(hx - 18, hy - 62, 14, 14, H_("#7fd3ff"))
    c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.set_line_cap(0)
    for x, y, sx, sy in ((90, 640, 1, 1), (990, 640, -1, 1), (90, 1800, 1, -1), (990, 1800, -1, -1)): c.move_to(x + sx * 110, y); c.line_to(x, y); c.line_to(x, y + sy * 110); c.stroke()
    if lt % .8 < .5: c.arc(150, 710, 22, 0, 6.3); c.set_source_rgb(*H_("#ff2f3f")); c.fill()
    outline_text(c, "REC", 250, 712, 74, "#ffffff", 14)
def S_try(c, lt, k):                     # So the whale tries to swallow. Nope.
    n = lt > 1.5; sea(c, 1450, lt); whale(c, 440 + (5 * math.sin(lt * 40) if not n else 0), 1330, 1.12, 0, lt, .5 if not n else -1, bulge=1.5 if not n else .2); waves(c, 1640, lt + 2, "#2f7db8", 16, 380, -50); waves(c, 1780, lt + 4, "#24669c", 16, 420, 40)
    if n: tag(c, "NOPE", 540, 720, 170, lt - 1.5, "#ffffff", "#d8232f")
    else: react(c, 800, 1010, "sweat", .3 + .1 * math.sin(lt * 4), 1.0)
def S_spit(c, lt, k):                    # It spits you out.
    sea(c, 1500, lt); whale(c, 190, 1480, .95, 1, lt, 1, rot=-.2); q = cl(lt / 1.15); x, y = 520 + 300 * q, 1250 - 330 * math.sin(q * 2.5); c.save(); c.translate(x, y); c.rotate(3.2 * q); actor(c, "kid", ME, 0, 260, .72, [(0, dict(exp="scared", pose=dict(L=(150, 168, False), R=(95, 80, False), legs="kick")))], lt, 1); c.restore()
    for i in range(10): z = (lt * 1.6 + i / 10) % 1; Art(c, 5, OLC).ell(470 + 460 * z, 1330 - 300 * math.sin(z * 2.5) + 40 * (i % 3 - 1), 16, 19, H_("#bfe6ff"))
    waves(c, 1690, lt + 2, "#2f7db8", 16, 380, -50); waves(c, 1830, lt + 4, "#24669c", 16, 420, 40)
def S_rej(c, lt, k, txt=True):           # You've been rejected by a whale.
    sky(c, (0, "#7cc4ee"), (1, "#e9f7ff"), y1=1250); waves(c, 1220, lt, "#3f93cf", 10, 300, 50); c.move_to(-100, 1400); c.curve_to(300, 1370, 700, 1430, W + 100, 1390); c.line_to(W + 100, 2100); c.line_to(-100, 2100); c.close_path(); c.set_source_rgb(*H_("#f3d9a0")); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()
    whale(c, 820, 1235, .34, 0, lt, -1, flip=1); waves(c, 1300, lt + 1, "#3f93cf", 10, 300, 50, bottom=1385) if False else None
    shadow(c, 480, 1770, 130); jake(c, 480, 1770, 1.08, lt, "sad" if txt else "unsure", **(P0 if txt else dict(L=(42, -55, False), R=(30, 150, False))))
    for i in range(6): z = (lt * .9 + i / 6) % 1; Art(c, 5, OLC).ell(400 + (i * 47) % 180, 1290 + 430 * z, 9, 14, H_("#7fd3ff"))
    if txt and lt > .33:
        q = cl((lt - .33) / .16); s = 2 - ease(q); c.save(); c.translate(540, 790); c.rotate(-.12); c.scale(s, s); rrect(c, -440, -110, 440, 110, 26); c.set_source_rgba(1, 1, 1, .95 * q); c.fill_preserve(); c.set_line_width(20); c.set_source_rgb(*H_("#d8232f")); c.stroke(); c.select_font_face("Poppins", 0, 1); c.set_font_size(150); e = c.text_extents("REJECTED"); c.move_to(-e[2] / 2 - e[0], 54); c.show_text("REJECTED"); c.restore()
def S_ask(c, lt, k): S_rej(c, lt, k, False); outline_text(c, "WHO DO YOU", 540, 650, 116, "#ffffff", 24); outline_text(c, "TELL FIRST?", 540, 785, 132, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (2.09, S_cant, "pull"), (3.80, S_ten, "push"), (5.59, S_throat, "push"), (7.98, S_tongue, "pull"), (9.97, S_dark, "hold"), (10.76, S_fish, "pull"), (12.46, S_quiet, "push"), (13.79, S_real, "pull"), (15.33, S_chile, "push"), (17.47, S_scoop, "pull"),
         (18.93, S_spat, "pan_r"), (20.55, S_dad, "push"), (22.17, S_try, "push"), (24.24, S_spit, "pull"), (25.36, S_rej, "push"), (27.27, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json")); WORDS[46][0] = "2025,"; WORDS[47][0] = WORDS[48][0] = ""
CAP = run.caps(WORDS, 2); SKIP = {75}
FX = dict(pop=(4.45, 6.45, 11.2, 12.6, 12.95, 13.85, 15.55, 19.45), thud=(3.05, 17.9, 23.7, 25.7), ding=(14.1, 27.35))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
