"""Christmas Island: 100 Million Crabs (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from xmas import *
import run
OUT = "/home/claude/crabs"; END = 34.6
RANGER = dict(guy(14), top=H_("#4f8a4a"), top2=H_("#e9dfb0"), pants=H_("#7a6a4a"))
def palm(c, x, y, s, t=0, lean=1):
    c.save(); c.translate(x, y); c.scale(s * lean, s); A = Art(c, 8, OLC); tx, ty = 60 + 8 * math.sin(t), -430; c.set_line_cap(1)
    for w_, col in ((46, OLC), (30, H_("#a8784a"))): c.move_to(0, 0); c.curve_to(-20, -160, 10, -300, tx, ty); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    for a in (-2.9, -2.3, -.85, -.25, .25, 2.9 - .0): ex, ey = tx + 230 * math.cos(a), ty + 130 * math.sin(a) + 60; A.shape(lambda k: (k.move_to(tx, ty), k.curve_to(tx + 100 * math.cos(a), ty - 90, ex - 20, ey - 80, ex, ey), k.curve_to(ex - 40 * math.cos(a), ey - 30, tx + 70 * math.cos(a), ty - 10, tx, ty)), H_("#3fa35a"))
    for dx, dy in ((-16, 14), (18, 18)): A.ell(tx + dx, ty + dy, 19, 19, H_("#7a4a24"))
    c.restore()
def isle(c, y=1200, dusk=False):
    sky(c, (0, "#5cc3ee" if not dusk else "#141d52"), (1, "#d9f5ff" if not dusk else "#5a6ab8"), y1=y)
def jungle2(c, t, y=1300):
    isle(c, y); r = random.Random(3)
    for i in range(9): c.arc(i * 140 - 20, y - 90 - r.uniform(0, 80), 150, 0, 6.3); c.set_source_rgb(*H_("#5fb57a")); c.fill()
    c.rectangle(-200, y - 60, W + 400, 90); c.set_source_rgb(*H_("#5fb57a")); c.fill(); palm(c, 110, y + 30, 1.1, t); palm(c, 960, y + 30, 1.0, t + 2, -1); c.rectangle(-200, y, W + 400, 1200); c.set_source(lin(y, H, (0, "#8acb6a"), (1, "#63a44b"))); c.fill()
def sealine(c, t, y=1080):
    isle(c, y); c.rectangle(-200, y, W + 400, 900); c.set_source(lin(y, y + 260, (0, "#2f93c9"), (1, "#57c4dd"))); c.fill()
    for i in range(6): q = ((t * .15 + i / 6) % 1); c.rectangle(-200 + i * 173 + 30 * math.sin(t + i), y + 22 + i * 30, 170, 6); c.set_source_rgba(1, 1, 1, .5); c.fill()
    c.move_to(-200, 2200); c.line_to(-200, y + 230); x = -200
    while x < W + 220: c.line_to(x, y + 230 + 14 * math.sin(x / 90 + t * 1.5)); x += 14
    c.line_to(W + 220, 2200); c.close_path(); c.set_source(lin(y + 220, H, (0, "#f8e6ba"), (1, "#eccf8f"))); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()

# ---------- shots ----------
def S_hook(c, lt, k):
    jungle2(c, lt); c.move_to(390, 1300); c.line_to(690, 1300); c.line_to(1250, 2100); c.line_to(-170, 2100); c.close_path(); c.set_source_rgb(*H_("#6b7280")); c.fill(); crowd(c, lt, 1320, 1620, 60, 2, .26, .62, 40); jake(c, 540, 1770, 1.0, lt, "shocked", **SHR); crowd(c, lt, 1680, 1960, 26, 5, .72, 1.1, 60)
def title(c): outline_text(c, "100 MILLION", 540, 600, 152, "#ffd23f", 28); outline_text(c, "CRABS", 540, 765, 190, "#ffffff", 30)
def S_map(c, lt, k):                     # And every year, it gets taken over...
    c.set_source(lin(0, H, (0, "#2f93c9"), (1, "#3fb0d6"))); c.paint(); r = random.Random(4)
    for i in range(24): c.rectangle(r.random() * W + 16 * math.sin(lt + i), r.random() * H, 90, 6); c.set_source_rgba(1, 1, 1, .3); c.fill()
    P_ = [(200, 960), (330, 870), (480, 930), (640, 860), (860, 900), (900, 1060), (780, 1170), (830, 1340), (700, 1500), (560, 1420), (420, 1520), (260, 1450), (310, 1280), (190, 1150)]
    A = Art(c, 12, OLC); A.poly([(540 + (x - 540) * 1.1, 1180 + (y - 1180) * 1.1) for x, y in P_], H_("#f8e6ba"), smooth=True); A.poly(P_, H_("#5fb56a"), smooth=True); g = ease(cl((lt - .5) / 1.4)); r = random.Random(8); n = 0
    while n < int(110 * g):
        x, y = r.uniform(230, 850), r.uniform(910, 1460); 
        crab(c, 540 + (x - 540) * .88, 1180 + (y - 1180) * .9, .24, lt + n); n += 1
    tag(c, "CHRISTMAS ISLAND", 540, 690, 94, lt + .1, "#ffffff", "#d8232f")
def S_by(c, lt, k): jungle2(c, lt, 1500); crab(c, 540, 1430, 3.3, lt, exp="idle", wave=.8); tag(c, "CRABS", 540, 700, 160, lt - .12, "#ffffff", "#d8232f")
def S_count(c, lt, k):                   # Not a few. Up to a hundred million.
    sealine(c, lt, 960); m = int(6 + 130 * ease(cl((lt - .8) / 1.3))); crowd(c, lt, 1180, 1930, m, 3, .4, .95, 50); n = int(3 + 1e8 * ease(cl((lt - .85) / 1.5))); n = min(n, 100000000); tag(c, f"{n:,}", 540, 690, 132, 1, "#1d1b33", "#ffd23f")
def S_sea(c, lt, k):                     # Bright red. All walking to the sea.
    sealine(c, lt, 900); r = random.Random(6); Z = sorted((((r.random() - lt * .10) % 1), r.random(), r.random() * 9) for _ in range(95))
    for q, u, ph in Z: s = .16 + .85 * q ** 1.2; crab(c, 540 + (u - .5) * (330 + 1300 * q), 1150 + 800 * q, s, lt + ph)
    tag(c, "ALL TO THE SEA", 540, 690, 106, lt - .85, "#ffffff", "#1f7fd0")
def csign(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.limb([(0, 0), (0, -330)], 20, H_("#8a8f99")); A.poly([(0, -600), (170, -430), (0, -260), (-170, -430)], H_("#ffc21a"), smooth=False); crab(c, 0, -415, .62, 0); c.restore()
def S_road(c, lt, k):                    # They cross roads.
    jungle2(c, lt, 1350); c.rectangle(-200, 1400, W + 400, 330); c.set_source_rgb(*H_("#5c6270")); c.fill()
    for i in range(6): c.rectangle(-60 + i * 220, 1555, 120, 14); c.set_source_rgb(1, 1, 1); c.fill()
    P.car(c, 230, 1590, 1.25, "#3fa7ff"); csign(c, 900, 1390, .85); crowd(c, lt, 1440, 1900, 34, 7, .5, .95, 90, None) if False else None
    r = random.Random(9)
    for i in range(22): x = 560 + r.random() * 560; y = 1420 + ((r.random() * 520 + lt * 70) % 520); crab(c, x, y, .5 + (y - 1420) / 1300, lt + i)
def S_garden(c, lt, k):                  # They cross gardens.
    isle(c, 1400); palm(c, 960, 1430, 1.15, lt, -1); P.house(c, 380, 1430, 1.45, "#ffd23f", roof="#c0392b"); c.rectangle(-200, 1410, W + 400, 800); c.set_source(lin(1400, H, (0, "#8acb6a"), (1, "#63a44b"))); c.fill(); P.fence(c, -20, 1100, 1560, 1.3); crowd(c, lt, 1600, 1930, 26, 11, .62, 1.0, 80); crab(c, 300 + 60 * lt, 1450, .55, lt); crab(c, 700 + 60 * lt, 1440, .5, lt + 1)
def S_door(c, lt, k):                    # You open your front door... crab.
    c.set_source(lin(400, 1640, (0, "#ffe3a8"), (1, "#ffd080"))); c.paint(); c.rectangle(-200, 1640, W + 400, 700); c.set_source_rgb(*H_("#b98a5e")); c.fill(); A = Art(c, 12, OLC); A.poly([(470, 820), (990, 820), (990, 1640), (470, 1640)], (1, 1, 1), smooth=False); c.save(); c.rectangle(505, 855, 450, 785); c.clip(); sky(c, (0, "#5cc3ee"), (1, "#d9f5ff"), y1=1500); c.rectangle(400, 1500, 700, 300); c.set_source_rgb(*H_("#7cc060")); c.fill(); r = random.Random(5)
    for i in range(9): crab(c, 530 + i * 52, 1515 + 22 * (i % 2), .32, lt + i)
    if lt > .9: crab(c, 730, 1640 - 110 - 60 * (1 - back(cl((lt - .9) / .3))), 1.6, lt, exp="idle", wave=1)
    c.restore(); o = ease(cl((lt - .25) / .6)); w_ = 450 * (1 - o); 
    if w_ > 8: A.poly([(505, 855), (505 + w_, 855 - 30 * o), (505 + w_, 1640 + 30 * o), (505, 1640)], H_("#2e6fe0"), smooth=False); A.ell(505 + w_ * .86, 1270, 18, 18, H_("#ffd23f"))
    jake(c, 250, 1800, 1.1, lt, "happy" if lt < 1.0 else "shocked", **(dict(L=(20, 10, False), R=(95, 80, False)) if lt < 1.0 else SHR)); tag(c, "CRAB.", 540, 680, 160, lt - 1.15, "#ffffff", "#d8232f")
def bridge(c, y, lt, n=9, arrow_=False):
    A = Art(c, 10, OLC); c.set_line_cap(0)
    pts = [(-60, y + 330), (170, y), (910, y), (1140, y + 330)]
    for x in (250, 830): A.poly([(x - 26, y + 20), (x + 26, y + 20), (x + 26, 1760), (x - 26, 1760)], H_("#8d99a8"), smooth=False)
    A.poly(pts + [(1140, y + 400), (900, y + 62), (180, y + 62), (-60, y + 400)], H_("#4c9a6a"), smooth=False)
    for i in range(n):
        q = ((i / n + lt * .06) % 1); d = q * 1560
        if d < 400: t_ = d / 400; x, yy = -60 + 230 * t_, y + 330 * (1 - t_)
        elif d < 1160: x, yy = 170 + (d - 400) * .973, y
        else: t_ = (d - 1160) / 400; x, yy = 910 + 230 * t_, y + 330 * t_
        crab(c, x, yy - 42, .58, lt + i)
def S_bridge(c, lt, k):                  # So the island built them their own bridge.
    jungle2(c, lt, 1420); c.move_to(400, 1440); c.line_to(680, 1440); c.line_to(1000, 2100); c.line_to(80, 2100); c.close_path(); c.set_source_rgb(*H_("#5c6270")); c.fill(); q = back(cl(lt / .5)); c.save(); c.translate(0, 600 * (1 - q)); bridge(c, 1130, lt, 9); c.restore(); tag(c, "CRAB BRIDGE", 540, 690, 120, lt - .7, "#1d1b33", "#ffd23f")
def S_five(c, lt, k):                    # Five meters high. And the crabs actually use it.
    jungle2(c, lt + 2, 1420); c.rectangle(-200, 1560, W + 400, 260); c.set_source_rgb(*H_("#5c6270")); c.fill(); bridge(c, 1080, lt + 2, 11 if lt > 1.2 else 5); P.car(c, 330 - 60 * lt if False else 800 - 60 * lt, 1740, .95, "#ff8fc4")
    if lt < 1.35: arrow(c, 540, 1420, 540, 1190, 1, 20, (1, 1, 1)); arrow(c, 540, 1420, 540, 1660, 1, 20, (1, 1, 1)); tag(c, "5 METERS", 540, 690, 136, lt, "#ffffff", "#1f7fd0")
    else: tag(c, "THEY USE IT!", 540, 690, 124, lt - 1.35, "#ffffff", "#2f8f4f")
def blower(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); A.poly([(60, -24), (330, 10), (330, 52), (60, 26)], H_("#2c2f3a"), smooth=False); A.ell(20, 0, 78, 62, H_("#ff8a1f")); c.set_source_rgb(*OLC); c.set_line_width(20); c.new_path(); c.arc(16, -62, 34, math.pi, 0); c.stroke(); c.restore()
def S_blow(c, lt, k, talk=False):        # People even clear the roads with rakes and leaf blowers.
    jungle2(c, lt, 1400); c.rectangle(-200, 1480, W + 400, 340); c.set_source_rgb(*H_("#5c6270")); c.fill(); lf = lt > 1.95 or talk; A = Art(c, 8, OLC); A_(c, "man", RANGER, 270, 1800, 1.0, lt, "happy", dict(L=(42, -55, False), R=(60, 60, False)), 3)
    if not lf:
        a = .25 * math.sin(lt * 6); c.save(); c.translate(640, 1380); c.rotate(-.25 + a * .6); A.limb([(0, -230), (0, 330)], 18, H_("#b98a5e")); A.limb([(-80, 335), (80, 335)], 16, H_("#8a8f99")); [A.limb([(x, 335), (x, 385)], 10, H_("#8a8f99")) for x in (-75, -38, 0, 38, 75)]; c.restore()
    else:
        blower(c, 600, 1395, .95)
        for i in range(6): z = (lt * 2 + i / 6) % 1; yy = 1470 + 22 * (i - 2.5) * (1 + z); c.move_to(920 + 160 * z, yy - 60); c.line_to(990 + 160 * z, yy - 60 + 6 * (i - 2.5)); c.set_source_rgba(1, 1, 1, .8 * (1 - z)); c.set_line_width(10); c.set_line_cap(1); c.stroke()
    for i in range(7): z = ((lt * (.75 if lf else .25) + i / 7) % 1); c.save(); c.translate(800 + 400 * z, 1650 - (190 * math.sin(math.pi * z) if lf else 0) + 34 * (i % 3)); c.rotate((6 * z * (1 if i % 2 else -1)) if lf else 0); crab(c, 0, 0, .62, lt + i, exp="o" if lf else "idle"); c.restore()
    if not talk: tag(c, "RAKES" if not lf else "LEAF BLOWERS", 540, 690, 124, lt - 1.5 if not lf else lt - 2.05, "#1d1b33", "#ffd23f")
def S_job(c, lt, k):                     # Imagine that job. "What do you do?" "I blow crabs off the road."
    c.set_source(lin(400, 1640, (0, "#7b5cff"), (1, "#b79bff"))); c.paint(); c.rectangle(-200, 1640, W + 400, 700); c.set_source_rgb(*H_("#4a3a8c")); c.fill()
    for i in range(22): x = -20 + i * 54; c.arc(x, 800 + 34 * math.sin(i * math.pi / 5.5) ** 2, 13, 0, 6.3); c.set_source_rgb(*H_(("#ffd23f", "#7fd3ff", "#7be08a", "#ff9f4a")[i % 4])); c.fill()
    A_(c, "mom", V_W, 270, 1800, .98, lt, "happy" if lt < 2.2 else "shocked", HIP, 5); A_(c, "man", RANGER, 800, 1800, 1.0, lt, "happy", dict(L=(30, 128, False), R=(42, -55, False)), 3)
    if 1.1 < lt < 1.82: bubble(c, 340, 930, "What do you do?", min(1, (lt - 1.1) / .25), 70, (-.4, 1))
    if lt > 1.82: bubble(c, 540, 930, "I blow crabs off the road.", min(1, (lt - 1.82) / .25), 64, (1.4, 1))
def nbeach(c, t):
    sealine(c, t, 1150); c.rectangle(-200, -200, W + 400, 1350); c.set_source(lin(0, 1150, (0, "#0a1038"), (1, "#3a4fa0"))); c.fill(); stars(c, .5, 0, (0, 0, W, 1140)); c.rectangle(-200, 1150, W + 400, 1100); c.set_source_rgba(.04, .06, .28, .42); c.fill()
def S_moon(c, lt, k):                    # At the beach, they wait for the right moon,
    nbeach(c, lt); moon(c, 540, 820, 150)
    for x, y, s in ((200, 1640, .95), (520, 1580, .85), (840, 1650, 1.0), (360, 1800, 1.15), (700, 1810, 1.15)): lit(c, lambda q: crab(q, x, y, s, lt * .3 + x), (.82, .72, .74))
def S_eggs(c, lt, k):                    # drop their eggs in the sea...
    nbeach(c, lt); moon(c, 850, 800, 100); A = Art(c, 5, OLC)
    r = random.Random(3)
    for i in range(46): z = (lt * .8 + r.random()) % 1; x0 = (260, 760)[i % 2]; A.ell(x0 + r.uniform(-150, 150) * (.4 + z), 1480 - 130 * math.sin(z * 3.1) - 170 * z, 12, 12, H_("#ffb36b"))
    for j, (x, s) in enumerate(((260, 1.25), (760, 1.3))): lit(c, lambda q: crab(q, x, 1560, s, lt + j), (.86, .76, .78))
    tag(c, "EGGS!", 540, 690, 140, lt - .4, "#1d1b33", "#ffd23f")
def S_home(c, lt, k):                    # and walk all the way home.
    jungle2(c, lt, 1400); c.save(); A = Art(c, 7, OLC)
    for i in range(2):
        x = 250 + i * 520 + 25 * lt; y = 1700; hx, hy = x + 172, y - 150 - 22 * math.sin((lt + i) * 6 + 1); crab(c, x, y, 1.25, lt + i, exp="sad" if i == 1 else "idle")
        c.set_source_rgb(*OLC); c.set_line_width(10); c.new_path(); c.arc(hx, hy, 28, math.pi, 0); c.stroke(); A.poly([(hx - 66, hy), (hx + 66, hy), (hx + 66, hy + 92), (hx - 66, hy + 92)], H_(("#ffb43f", "#2bb5a5")[i]), smooth=False); A.limb([(hx - 66, hy + 46), (hx + 66, hy + 46)], 5, OLC)
    c.restore(); tag(c, "HOME TIME", 540, 690, 124, lt - .1, "#ffffff", "#2f8f4f")
def S_ask(c, lt, k):                     # So... Merry Christmas. Would you live there?
    sealine(c, lt, 1080); palm(c, 120, 1500, 1.3, lt); palm(c, 985, 1500, 1.2, lt + 2, -1); xtree(c, 830, 1640, 1.15, lt); jake(c, 480, 1770, 1.08, lt, "happy" if lt < 1.4 else "unsure", **(UP if lt < 1.4 else SHR))
    for x, y, s in ((170, 1760, .95), (800, 1800, 1.0), (330, 1880, .8), (650, 1890, .8)): crab(c, x, y, s, lt + x, hat=True)
    if lt < 1.35: tag(c, "MERRY CHRISTMAS!", 540, 690, 98, lt - .5, "#ffffff", "#d8232f")
    else: outline_text(c, "WOULD YOU", 540, 620, 120, "#ffffff", 24); outline_text(c, "LIVE THERE?", 540, 765, 138, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (2.32, S_map, "push"), (4.62, S_by, "push"), (5.67, S_count, "pull"), (8.58, S_sea, "push"), (10.84, S_road, "pan_r"), (12.04, S_garden, "pan_l"), (13.24, S_door, "push"), (15.18, S_bridge, "pull"), (17.40, S_five, "push"), (20.34, S_blow, "pan_r"), (23.40, S_job, "push"),
         (26.63, S_moon, "push"), (28.84, S_eggs, "pull"), (30.26, S_home, "pan_l"), (31.73, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json")); WORDS[97][0] = "sea,"; WORDS[41][0] = "door,"; CAP = run.caps(WORDS, 4); SKIP = {42, 51, 105}
FX = dict(pop=(2.4, 9.45, 15.95, 17.5, 18.8, 21.9, 22.45, 24.55, 25.25, 29.3, 30.4, 33.15), thud=(4.8, 14.45), ding=(8.0, 32.3))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
