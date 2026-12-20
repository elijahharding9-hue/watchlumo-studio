"""What If You Never Slept Again? Reuses longnight.py (room, captions) + moonv.py + sungone.py.
python3 neversleep.py still t.. | sheet out.png | sfx out.wav | f0 f1 out.mp4 | thumb out.jpg"""
import sys, math, random, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import longnight as N
import moonv as M
from longnight import *
from say import sign
from wardrobe import random_casual
OUT = "/home/claude/neversleep"; END = 46.5; FPS = 30
FR = random_casual("kid", 23, ME)
RG = dict(ME, top=H_("#7d8f6a"), top2=H_("#e8e0c8"), pants=H_("#6b5a48"), hair=H_("#3a2a1e"), shoe=H_("#3b3430"), sole=H_("#d8d0c0"))
TALK = dict(L=(42, -55, False), R=(95, 80, False))

def bags(c, x, fy, sc, a=1.0):
    """Tired purple bags under Jake's eyes."""
    hx, hy = x + 4 * sc, fy - 572 * sc; c.save(); c.set_line_cap(1)
    for ex, ey in ((-28, 13), (37, 7)):
        c.new_path(); c.arc(hx + ex * sc, hy + ey * sc, 13 * sc, .35, math.pi - .35); c.set_source_rgba(*H_("#7a4a86"), .85 * a); c.set_line_width(6 * sc); c.stroke()
    c.restore()
def JK(c, x, fy, sc, lt, exp, pose=P0, night=False, tired=0.0, st=ME, seed=1, **kw):
    def d(k):
        actor(k, "kid", st, x, fy, sc, [(0, dict(exp=exp, pose=pose, **kw))], lt, seed)
        if tired > 0 and exp not in ("sleep",): bags(k, x + 4 * math.sin((lt + seed) * .9), fy, sc, tired)
    lit(c, d, (.93, .88, .87) if night else (1, 1, 1))
def day(c, n, lt, col="#ffd23f", bgc="#141d42", x=540, y=690): tag(c, f"DAY {n}", x, y, 140, lt + .25, col, bgc)
def lids(c, k):
    """Eyelids closing over the whole screen, k 0..1."""
    if k <= 0: return
    c.set_source_rgb(.02, .02, .05); h = (H / 2 + 150) * k
    for sg in (0, 1):
        c.save(); c.translate(0, H if sg else 0); c.scale(1, -1 if sg else 1); c.move_to(-100, -100); c.line_to(W + 100, -100); c.line_to(W + 100, h - 130 * (1 - k)); c.curve_to(W * .7, h + 120, W * .3, h + 120, -100, h - 130 * (1 - k)); c.close_path(); c.fill(); c.restore()
def aclock(c, x, y, s, rot, t):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC); r = H_("#e23b3b")
    for sg in (-1, 1): A.ell(sg * 42, -74, 30, 24, H_("#ffd23f")); A.limb([(sg * 40, 62), (sg * 56, 92)], 14, r)
    A.ell(0, 0, 80, 80, r); A.ell(0, 0, 60, 60, (1, 1, 1)); c.set_source_rgb(*OLC); c.set_line_width(8); c.set_line_cap(1); c.move_to(0, 0); c.line_to(0, -42); c.move_to(0, 0); c.line_to(28, 12); c.stroke(); c.restore()
def mug(c, x, y, s=1.0, col="#ffd23f", rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 6, OLC); c.set_source_rgb(*OLC); c.set_line_width(20); c.arc(30, -32, 17, -1.4, 1.4); c.stroke(); c.set_source_rgb(*H_(col)); c.set_line_width(9); c.arc(30, -32, 17, -1.5, 1.5); c.stroke()
    A.poly([(-32, -64), (32, -64), (28, 0), (-28, 0)], H_(col), smooth=False); A.ell(0, -64, 32, 9, H_("#5a3a24")); c.restore()
def plates(c, x, y, n, s=1.0):
    A = Art(c, 5, OLC)
    for i in range(n): A.ell(x + (7 if i % 2 else -6) * s, y - 10 * s - i * 17 * s, 62 * s, 15 * s, H_("#ffffff" if i % 2 else "#cfe3f5"))
