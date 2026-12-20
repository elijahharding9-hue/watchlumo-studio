"""Santa's Got 30 Hours (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from xmas import *
import run
OUT = "/home/claude/santa"; END = 30.7
def nsky(c, t, ym=1500): sky(c, (0, "#060a24"), (.6, "#14235c"), (1, "#3a57a8"), y1=ym); stars(c, .55, 0); moon(c, 850, 760, 105)
def streak(c, x0, x1, y, n=9, seed=2, a=.8):
    r = random.Random(seed); c.set_line_cap(1)
    for i in range(n): yy = y + r.uniform(-120, 170); c.move_to(x0 - r.uniform(0, 200), yy); c.line_to(x1, yy); c.set_source_rgba(1, .87, .45, a * r.uniform(.3, 1)); c.set_line_width(r.uniform(5, 13)); c.stroke()

def S_hook(c, lt, k): nsky(c, lt); streak(c, -60, 260, 1150); sleigh(c, 330, 1180, .88, lt, rot=-.10, herd=2); roofs(c, lt, 900, 1620); snowfall(c, lt, 40, 4, .7, .9)
def title(c): outline_text(c, "900 HOUSES", 540, 590, 152, "#ffd23f", 28); outline_text(c, "EVERY SECOND", 540, 735, 118, "#ffffff", 24)
def S_time(c, lt, k):                    # And he's got more time than you think.
    nsky(c, lt); c.rectangle(-200, 1620, W + 400, 600); c.set_source_rgb(*H_("#e4edff")); c.fill(); P.wall_clock(c, 790, 1050, 2.3, 11, lt * 14); santa(c, 360, 1820, 1.02, lt, "unsure" if lt < .7 else "happy", dict(L=(42, -55, False), R=(128, 130, False))); snowfall(c, lt, 40, 4, .7, .9); tag(c, "MORE TIME?", 540, 690, 122, lt - .4, "#1d1b33", "#ffd23f")
def S_world(c, lt, k):                   # He follows the night around the world.
    space(c, .6); cx, cy, R = 540, 1180, 330; earth(c, cx, cy, R, lt * 1.2, 0, False); a = -2.4 + lt * .95; c.save(); c.new_path(); c.arc(cx, cy, R - 3, 0, 6.3); c.clip(); c.translate(cx, cy); c.rotate(a + math.pi / 2); g = cairo.LinearGradient(0, -60, 0, 40); g.add_color_stop_rgba(0, .02, .02, .16, .82); g.add_color_stop_rgba(1, .02, .02, .16, 0); c.set_source(g); c.paint(); c.restore()
    c.save(); c.translate(cx + (R + 110) * math.cos(a), cy + (R + 110) * math.sin(a)); c.rotate(a + math.pi / 2); sleigh(c, -60, 0, .33, lt, herd=2); c.restore(); tag(c, "FOLLOWS THE NIGHT", 540, 660, 92, lt - .25, "#ffffff", "#1f3a8a")
def S_thirty(c, lt, k):                  # With time zones, that's more than thirty hours.
    nsky(c, lt); A = Art(c, 8, OLC)
    for i, (nm, x, h) in enumerate((("FIJI", 220, 12), ("PARIS", 540, 1), ("HAWAII", 860, 2))):
        q = back(cl((lt - .12 - .28 * i) / .25))
        if q > 0: c.save(); c.translate(x, 1040); c.scale(q, q); P.wall_clock(c, 0, 0, 1.75, h, 0); text(c, nm, 0, 190, 58); c.restore()
    c.rectangle(-200, 1760, W + 400, 600); c.set_source_rgb(*H_("#e4edff")); c.fill(); 
    santa(c, 540, 1840, .62, lt, "happy", HIP); v = int(31 * ease(cl((lt - 1.2) / .9))); tag(c, f"{min(v, 30)}+ HOURS" if v >= 30 else f"{v} HOURS", 540, 710, 160, 1 if lt > 1.2 else 0, "#1d1b33", "#ffd23f")
def S_easy(c, lt, k):                    # Sounds easy.
    sky(c, (0, "#3a57a8"), (1, "#9db8f2"), y1=1620); c.rectangle(-200, 1620, W + 400, 600); c.set_source_rgb(*H_("#f2f7ff")); c.fill(); xtree(c, 900, 1660, 1.2, lt); santa(c, 480, 1820, 1.02, lt, "smug", HIP); tag(c, "EASY", 540, 690, 160, lt - .3, "#ffffff", "#2f8f4f")
def S_math(c, lt, k):                    # Let's do the math.
    c.set_source(lin(400, 1640, (0, "#cfe6ff"), (1, "#e9f4ff"))); c.paint(); c.rectangle(-200, 1640, W + 400, 700); c.set_source_rgb(*H_("#c9a77c")); c.fill(); A = Art(c, 10, OLC); A.poly([(400, 760), (1020, 760), (1020, 1260), (400, 1260)], H_("#b07a45"), smooth=False); A.poly([(430, 790), (990, 790), (990, 1230), (430, 1230)], H_("#2f6b4f"), smooth=False)
    text(c, "100,000,000", 710, 925, 78); text(c, "÷ 31 hours", 710, 1040, 76); text(c, "= ???", 710, 1165, 100, H_("#ffd23f")); santa(c, 220, 1830, .98, lt, "unsure", dict(L=(42, -55, False), R=(95, 108, False)))
def S_homes(c, lt, k):                   # Say he only visits a hundred million homes.
    sky(c, (0, "#14235c"), (1, "#5b78c9"), y1=1000); few_stars(c, 20, 3, 900); c.rectangle(-200, 1000, W + 400, 1200); c.set_source_rgb(*H_("#dfe9ff")); c.fill(); z = 2.2 - 1.35 * ease(cl(lt / 2.4)); cols = ("#7d6cc9", "#c9705a", "#4f8fc9", "#c99a4a", "#5aa377")
    for row in range(9):
        s = (.14 + .055 * row) * z; y = 1010 + (row / 8) ** 1.35 * 900 * (.8 + .25 * z) 
        for i in range(-9, 10): 
            x = 540 + (i + (.5 if row % 2 else 0)) * 330 * s * 1.25
            if -200 < x < W + 200 and y < 2300: P.house(c, x, y, s * 1.05, cols[(i * 3 + row * 2) % 5], roof="#f4f8ff", night=True, lights=(True, (i + row) % 2 == 0, True))
    n = int(1e8 * ease(cl((lt - .5) / 1.6))); tag(c, f"{n:,}", 540, 650, 132, 1, "#1d1b33", "#ffd23f"); tag(c, "HOMES", 540, 835, 96, lt - .5, "#ffffff", "#d8232f")
def S_900(c, lt, k):                     # That's about nine hundred... every second.
    nsky(c, lt); streak(c, -60, 200, 1180, 14, int(lt * 15), .9); sleigh(c, 300 + 16 * math.sin(lt * 30), 1200, .8, lt * 2, "shocked" if lt > 1.4 else "happy", -.04, 2); roofs(c, lt, 2600, 1640); n = int(900 * ease(cl((lt - .2) / 1.0))); tag(c, f"{n} HOMES", 540, 650, 138, 1, "#1d1b33", "#ffd23f"); tag(c, "EVERY SECOND", 540, 825, 92, lt - 1.5, "#ffffff", "#d8232f")
def S_steps(c, lt, k):                   # Parks. Chimney. Presents. Gone.
    if lt < 1.23:
        nsky(c, lt); A = Art(c, 10, OLC); A.poly([(-100, 1560), (1180, 1560), (1180, 2100), (-100, 2100)], H_("#f4f8ff"), smooth=False); A.poly([(700, 1180), (980, 1180), (980, 1580), (700, 1580)], H_("#a3523e"), smooth=False); A.poly([(670, 1130), (1010, 1130), (1010, 1200), (670, 1200)], (1, 1, 1), smooth=False)
        if lt < .6: sleigh(c, 260, 1400 - 260 * (1 - ease(cl(lt / .3))), .8, lt, herd=1); tag(c, "PARKS", 540, 690, 150, lt + .1, "#1d1b33", "#ffd23f")
        else:
            q = cl((lt - .6) / .5); sleigh(c, 130, 1400, .8, 0, "idle", herd=0) if False else None; c.save(); c.rectangle(0, 0, W, 1132); c.clip(); santa(c, 840, 1340 + 520 * q, .95, lt, "happy", UP); c.restore(); tag(c, "CHIMNEY", 400, 690, 150, lt - .55, "#1d1b33", "#ffd23f")
    else:
        g = lt > 2.02; cosy(c, lt); A = Art(c, 8, OLC)
        for x, y, w, h, a, b in ((430, 1740, 170, 140, "#3fa7ff", "#ffd23f"), (600, 1760, 130, 180, "#35a36a", "#ffffff"), (330, 1800, 150, 110, "#8f6bff", "#ffd23f")): A.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], H_(a), smooth=False); A.poly([(x - 14, y - h), (x + 14, y - h), (x + 14, y), (x - 14, y)], H_(b), smooth=False); A.ell(x - 22, y - h - 12, 22, 14, H_(b)); A.ell(x + 22, y - h - 12, 22, 14, H_(b))
        if not g: santa(c, 800, 1790, 1.0, lt, "happy", dict(L=(95, 80, False), R=(20, 10, False)))
        else:
            for i in range(7): z = cl((lt - 2.02) / .5); a = i * .9; c.arc(800 + 90 * z * math.cos(a) * 2, 1350 + 260 * z * math.sin(a), 46 * (1 - z * .6), 0, 6.3); c.set_source_rgba(1, 1, 1, .8 * (1 - z)); c.fill()
        tag(c, "PRESENTS" if not g else "GONE", 540, 690, 150, lt - 1.2 if not g else lt - 2.0, "#1d1b33" if not g else "#ffffff", "#ffd23f" if not g else "#d8232f")
def S_never(c, lt, k):                   # That's why you've never seen him.
    cosy(c, lt); jake(c, 640, 1790, 1.1, lt, "unsure", L=(42, -55, False), R=(128, 165, False)); q = cl((lt - .35) / .22)
    if 0 < q < 1: streak(c, -300 + 1500 * q - 500, -300 + 1500 * q, 1250, 14, 4, 1); 
    if lt > .75: react(c, 640, 1000, "?", .3 + .1 * math.sin(lt * 2), 1.1)
def S_blink(c, lt, k):                   # In one blink, he's done ninety houses.
    cosy(c, lt, False); jake(c, 540, 2180, 1.62, lt, "idle" if lt < .4 else "shocked"); z = math.sin(math.pi * cl((lt - .25) / .42)); NSlids(c, z if z > .02 else 0); 
    if lt > .55: tag(c, f"{int(90 * cl((lt - .55) / .5))} HOUSES", 540, 690, 150, lt - .5, "#1d1b33", "#ffd23f")
from neversleep import lids as NSlids
def tabl(c, y=1500):
    A = Art(c, 10, OLC); A.poly([(90, y), (990, y), (1050, y + 80), (30, y + 80)], H_("#d9a066"), smooth=False); A.poly([(50, y + 80), (1030, y + 80), (1030, y + 130), (50, y + 130)], H_("#b07a45"), smooth=False)
    for x in (110, 970): A.limb([(x, y + 130), (x, 2100)], 44, H_("#b07a45"))
def milk(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC); A.poly([(-52, -190), (52, -190), (42, 0), (-42, 0)], H_("#dff1fb"), smooth=False); A.poly([(-49, -150), (49, -150), (41, -4), (-41, -4)], (1, 1, 1), smooth=False, ol=False); c.restore()
def S_cookie(c, lt, k):                  # And if everyone leaves one cookie?
    cosy(c, lt); tabl(c); A = Art(c, 9, OLC); A.ell(440, 1530, 220, 44, (1, 1, 1)); A.ell(440, 1522, 150, 26, H_("#e9eef5")); cookie(c, 440, 1385, 130, .1 * math.sin(lt * 2)); milk(c, 790, 1545, 1.5); tag(c, "1 COOKIE", 540, 690, 140, lt - 1.1, "#1d1b33", "#ffd23f")
def S_pile(c, lt, k):                    # That's a hundred million cookies.
    nsky(c, lt); c.rectangle(-200, 1700, W + 400, 600); c.set_source_rgb(*H_("#e4edff")); c.fill(); r = random.Random(4); g = ease(cl((lt + .25) / 1.2)); Z = []
    for i in range(330): u = r.random(); hgt = 820 * g * (1 - abs(u * 2 - 1) ** 1.2); Z.append((1860 - r.random() * hgt, -40 + u * 1160, r.uniform(48, 72), r.random() * 6))
    for y, x, rr, a in sorted(Z, key=lambda z: z[0]): cookie(c, x, y, rr, a)
    santa(c, 540, 1080 + 700 * (1 - g) + 260, .42, lt, "shocked", SHR) if g > .6 else None; n = int(1e8 * ease(cl(lt / 1.3))); tag(c, f"{n:,}", 540, 630, 126, 1, "#1d1b33", "#ffd23f"); tag(c, "COOKIES", 540, 795, 88, lt - .4, "#ffffff", "#8a5530")
def S_full(c, lt, k):                    # Before breakfast.
    sky(c, (0, "#ff9f5a"), (1, "#ffe1a8"), y1=1620); sun(c, 840, 900, 100); c.rectangle(-200, 1620, W + 400, 600); c.set_source_rgb(*H_("#f2f7ff")); c.fill(); c.save(); c.translate(520, 1800); c.scale(1.25, 1); santa(c, 0, 0, 1.0, lt, "tired", P0); c.restore(); r = random.Random(3)
    for i in range(8): cookie(c, 130 + i * 120, 1800 + r.uniform(-30, 60), 46, i)
    tag(c, "BEFORE BREAKFAST", 540, 690, 96, lt - .1, "#ffffff", "#d8232f")
def S_ask(c, lt, k):                     # what are you leaving out for him tonight?
    cosy(c, lt); jake(c, 640, 1790, 1.1, lt, "happy", L=(42, -55, False), R=(95, 105, False)); A = Art(c, 7, OLC); A.ell(900, 1230, 120, 26, (1, 1, 1)); cookie(c, 860, 1180, 50); cookie(c, 935, 1178, 48, 1); outline_text(c, "WHAT ARE YOU", 540, 630, 116, "#ffffff", 24); outline_text(c, "LEAVING OUT?", 540, 770, 126, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (1.74, S_time, "pull"), (3.38, S_world, "hold"), (5.57, S_thirty, "push"), (8.23, S_easy, "pull"), (9.14, S_math, "push"), (10.39, S_homes, "hold"), (13.21, S_900, "hold"), (15.93, S_steps, "push"), (18.51, S_never, "pull"),
         (19.89, S_blink, "hold"), (22.39, S_cookie, "push"), (24.41, S_pile, "pull"), (26.52, S_full, "push"), (27.60, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json")); CAP = run.caps(WORDS, 2); SKIP = {47, 48, 49, 50, 75}
FX = dict(pop=(2.2, 3.7, 8.6, 10.95, 14.75, 15.97, 16.6, 17.24, 23.5, 24.85), thud=(18.0, 26.7), ding=(7.7, 12.5, 14.4, 21.0))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
