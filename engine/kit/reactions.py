"""What If Your Reactions Were 10x Faster? (see run.py for commands)"""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
from say import beard
import run
OUT = "/home/claude/reactions"; END = 32.3
SLEEVE = ME["top"]

def pan_(c, seed=1, col="#ffffff", cx=540, cy=1150, a=.35):
    """Slow-motion rings/lines round the middle."""
    r = random.Random(seed); c.set_line_cap(1)
    for i in range(26): an = r.random() * 6.3; q = r.uniform(430, 520); c.move_to(cx + q * math.cos(an), cy + q * 1.5 * math.sin(an)); c.line_to(cx + (q + 320) * math.cos(an), cy + (q + 320) * 1.5 * math.sin(an)); c.set_source_rgba(*H_(col), a); c.set_line_width(r.uniform(4, 9)); c.stroke()
def toast(c, x, y, s, rot=0, face=None):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    f = lambda m: (lambda k: (k.move_to(-70 * m, 70 * m), k.line_to(70 * m, 70 * m), k.line_to(70 * m, -20 * m), k.curve_to(105 * m, -50 * m, 80 * m, -95 * m, 35 * m, -84 * m), k.line_to(-35 * m, -84 * m), k.curve_to(-80 * m, -95 * m, -105 * m, -50 * m, -70 * m, -20 * m), k.close_path()))
    A.shape(f(1), H_("#b5702e")); A.shape(f(.78), H_("#f4cf8c"), ol=False); A.poly([(-26, -30), (24, -36), (30, 12), (-22, 18)], H_("#ffe14d")); c.restore()
def trail(c, fn, x0, y0, x1, y1, n=4, a=.22):
    for i in range(n): q = i / n; c.push_group(); fn(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q); c.pop_group_to_source(); c.paint_with_alpha(a * (.4 + .6 * q))
def kitchen(c):
    c.set_source(lin(400, 1640, (0, "#ffe9c9"), (1, "#ffd9a3"))); c.paint(); c.rectangle(-200, 1620, W + 400, 700); c.set_source_rgb(*H_("#c98f5e")); c.fill(); c.rectangle(-200, 1600, W + 400, 22); c.set_source_rgb(1, 1, 1); c.fill()
    P.window(c, 800, 960, 1.15); P.kitchen_unit(c, 300, 1640, 1.5, w if False else "#2bb5a5", width=520); P.fridge(c, 940, 1640, 1.45)
def ball(c, x, y, r, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); A = Art(c, 8, OLC); A.ell(0, 0, r, r, H_("#e23b3b")); c.save(); c.arc(0, 0, r - 4, 0, 6.3); c.clip(); c.set_source_rgb(1, 1, 1); c.set_line_width(r * .16); c.arc(-r * 1.1, 0, r, -1, 1); c.stroke(); c.arc(r * 1.1, 0, r, 2.14, 4.14); c.stroke(); c.restore(); c.restore()
def park(c):
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1500); P.tree(c, 110, 1520, 1.3); P.tree(c, 1000, 1520, 1.15, "round", "#2f9150"); P.bush(c, 560, 1512, 1.1); c.rectangle(-200, 1500, W + 400, 700); c.set_source(lin(1500, 1920, (0, "#7cb65c"), (1, "#5d9a45"))); c.fill()
def cape(c, x, fy, sc, t, col="#d8232f"):
    A = Art(c, 9, OLC); top = fy - 480 * sc; pts = [(x - 60 * sc, top)] + [(x + (-60 + 120 * q) * sc, top) for q in (1,)]
    def sh(k):
        k.move_to(x - 55 * sc, top); k.line_to(x + 55 * sc, top); w = 30 * math.sin(t * 8)
        k.curve_to(x + 210 * sc, top + 60, x + (330 * sc) + w, top + 190 * sc, x + 420 * sc + w, top + 330 * sc); k.curve_to(x + 320 * sc, top + 330 * sc + w, x + 230 * sc, top + 430 * sc - w, x + 120 * sc, top + 390 * sc); k.line_to(x - 40 * sc, top + 300 * sc); k.close_path()
    A.shape(sh, H_(col))