def sheet(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.scale(1, .55); c.rotate(rot); c.scale(s, s); Art(c, 5, OLC).poly([(-58, -74), (58, -74), (58, 74), (-58, 74)], (1, 1, 1), smooth=False); c.set_source_rgb(*H_("#b9c2cb"))
    for i in range(4): c.rectangle(-40, -50 + i * 28, 80 - (i % 2) * 26, 8); c.fill()
    c.restore()
def shirt(c, x, y, s, col, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * .62); Art(c, 7, OLC).poly([(-50, -60), (-118, -22), (-94, 26), (-58, 4), (-66, 74), (62, 80), (56, 6), (98, 22), (116, -28), (46, -60), (0, -38)], H_(col), smooth=False); c.restore()
def bin_(c, x, y, s=1.0):
    A = Art(c, 7, OLC)
    for (dx, dy, r, col) in ((-34, -168, 34, "#ffffff"), (28, -178, 38, "#e9eef2"), (2, -206, 30, "#fff3d6"), (-92, -14, 28, "#ffffff"), (98, -10, 26, "#e9eef2")): A.poly([(x + (dx + r * math.cos(i * .9) * (1 if i % 2 else .78)) * s, y + (dy + r * math.sin(i * .9) * (1 if i % 2 else .8)) * s) for i in range(7)], H_(col), smooth=False)
    A.poly([(x - 70 * s, y - 150 * s), (x + 70 * s, y - 150 * s), (x + 54 * s, y), (x - 54 * s, y)], H_("#5d6b85"), smooth=False)
def rm(c, t, lvl=1, plant="idle", front=True, pic=True):
    """One room, same window, same camera. lvl 1 = day one (tidy) ... 2 = day two, 3 = day seven, 4 = day eleven (wrecked + dark). Things only get added."""
    def d(k):
        A = Art(k, 8, OLC); k.set_source(lin(500, 1640, (0, "#6f86d6"), (1, "#8fa3ea"))); k.paint(); k.set_source_rgb(*H_("#b98a5e")); k.rectangle(-200, 1600, W + 400, 700); k.fill(); k.set_source_rgb(1, 1, 1); k.rectangle(-200, 1578, W + 400, 24); k.fill()
        k.set_source_rgba(0, 0, 0, .12); k.set_line_width(4)
        for y in (1680, 1760, 1850): k.move_to(-200, y); k.line_to(W + 200, y)
        k.stroke()
        if lvl >= 4:                                                   # day tally scratched on the wall
            k.set_source_rgba(1, 1, 1, .75); k.set_line_width(8); k.set_line_cap(1)
            for i in range(11): x = 755 + (i % 5) * 22 + (i // 5) * 112; y0 = 1100; (k.move_to(x, y0), k.line_to(x + 4, y0 + 70)) if i % 5 < 4 else (k.move_to(x - 98, y0 + 60), k.line_to(x - 8, y0 + 10))
            k.stroke()
        # window: same place every time
        x, y, w, h = 262, 1010, 300, 320; k.save(); k.rectangle(x - w / 2, y - h / 2, w, h); k.clip(); k.set_source(lin(850, 1170, (0, "#6cc4f5"), (1, "#d6f1ff"))); k.paint(); k.set_source_rgb(1, 1, 1)
        for dx in (0, 34, 70): k.arc(200 + dx, 940, 28, 0, 6.3); k.fill()
        k.restore(); k.set_source_rgb(*OLC); k.set_line_width(34); k.rectangle(x - w / 2, y - h / 2, w, h); k.stroke(); k.set_source_rgb(1, 1, 1); k.set_line_width(20); k.rectangle(x - w / 2, y - h / 2, w, h); k.move_to(x, y - h / 2); k.line_to(x, y + h / 2); k.move_to(x - w / 2, y); k.line_to(x + w / 2, y); k.stroke()
        tl = {1: 0, 2: 0, 3: .07, 4: .16}[lvl]; k.save(); k.translate(x - w / 2 - 50, y - h / 2 - 34); k.rotate(tl); k.translate(-(x - w / 2 - 50), -(y - h / 2 - 34))
        if lvl == 4: A.limb([(52, 816), (250, 810), (310, 846), (472, 816)], 14, H_("#555a66"))     # bent rail
        else: A.limb([(52, 816), (472, 816)], 14, H_("#555a66"))
        for sg, cw in ((-1, {1: 52, 2: 52, 3: 150, 4: 196}[lvl]), (1, {1: 52, 2: 60, 3: 118, 4: 160}[lvl])):
            ex = x + sg * (w / 2 + 34); ix = ex - sg * cw; bot = y + h / 2 + 46; torn = [(ix, bot - 70), (ix + sg * cw * .3, bot - 6), (ix + sg * cw * .5, bot - 80), (ix + sg * cw * .75, bot - 4)] if lvl == 4 else [(ix, bot)]
            A.poly([(ex, 820), (ix, 820)] + torn + [(ex, bot)], H_("#e85d8a"), smooth=False); k.set_source_rgba(0, 0, 0, .16); k.set_line_width(6)
            for q in (.33, .66): xx = ex + (ix - ex) * q; k.move_to(xx, 832); k.line_to(xx, bot - 84 * (lvl == 4) - 8)
            k.stroke()
        k.restore()
        if pic and lvl < 4: k.save(); k.translate(930, 880); k.rotate({1: 0, 2: .05, 3: .30}[lvl]); P.picture(k, 0, 0, .95); k.restore()
        P.sofa(k, 590, 1660, 1.45, "#3aa899", cushion=lvl < 2); pal(k, 955, 1668, .95, plant, t)
        if lvl >= 4: k.save(); k.translate(700, 1535); k.rotate(.1); shirt(k, 0, 0, .95, "#8f7bff", .15); k.restore()
        P.table(k, 200, 1800, 1.1, w=330, h=150); mug(k, 110, 1634, .95)
        if lvl >= 2:
            mug(k, 196, 1634, .95, "#7fd3ff"); k.save(); k.translate(400, 1790); k.rotate(.3); A.poly([(-70, -42), (62, -50), (74, 34), (-64, 44)], H_("#ffd23f"), smooth=True); k.restore()
        if lvl >= 3: plates(k, 300, 1634, 5, .95); mug(k, 448, 1705, .9, "#ff8fc4", 1.5); shirt(k, 800, 1745, 1.0, "#e23b3b", -.1); sheet(k, 300, 1850, .95, .4); sheet(k, 690, 1870, .9, -.5); sheet(k, 930, 1830, .9, .9)
        if lvl >= 4:
            plates(k, 300, 1556, 4, .95); plates(k, 560, 1880, 3, 1.05); plates(k, 60, 1880, 4, 1.05); bin_(k, 905, 1840, 1.05); sheet(k, 420, 1890, .9, -1.1); sheet(k, 780, 1895, .9, .3); snack(k, "flat", 170, 1876, 1.1, .1)
            k.save(); k.translate(775, 1690); k.rotate(1.1); P.picture(k, 0, 0, .9); k.restore()
    m = {1: None, 2: (.97, .95, .95), 3: (.86, .79, .79), 4: (.50, .40, .40)}[lvl]
    d(c) if m is None else lit(c, d, m)

# ---------- shots ----------
def S_hook(c, lt, k):                    # You decide to never sleep again.  (alarm clock goes out of the window)
    rm(c, lt, 1); JK(c, 640, 1760, 1.05, lt, "happy", dict(L=(118, 150, False), R=(42, -55, False))); q = cl((lt + .25) / 1.5); x = 500 - 270 * q; y = 1190 - 330 * math.sin(q * 2.2) * .55
    if q < .98: aclock(c, x, y, .95 - .45 * q, -5 * q, lt)
def title(c): outline_text(c, "NEVER SLEEP", 540, 560, 136, "#ffffff", 26); outline_text(c, "AGAIN", 540, 735, 190, "#ffd23f", 28)
def S_one(c, lt, k):                     # Day one, you're fine. Just a little grumpy.
    g = lt > 1.25; rm(c, lt, 1); JK(c, 590, 1760, 1.05, lt - (1.25 if g else 0), "angry" if g else "happy", HIP if g else UP); day(c, 1, lt, "#ffffff", "#e8703a", 600)
    if g: react(c, 790, 1050, "anger", .3 + .1 * math.sin(lt * 4), .8)
def S_two(c, lt, k):                     # Day two. Your brain starts switching off for a few seconds at a time. You don't even notice.
    z = max([0] + [math.sin(math.pi * cl((lt - a) / d)) ** .5 for a, d in ((1.70, .62), (3.05, .75))]); rm(c, lt, 2, "bored"); JK(c, 590, 1760, 1.05, lt, "sleep" if z > .5 else ("unsure" if lt < 3.8 else "happy"), SHR if 2.4 < lt < 3 or lt > 3.85 else P0, tired=.6); lids(c, z); day(c, 2, lt, x=600)
def S_micro(c, lt, k):                   # They're called microsleeps.
    rm(c, lt, 2, "bored", pic=False); JK(c, 540, 2180, 1.62, lt, "sleep", P0); react(c, 830, 1010, "zzz", .3 + .08 * math.sin(lt * 2), 1.2); tag(c, "MICROSLEEPS", 540, 690, 112, lt - .25, "#1d1b33", "#ffd23f")
def S_sign(c, lt, k):                    # Day four. You look at a street sign... and for a second, it's a person.
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1430); P.bush(c, 120, 1440, 1.1); P.bush(c, 560, 1440, .9); P.bush(c, 1000, 1440, 1.1); P.road(c, -150, W + 150, 1430, 1.5); per = 3.2 < lt; wob = .05 * math.sin(lt * 7) if per else 0
    c.save(); c.translate(790, 1560); c.rotate(wob); c.translate(-790, -1560); A = Art(c, 8, OLC)
    if per:
        e = back(cl((lt - 3.2) / .25)); A.limb([(790, 1320), (790 - 120 * e, 1350 - 20 * e), (790 - 170 * e, 1250 + 20 * math.sin(lt * 12))], 22, H_("#8a8f99")); A.limb([(790, 1320), (790 + 110 * e, 1370), (790 + 150 * e, 1440)], 22, H_("#8a8f99"))
        for sg in (-1, 1): A.limb([(790, 1500), (790 + sg * 46 * e, 1560)], 22, H_("#8a8f99")); A.ell(790 + sg * 56 * e, 1566, 34, 17, H_("#e23b3b"))
    A.limb([(790, 1130), (790, 1505 if per else 1560)], 24, H_("#8a8f99")); A.poly([(790, 900), (960, 1070), (790, 1240), (620, 1070)], H_("#ffc21a"))
    if per:
        for sg in (-1, 1): A.ell(790 + sg * 46, 1045, 27, 31, (1, 1, 1)); A.ell(790 + sg * 46 - 8, 1050, 12, 14, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(9); c.set_line_cap(1); c.new_path(); c.arc(790, 1105, 38, .25, math.pi - .25); c.stroke()
    else: outline_text(c, "!", 790, 1070, 190, "#1d1b33", 0)
    c.restore(); JK(c, 330, 1600, .95, lt if not per else lt - 3.2, "shocked" if per else "unsure", SHR if per else P0, tired=.8); day(c, 4, lt)
def S_story(c, lt, k):                   # Day seven. You've told your friend the same story four times.
    rm(c, lt, 3, "bored"); n = 1 + min(3, int(max(0, lt - .75) / .62)); JK(c, 330, 1760, 1.0, lt, "happy", dict(L=(42, -55, False), R=(95 + 14 * math.sin(lt * 6), 80, False)), tired=.9); JK(c, 800, 1760, .95, lt, "unsure" if n < 4 else "angry", HIP, st=FR, seed=4, lean=3 + 2 * n)
    day(c, 7, lt); bubble(c, 450, 905, "So there's this houseplant...", min(1, max(0, lt - .6) / .3), 50, (-1, 1)) if lt > .6 else None
    if lt > .75: p = ((lt - .75) / .62) % 1; tag(c, f"x{n}", 905, 1010, 84, .3 if n == 4 else .12 + p, "#ffffff", "#e23b3b")
def S_hide(c, lt, k):                    # He's started hiding.  (behind the houseplant)
    def d(q):
        q.set_source(lin(500, 1640, (0, "#6f86d6"), (1, "#8fa3ea"))); q.paint(); q.set_source_rgb(*H_("#b98a5e")); q.rectangle(-200, 1640, W + 400, 700); q.fill(); q.set_source_rgb(1, 1, 1); q.rectangle(-200, 1620, W + 400, 24); q.fill(); shirt(q, 110, 1770, 1.2, "#e23b3b", .2); sheet(q, 180, 1880, 1.1, .5); sheet(q, 640, 1890, 1.1, -.4)
    lit(c, d, (.86, .79, .79))
    up = 30 * math.sin(lt * 2.4); JK(c, 800 + up, 1850, 1.2, lt, "scared", P0, st=FR, seed=4, lean=9); pal(c, 440, 1800, 2.5, "bored", lt)
    c.save(); c.arc(940 + up, 1160, 168, 0, 6.3); c.clip(); JK(c, 800 + up, 1850, 1.2, lt, "scared", P0, st=FR, seed=4, lean=9); c.restore()      # face in front of the leaf
def S_count(c, lt, k):                   # Day eleven. ...count down from a hundred in sevens. You get to sixty-five...
    rm(c, lt, 4, "bored"); A = Art(c, 10, OLC); A.poly([(452, 800), (1000, 800), (1000, 1062), (452, 1062)], H_("#b07a45"), smooth=False); A.poly([(476, 824), (976, 824), (976, 1038), (476, 1038)], H_("#2f6b4f"), smooth=False)
    ts = (2.40, 2.75, 3.10, 3.45, 3.80, 4.15)
    for i, v in enumerate((100, 93, 86, 79, 72, 65)):
        q = cl((lt - ts[i]) / .18)
        if q > 0: c.save(); c.translate(560 + (i % 3) * 166, 880 + (i // 3) * 102); c.scale(back(q), back(q)); c.select_font_face("Poppins", 0, 1); c.set_font_size(86); e = c.text_extents(str(v)); c.move_to(-e[2] / 2 - e[0], 31); c.set_source_rgb(*((1, .83, .25) if v == 65 else (1, 1, 1))); c.show_text(str(v)); c.restore()
    JK(c, 590, 1760, 1.05, lt, "tired" if lt < 2.3 else "unsure", P0 if lt < 2.3 else SHR, True, tired=1); day(c, 11, lt, "#ffffff", "#c0392b")
def S_forget(c, lt, k):                  # ...and forget what you're doing.
    rm(c, lt, 4, "bored"); JK(c, 540, 2180, 1.62, lt, "unsure", P0, True, tired=1)
    for i, (x, y) in enumerate(((240, 930), (850, 880), (540, 760))): react(c, x, y, "?", .3 + .1 * math.sin(lt * 2 + i), .9 + .3 * (i == 2)) if lt > .12 * i else None
def old(c, t):
    sky(c, (0, "#e9d9b4"), (1, "#d3bd8e")); c.set_source_rgb(*H_("#a98a5c")); c.rectangle(-200, 1640, W + 400, 700); c.fill()
    r = random.Random(int(t * 10)); c.set_source_rgba(.35, .25, .12, .22); c.set_line_width(3)
    for i in range(3): x = r.random() * W; c.move_to(x, 0); c.line_to(x + 4, H); c.stroke()
def S_card(c, lt, k):                    # hard cut to black, no movement
    c.set_source_rgb(0, 0, 0); c.paint(); c.select_font_face("Poppins", 0, 1); c.set_font_size(300); e = c.text_extents("1964"); c.move_to(540 - e[2] / 2 - e[0], 960 - e[3] / 2 - e[1]); c.set_source_rgb(1, 1, 1); c.show_text("1964")
def S_randy(c, lt, k):                   # And this really happened. In 1964, a seventeen-year-old called Randy Gardner
    lt += .62; old(c, lt); JK(c, 540, 1760, 1.12, lt, "happy" if lt < 4 else "idle", HIP if lt > 1.5 else P0, st=RG, seed=2)
    if lt < 1.5: tag(c, "TRUE STORY", 540, 720, 120, lt + .1, "#ffffff", "#b5562c")
    else: tag(c, "1964", 540, 690, 160, lt - 1.5, "#ffffff", "#6b4a2e")
    if lt > 3.85: tag(c, "RANDY GARDNER, 17", 540, 900, 70, lt - 3.85, "#3a2a1e", "#fff3d6")
def S_264(c, lt, k):                     # stayed awake for two hundred and sixty-four hours.
    old(c, lt); JK(c, 540, 1760, 1.12, lt, "tired", P0, st=RG, seed=2, tired=1); v = int(264 * ease(cl(lt / 2.0))); tag(c, f"{v} HOURS", 540, 720, 150, 1, "#ffffff", "#b5562c")
def S_bed(c, lt, k):                     # Then he slept for fourteen... and woke up fine.
    old(c, lt); w = lt > 1.75
    if w: sun(c, 860, 900, 100)
    P.bed(c, 540, 1760, 1.75, "#7d8f6a", "#fff8e6", "#b5562c", made=not w)
    if not w:
        c.save(); c.translate(250, 1470); c.rotate(-math.pi / 2 + .12); lit(c, lambda q: None) if False else None; person(c, "kid", RG, 0, 572 * .85, .85, "sleep", "front", dict(L=(3, 2, False), R=(3, 2, False))); c.restore()
        A = Art(c, 8, OLC); b = 6 * math.sin(lt * 2); A.poly([(385, 1455 - b), (910, 1478), (918, 1700), (378, 1700)], H_("#b5562c"), smooth=False); A.poly([(385, 1455 - b), (450, 1457 - b), (444, 1700), (378, 1700)], H_("#fff8e6"), smooth=False); react(c, 380, 1230, "zzz", .3 + .08 * math.sin(lt * 2), 1.1)
    else: JK(c, 560, 1860, 1.08, lt - 1.75, "happy", UP, st=RG, seed=2, jump=70)
    tag(c, "14 HOURS" if not w else "FINE!", 540, 700, 140, lt if not w else lt - 1.75, "#ffffff", "#6b4a2e" if not w else "#2f8f4f")
def S_record(c, lt, k):                  # But he doesn't hold the record anymore. Someone did four hundred and fifty-three.
    sky(c, (0, "#2a3580"), (1, "#141a45")); b = cl((lt - 1.95) / .35); A = Art(c, 9, OLC); hh = ((300, 260, "RANDY", "264", "#b8c2d9", RG, 2), (780, 420, "NEW RECORD", "453", "#ffd23f", FR, 4))
    for i, (x, h, nm, v, col, st, sd) in enumerate(hh):
        e = 1 if i == 0 else back(b)
        if e <= 0: continue
        top = 1800 - h * e; JK(c, x, top + 6, .74, lt, ("happy" if lt < 1.9 else "sad") if i == 0 else "happy", (HIP if lt < 1.9 else P0) if i == 0 else UP, st=st, seed=sd, tired=.8)
        A.poly([(x - 205, top), (x + 205, top), (x + 205, 2100), (x - 205, 2100)], H_(col), smooth=False); outline_text(c, v, x, top + 130, 150, "#ffffff", 18); text(c, "HOURS", x, top + 250, 62, OLC)
    tag(c, "RECORD", 540, 690, 110, 1, "#1d1b33", "#ffd23f") if lt < 1.9 else tag(c, "453 HOURS", 540, 690, 130, lt - 1.9, "#1d1b33", "#ffd23f")
def S_shut(c, lt, k):                    # Then Guinness shut it down... because it's too dangerous.
    sky(c, (0, "#2a3580"), (1, "#141a45")); A = Art(c, 10, OLC); A.poly([(190, 840), (890, 840), (890, 1680), (190, 1680)], H_("#2f7d5a"), smooth=False); A.poly([(225, 875), (855, 875), (855, 1645), (225, 1645)], H_("#fff6df"), smooth=False)
    text(c, "RECORD BOOK", 540, 960, 64, OLC); text(c, "Longest time awake", 540, 1070, 52, H_("#6b5a48"))
    for i in range(6): c.set_source_rgb(*H_("#d8ccb0")); c.rectangle(285, 1160 + i * 72, 510 - (i % 3) * 90, 16); c.fill()
    q = cl((lt - .62) / .16)
    if q > 0:
        s = 2.2 - 1.2 * ease(q); c.save(); c.translate(540, 1330); c.rotate(-.2); c.scale(s, s); c.set_line_width(20); c.set_source_rgba(*H_("#d8232f"), .95 * q); rrect(c, -330, -115, 330, 115, 26); c.stroke(); c.select_font_face("Poppins", 0, 1); c.set_font_size(150); e = c.text_extents("CLOSED"); c.move_to(-e[2] / 2 - e[0], 54); c.show_text("CLOSED"); c.restore()
    if lt > 1.5: tag(c, "TOO DANGEROUS", 540, 700, 104, lt - 1.5, "#ffffff", "#c0392b")
def S_ask(c, lt, k):                     # So... what's the longest you've ever stayed awake?
    rm(c, lt, 4, "bored"); JK(c, 590, 1760, 1.05, lt, "tired" if lt < 1.2 else "unsure", P0 if lt < 1.2 else SHR, True, tired=1)
    if lt > .45: outline_text(c, "YOUR RECORD?", 540, 690, 106, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (2.12, S_one, "pull"), (4.87, S_two, "push"), (9.74, S_micro, "push"), (11.09, S_sign, "pan_r"), (15.28, S_story, "pull"), (18.63, S_hide, "push"), (19.92, S_count, "pull"), (24.95, S_forget, "push"),
         (26.26, S_card, "hold"), (26.88, S_randy, "pull"), (31.22, S_264, "push"), (34.09, S_bed, "pull"), (36.83, S_record, "push"), (41.12, S_shut, "pull"), (44.04, S_ask, "push")]
WORDS = json.load(open(OUT + "/words.json")); WORDS[80][0] = "sixty-five"; WORDS[81][0] = ""
CAP = [(6, 7), (8, 9), (10, 13), (14, 15), (16, 20), (21, 24), (25, 27), (28, 31), (32, 33), (34, 34), (35, 36), (37, 39), (40, 42), (43, 46), (47, 49), (50, 51), (52, 55), (56, 58), (59, 60), (61, 63), (64, 65), (66, 69), (70, 74), (75, 76), (77, 80), (82, 84), (85, 86),
       (87, 88), (89, 90), (91, 94), (95, 98), (99, 101), (102, 104), (105, 110), (111, 113), (114, 115), (116, 119), (120, 123), (124, 126), (127, 128), (129, 133), (134, 135), (136, 138), (139, 140), (141, 142), (143, 144), (145, 147), (148, 150)]
SKIP = {87, 6, 14, 34, 35, 50, 64, 91, 99, 105, 129, 141}   # a big card already says it
N.WORDS, N.CAP, N.SKIP, N.END = WORDS, CAP, SKIP, END
M.WORDS, M.CAP, M.SHOTS, M.END, M.title, M.caption = WORDS, CAP, SHOTS, END, title, N.caption
frame = M.frame
def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, fn, _ in SHOTS[1:]:
        if fn is not S_card: place(buf, t0 - .12, whoosh(.35), .10)
    for tb in (2.2, 4.95, 10.0, 11.15, 15.35, 16.1, 16.7, 17.3, 17.95, 20.0, 22.35, 22.7, 23.05, 23.4, 23.75, 24.1, 27.8, 30.1, 35.85): place(buf, tb, pop(), .26)
    for tb in (6.65, 8.0, 14.32, 26.26, 41.85): place(buf, tb, thud(), .5)
    for tb in (38.8, 33.3): place(buf, tb, ding(1320, .8), .22)
    return buf[:int(END * SR)]
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx": from bro import write_wav; write_wav(a[2], make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, *_) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in ((0 if j == 0 else t0 + .45), t0 + (t1 - t0) * .9): im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (297, 528), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 518), 0, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        R = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        for n in range(0, len(R), 2): cv2.imwrite(a[2].replace(".png", f"_{n//2}.png"), np.vstack(R[n:n + 2]))
        sys.exit()
    if a[1] == "thumb": cv2.imwrite(a[2], frame(8)[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 93]); sys.exit()
    if a[1] == "still":
        for x in a[2:]: cv2.imwrite(f"{OUT}/st_{x}.png", cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