def fly(c, x, y, s, t, exp="idle", wings=True):
    """Big friendly cartoon fly facing us."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); f = .35 * math.sin(t * 60) if wings else .1
    for sg in (-1, 1):
        c.save(); c.scale(sg, 1); c.translate(60, -60); c.rotate(-.5 + f); c.scale(1, 1); c.save(); c.translate(150, -10); c.scale(160, 62); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.set_source_rgba(.85, .95, 1, .75); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(7); c.stroke(); c.restore()
        for j in range(3): A.limb([(sg * 70, 90 + j * 40), (sg * (165 + 10 * j), 90 + j * 62), (sg * (185 + 4 * j), 150 + j * 66)], 13, H_("#2c2f45"))
    A.ell(0, 130, 112, 150, H_("#4a5070")); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(14)
    for j in range(3): c.move_to(-92 + j * 6, 130 + j * 46); c.curve_to(-40, 156 + j * 46, 40, 156 + j * 46, 92 - j * 6, 130 + j * 46); c.stroke()
    A.ell(0, -40, 118, 100, H_("#3a3f5c"))
    for sg in (-1, 1):
        A.limb([(sg * 30, -130), (sg * 60, -190)], 9, H_("#2c2f45")); A.ell(sg * 76, -62, 78, 88, H_("#d8404f")); c.save(); c.translate(sg * 76, -62); c.scale(76, 86); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.save(); c.clip(); c.set_source_rgba(.4, 0, .1, .4); c.set_line_width(4)
        for q in range(-9, 10): c.move_to(sg * 76 + q * 22 - 80, -160); c.line_to(sg * 76 + q * 22 + 80, 40); c.move_to(sg * 76 + q * 22 + 80, -160); c.line_to(sg * 76 + q * 22 - 80, 40)
        c.stroke(); c.restore(); A.ell(sg * 70, -50, 27, 31, (1, 1, 1)); A.ell(sg * 66, -46, 13, 15, OLC, ol=False)
        if exp == "bored": c.save(); c.translate(sg * 76, -62); c.scale(78, 88); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.close_path(); c.set_source_rgb(*H_("#3a3f5c")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(7); c.stroke()
    c.set_source_rgb(*OLC); c.set_line_width(8); c.set_line_cap(1); c.new_path()
    c.arc(0, 18, 26, .3, math.pi - .3) if exp != "bored" else (c.move_to(-24, 36), c.line_to(24, 36)); c.stroke(); c.restore()
def klass(c, hour=2, minute=0, dim=False):
    def d(k):
        k.set_source(lin(400, 1640, (0, "#cfe6ff"), (1, "#e9f4ff"))); k.paint(); k.rectangle(-200, 1640, W + 400, 700); k.set_source_rgb(*H_("#c9a77c")); k.fill(); A = Art(k, 10, OLC)
        A.poly([(60, 780), (620, 780), (620, 1130), (60, 1130)], H_("#b07a45"), smooth=False); A.poly([(88, 806), (592, 806), (592, 1104), (88, 1104)], H_("#2f6b4f"), smooth=False); text(k, "7 x 8 = ?", 340, 980, 92); P.wall_clock(k, 850, 950, 1.75, hour, minute)
    lit(c, d, (.72, .66, .66)) if dim else d(c)
def dsk(c, x, y):
    A = Art(c, 9, OLC); A.poly([(x - 250, y), (x + 250, y), (x + 290, y + 70), (x - 290, y + 70)], H_("#d9a066"), smooth=False); A.poly([(x - 270, y + 70), (x + 270, y + 70), (x + 270, y + 110), (x - 270, y + 110)], H_("#b07a45"), smooth=False)
    for sg in (-1, 1): A.limb([(x + sg * 230, y + 110), (x + sg * 230, y + 420)], 26, H_("#8a8f99"))
    A.poly([(x - 110, y + 12), (x + 30, y + 12), (x + 24, y + 56), (x - 126, y + 56)], (1, 1, 1), smooth=False); c.set_line_cap(1)
    for w_, col in ((20, OLC), (10, H_("#ffd23f"))): c.move_to(x + 70, y + 46); c.line_to(x + 150, y + 22); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()

# ---------- shots ----------
def S_hook(c, lt, k):                    # You wake up, and your reactions are ten times faster.  (everything falls, frozen in the air)
    bedroom(c, False, True); sl = lt * 10; pan_(c, 3)
    jake(c, 540, 1800, 1.05, lt, "shocked" if lt < 1.6 else "happy", **(WID if lt < 1.6 else UP)); mug(c, 215, 1180 + sl, 1.5, "#ffd23f", .5 + .06 * lt); aclock(c, 880, 1130 + sl, 1.15, -.35 - .05 * lt, 0)
    toast(c, 800, 1420 + sl, .8, .4 + .05 * lt); shoe_(c, 190, 1500 + sl, 1.0, "#35a36a", -.5 + .05 * lt)
WID = dict(L=(95, 105, False), R=(95, 105, False))
from quicksand import shoe as shoe_
def title(c): outline_text(c, "10x FASTER", 540, 630, 168, "#ffd23f", 30); outline_text(c, "REACTIONS", 540, 785, 126, "#ffffff", 26)
def S_hero(c, lt, k):                    # You think you're a superhero.
    sky(c, (0, "#ff8f5a"), (1, "#ffd98a"), y1=1600); c.save(); c.translate(540, 1200); c.rotate(lt * .15)
    for i in range(12): c.rotate(math.pi / 6); c.move_to(0, 0); c.line_to(-150, -1500); c.line_to(150, -1500); c.close_path(); c.set_source_rgba(1, 1, 1, .14); c.fill()
    c.restore(); A = Art(c, 10, OLC); A.poly([(120, 1740), (960, 1740), (960, 2100), (120, 2100)], H_("#8a5a6b"), smooth=False); A.poly([(80, 1700), (1000, 1700), (1000, 1750), (80, 1750)], H_("#c98a8a"), smooth=False)
    cape(c, 540, 1710, 1.12, lt); jake(c, 540, 1710, 1.12, lt, "smug", **HIP); tag(c, "SUPERHERO?", 540, 700, 124, lt - .35, "#ffffff", "#d8232f")
def S_drop(c, lt, k):                    # You drop your toast. You catch it.
    kitchen(c); got = lt > 1.1; y = 1240 + 150 * cl(lt / 1.05) if not got else 1290; jake(c, 480, 1800, 1.1, lt, "shocked" if lt < .7 else "happy", L=(42, -55, False), R=(95, 80, False) if not got else (95, 105, False))
    f = lambda x, yy: toast(c, x, yy, .95, .3 if not got else 0)
    if not got: trail(c, f, 770, 1170, 770, y)
    f(770 if not got else 748, y if got is False else 1212); tag(c, "CAUGHT IT", 540, 690, 124, lt - 1.15, "#ffffff", "#2f8f4f")
def S_again(c, lt, k):                   # You drop it again, just to show off.
    kitchen(c); p = (lt / .95) % 2; up = p if p < 1 else 2 - p; y = 1205 - 230 * math.sin(math.pi * ((lt / .95) % 1)); jake(c, 480, 1800, 1.1, lt, "smug", L=(42, -55, False), R=(95, 105, False)); trail(c, lambda x, yy: toast(c, x, yy, .95, lt * 5), 748, 1205, 748, y, 3, .18); toast(c, 748, y, .95, lt * 6.6); tag(c, "SHOWING OFF", 540, 690, 112, lt - 1.05, "#1d1b33", "#ffd23f")
def S_ball(c, lt, k):                    # Someone throws a ball at your head.
    park(c); x = 960 - 190 * ease(cl(lt / 1.5)); y = 1150 + 12 * math.sin(lt * 2); jake(c, 330, 1800, 1.1, lt, "idle" if lt < .5 else "unsure", **P0); f = lambda a, b: ball(c, a, b, 88, -.5 * lt); trail(c, f, 1160, 1110, x, y, 5, .25); f(x, y); tag(c, "SLOW MOTION", 540, 690, 112, lt - .4, "#ffffff", "#1f7fd0")
def S_sigh(c, lt, k):                    # You've got time to sigh first.
    park(c); jake(c, 330, 1800, 1.1, lt, "tired", **HIP); x = 770 - 60 * lt; ball(c, x, 1150, 88, -.5 * (lt + 1.5)); bubble(c, 340, 890, "*sigh*", min(1, max(0, lt - .25) / .3), 96, (0, 1))
    for i in range(3): q = ((lt * .9 + i * .33) % 1); c.arc(450 + 130 * q, 1215 + 10 * i - 20 * q, 14 + 20 * q, 0, 6.3); c.set_source_rgba(1, 1, 1, .7 * (1 - q)); c.fill()
def hall2(c):
    c.set_source(lin(400, 1640, (0, "#ffd9e6"), (1, "#ffeef4"))); c.paint(); c.rectangle(-200, 1640, W + 400, 700); c.set_source_rgb(*H_("#b9a5d8")); c.fill(); A = Art(c, 8, OLC)
    for i in range(6): x = -40 + i * 200; A.poly([(x, 960), (x + 190, 960), (x + 190, 1640), (x, 1640)], H_(("#6fb7e8", "#5aa6dc")[i % 2]), smooth=False); [A.limb([(x + 55, 1020 + j * 26), (x + 135, 1020 + j * 26)], 7, H_("#3b7fb3"), ) for j in range(3)]; A.ell(x + 160, 1310, 10, 10, (1, 1, 1))
def talk(c, lt, s, exp, big=0, grow=0.0, jpose=P0, sz=96):
    hall2(c); jake(c, 290, 1800, 1.05, lt, exp, **jpose); hx, hy = 290 + 4 * 1.05, 1800 - 572 * 1.05
    if grow > 0: beard(c, hx + 4 * math.sin((lt + 1) * .9), hy, 1.05, 1800, grow, lt)
    actor(c, "kid", FR, 800, 1800, 1.0, [(0, dict(exp="happy", pose=dict(L=(42, -55, False), R=(95, 80, False))))], lt * .25, 4)
    bubble(c, 560, 860, s, 1, sz, (1, 1))
def S_friend(c, lt, k): talk(c, lt, "H", "happy", sz=110, jpose=dict(L=(42, -55, False), R=(42, -55, False)))
def S_slow(c, lt, k):                    # And it's... so... slow.
    n = int(cl((lt - .2) / 2.1) * 8); talk(c, lt, "H" + "e" * (1 + n), "unsure" if lt < 1.4 else "tired", sz=104); react(c, 290, 1010, "?", .3 + .1 * math.sin(lt * 2), 1.0) if lt < 1.3 else None
def S_ages(c, lt, k):                    # He's been saying "hello" for ages.  (beard)
    g = ease(cl((lt - .25) / 1.5)); talk(c, lt, "Heeeeeeeee" + "l" * (1 + int(cl(lt / 2) * 2)), "tired", grow=(.25 + .75 * g) if lt > .3 else 0, sz=100)
def S_real(c, lt, k):
    sky(c, (0, "#bfe8c8"), (1, "#f2fbe9")); fly(c, 540, 1230, 1.45, lt); tag(c, "THIS PART'S REAL", 540, 690, 108, lt + .1, "#ffffff", "#2f8f4f")
def S_four(c, lt, k):                    # Flies see the world about four times faster than you.
    for i, (x0, x1, a, b) in enumerate(((-200, 540, "#7cc4ee", "#dff1fb"), (540, W + 200, "#bfe8c8", "#f2fbe9"))): c.save(); c.rectangle(x0, -200, x1 - x0, H + 400); c.clip(); sky(c, (0, a), (1, b)); c.restore()
    c.rectangle(533, -200, 14, H + 400); c.set_source_rgb(1, 1, 1); c.fill(); actor(c, "kid", ME, 270, 1800, .85, [(0, dict(exp="unsure", pose=HIP))], lt, 1); fly(c, 815, 1430, .92, lt, "happy")
    A = Art(c, 7, OLC)                   # film strip: 1 picture for you, 4 for the fly
    for cx, n, t0 in ((270, 1, .3), (815, 4, 1.1)):
        for i in range(n):
            q = back(cl((lt - t0 - .12 * i) / .22))
            if q <= 0: continue
            w_ = 150 if n == 1 else 104; x = cx + (i - (n - 1) / 2) * 114; c.save(); c.translate(x, 900); c.scale(q, q); A.poly([(-w_ / 2, -75), (w_ / 2, -75), (w_ / 2, 75), (-w_ / 2, 75)], OLC, smooth=False); c.rectangle(-w_ / 2 + 10, -48, w_ - 20, 96); c.set_source_rgb(1, 1, 1); c.fill(); ball(c, (-20 + i * 14) if n > 1 else 0, 10 - abs(i - 1.5) * 8 if n > 1 else 0, 17); c.restore()
    outline_text(c, "YOU", 270, 750, 96, "#ffffff", 20); outline_text(c, "FLY x4", 815, 750, 96, "#ffd23f", 20)
def S_swat(c, lt, k):                    # To a fly, you're moving in slow motion.
    c.set_source(lin(0, H, (0, "#ffe9c9"), (1, "#ffcf95"))); c.paint(); jake(c, 330, 1850, 1.15, lt * .4, "angry", L=(42, -55, False), R=(150, 160, False)); a0 = -.55 + .30 * cl(lt / 2.4); px, py = 500, 1040
    def sw(a, al):
        c.push_group(); c.save(); c.translate(px, py); c.rotate(a + .75); A = Art(c, 8, OLC); A.limb([(0, 60), (0, -230)], 16, H_("#3fa7ff")); rrect(c, -80, -420, 80, -225, 24); c.set_source_rgb(*H_("#3fa7ff")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(9); c.stroke(); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(6)
        for i in range(-2, 3): c.move_to(i * 28, -405); c.line_to(i * 28, -240); c.move_to(-66, -322 + i * 30); c.line_to(66, -322 + i * 30)
        c.stroke(); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(al)
    for i in range(3): sw(a0 - .30 + .1 * i, .16)
    sw(a0, 1); fly(c, 850, 1330, .78, lt, "bored"); bubble(c, 725, 1620, "Any day now...", min(1, max(0, lt - .6) / .3), 66, (.4, 0)) if lt > .6 else None
def S_class(c, lt, k):                   # Now it's math class. One hour long.
    klass(c, 2, 0); dk = lt > 1.4; jake(c, 540, 2010, 1.12, lt, "happy" if not dk else "shocked", L=(6, 4, False), R=(6, 4, False)); dsk(c, 540, 1640); tag(c, "1 HOUR", 540, 660, 130, lt - 1.4, "#ffffff", "#e8703a")
def S_ten(c, lt, k):                     # For you... it feels like ten.
    klass(c, 2, 0.4 * lt, True); lit(c, lambda q: jake(q, 540, 2010, 1.12, lt, "tired", L=(6, 4, False), R=(6, 4, False)), (.9, .85, .85)); hx, hy = 540 + 4 * math.sin((lt + 1) * .9) + 4, 2010 - 572 * 1.12; beard(c, hx, hy, 1.0, 1900, .62, lt); c.save(); c.rectangle(0, 1636, W, 500); c.clip(); dsk(c, 540, 1640); c.restore()
    tag(c, "10 HOURS", 540, 660, 140, lt - 1.1, "#ffffff", "#d8232f")
def S_ask(c, lt, k):                     # So... superpower, or nightmare?
    c.save(); c.rectangle(-200, -200, 740, H + 400); c.clip(); sky(c, (0, "#ff8f5a"), (1, "#ffd98a"), y1=1600); cape(c, 270, 1760, .9, lt); jake(c, 270, 1760, .9, lt, "smug", **HIP); c.restore()
    c.save(); c.rectangle(540, -200, 800, H + 400); c.clip(); sky(c, (0, "#2a3058"), (1, "#5a6296"), y1=1600); lit(c, lambda q: actor(q, "kid", ME, 810, 1760, .9, [(0, dict(exp="tired", pose=P0))], lt, 3), (.85, .78, .78)); beard(c, 814 + 4 * math.sin((lt + 3) * .9), 1760 - 572 * .9, .9, 1760, .9, lt); c.restore()
    c.rectangle(533, -200, 14, H + 400); c.set_source_rgb(1, 1, 1); c.fill(); tag(c, "SUPERPOWER", 270, 760, 66, lt - .72, "#1d1b33", "#ffd23f"); tag(c, "NIGHTMARE", 810, 760, 70, lt - 1.85, "#ffffff", "#d8232f")

SHOTS = [(0, S_hook, "push"), (3.05, S_hero, "pull"), (4.63, S_drop, "push"), (6.37, S_again, "pull"), (8.55, S_ball, "pan_l"), (10.10, S_sigh, "push"), (11.72, S_friend, "pull"), (13.41, S_slow, "push"), (15.83, S_ages, "pull"),
         (18.16, S_real, "push"), (19.44, S_four, "hold"), (22.29, S_swat, "push"), (24.73, S_class, "pull"), (27.26, S_ten, "push"), (29.24, S_ask, "hold")]
WORDS = json.load(open(OUT + "/words.json")); CAP = run.caps(WORDS, 7); SKIP = {58}
FX = dict(pop=(3.4, 8.2, 8.95, 10.4, 19.8, 20.55, 22.9, 26.15, 30.0), thud=(13.45, 28.4, 31.1), ding=(5.78, 18.2))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
