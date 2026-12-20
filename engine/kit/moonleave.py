"""The Moon Is Leaving Us (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
from quicksand import jungle
import run
OUT = "/home/claude/moonleave"; END = 30.9
def mface(c, x, y, r, lt, mood="smug", case=True, legs=True, flip=1):
    """Moon with a face, little legs and a suitcase, walking off to the right."""
    c.save(); c.translate(x, y); c.scale(flip * r / 200, r / 200); A = Art(c, 9, OLC); w = math.sin(lt * 7)
    if legs:
        for sg in (-1, 1): A.limb([(sg * 46, 180), (sg * 46 + 26 * w * sg, 250), (sg * 46 + 44 * w * sg, 305)], 20, H_("#e8d9a0")); A.ell(sg * 46 + 44 * w * sg + 14, 310, 38, 19, H_("#e23b3b"))
    c.save(); moon(c, 0, 0, 200, 1, .8); c.restore(); bl = (lt % 2.4) < .1
    for sg in (-1, 1):
        ex = 40 + sg * 56
        if mood == "sad": c.set_source_rgb(*OLC); c.set_line_width(10); c.set_line_cap(1); c.move_to(ex - 26, -66 + 12 * sg * -1 + (12 if sg < 0 else -12) * -1); c.line_to(ex + 26, -66 - 8); c.stroke()
        if bl: c.set_source_rgb(*OLC); c.set_line_width(9); c.move_to(ex - 20, -14); c.line_to(ex + 20, -14); c.stroke()
        else: A.ell(ex, -14, 25, 31, (1, 1, 1)); A.ell(ex + 9, -10, 12, 15, OLC, ol=False)
    c.set_source_rgb(*OLC); c.set_line_width(11); c.set_line_cap(1); c.new_path()
    c.arc(44, 46, 34, .3, math.pi - .5) if mood != "sad" else c.arc(44, 92, 30, math.pi + .4, -.4); c.stroke()
    if case: b = 8 * w; A.limb([(170, 90), (232, 150 + b)], 20, H_("#e8d9a0")); c.new_path(); c.arc(242, 176 + b, 26, math.pi, 0); c.set_source_rgb(*OLC); c.set_line_width(11); c.stroke(); A.poly([(172, 178 + b), (322, 178 + b), (322, 282 + b), (172, 282 + b)], H_("#b5622e"), smooth=False); A.limb([(172, 226 + b), (322, 226 + b)], 6, H_("#ffd23f"))
    c.restore()
def hill(c, t, y=1580):
    sky(c, (0, "#060a24"), (.6, "#14235c"), (1, "#3a57a8"), y1=y); stars(c, .6, 0); c.move_to(-100, y + 40); c.curve_to(250, y - 50, 700, y - 60, W + 100, y + 60); c.line_to(W + 100, 2100); c.line_to(-100, 2100); c.close_path(); c.set_source(lin(y, H, (0, "#2c4a6e"), (1, "#172c4c"))); c.fill()
def person_(c, x, y, lt, exp, pose=P0, sc=1.0): njake(c, x, y, sc, lt, exp, mul=(.9, .82, .8), **pose)
def S_hook(c, lt, k): hill(c, lt); mface(c, 640 + 22 * lt, 1010, 160, lt, "smug"); person_(c, 280, 1800, lt, "sad", dict(L=(20, 10, False), R=(128, 150, False)))
def title(c): outline_text(c, "THE MOON IS", 540, 575, 122, "#ffffff", 26); outline_text(c, "LEAVING YOU", 540, 715, 138, "#ffd23f", 28)
def S_now(c, lt, k): hill(c, lt); mface(c, 560 + 60 * lt, 1090, 230, lt, "smug"); tag(c, "RIGHT NOW", 540, 690, 140, lt, "#ffffff", "#d8232f")
def S_bye(c, lt, k):                     # And it didn't even say goodbye.
    hill(c, lt); mface(c, 720 + 130 * lt, 960 - 40 * lt, 125, lt, "smug"); person_(c, 330, 1800, lt, "sad", dict(L=(20, 10, False), R=(140 + 14 * math.sin(lt * 8), 160, False)), 1.1); bubble(c, 400, 860, "Bye...?", min(1, max(0, lt - .5) / .3), 100, (-.3, 1)) if lt > .5 else None
def S_inch(c, lt, k):                    # about an inch and a half further away every year
    space(c, .6); earth(c, 190, 1180, 235, lt, 12, False, "happy"); q = ease(cl((lt - .4) / 1.6)); x = 700 + 110 * q; ghost(c, 700, 1180, 100, 1, lt * .1); mface(c, x, 1180, 100, lt, "smug", False); A = Art(c, 8, OLC); A.poly([(440, 1440), (1010, 1440), (1010, 1530), (440, 1530)], H_("#ffd23f"), smooth=False)
    for i in range(18): c.rectangle(460 + i * 31, 1440, 5, 46 if i % 4 == 0 else 26); c.set_source_rgb(*OLC); c.fill()
    arrow(c, 700, 1370, 700 + 150 * q + 1, 1370, 1, 20); tag(c, "1.5 INCHES", 540, 690, 138, lt - 1.0, "#1d1b33", "#ffd23f"); tag(c, "EVERY YEAR", 540, 860, 88, lt - 2.1, "#ffffff", "#1f3a8a")
def S_nail(c, lt, k):                    # about as fast as your fingernails grow
    sky(c, (0, "#ffd9a0"), (1, "#ffb98a")); A = Art(c, 15, OLC); g = 110 * ease(cl((lt - .2) / 1.5)); sk = ME["skin"]
    A.ell(600, 1830, 420, 260, sk)
    for i, (x, y, w_) in enumerate(((300, 1330, 130), (480, 1200, 136), (665, 1180, 138), (850, 1270, 130))): 
        A.limb([(x + (560 - x) * .25, 1830), (x, y)], w_, sk); A.shape(lambda q: (q.move_to(x - 42, y + 34), q.curve_to(x - 46, y - 40 - g * .4, x - 40, y - 62 - g, x, y - 66 - g), q.curve_to(x + 40, y - 62 - g, x + 46, y - 40 - g * .4, x + 42, y + 34), q.curve_to(x + 20, y + 52, x - 20, y + 52, x - 42, y + 34)), H_("#ffd3cf")); c.set_source_rgba(1, 1, 1, .8); c.save(); c.translate(x - 12, y - 10 - g * .3); c.scale(10, 34); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    A.ell(580, 1800, 330, 190, sk, ol=False); tag(c, "SAME SPEED", 540, 690, 126, lt - .8, "#1d1b33", "#ffd23f")
def naut(c, x, y, s, lt, arm=1):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); wh = (1, 1, 1); g = H_("#c9d2e0")
    A.poly([(-105, -430), (105, -430), (105, -210), (-105, -210)], g, smooth=True)
    for sg in (-1, 1): A.limb([(sg * 46, -190), (sg * 52, -40)], 70, wh); A.ell(sg * 58, -20, 56, 30, g)
    A.ell(0, -290, 108, 130, wh); A.limb([(-84, -360), (-160, -280), (-130, -210)], 56, wh); A.limb([(84, -360), (180, -330), (268, -250)], 56, wh); A.ell(272, -246, 34, 32, g); A.poly([(-46, -320), (46, -320), (46, -250), (-46, -250)], g, smooth=False)
    for i, cc in enumerate(("#e23b3b", "#3fa7ff", "#ffd23f")): A.ell(-26 + i * 26, -286, 8, 8, H_(cc), ol=False)
    A.ell(0, -520, 138, 130, wh); A.ell(8, -516, 102, 92, H_("#f0a93a")); c.set_source_rgba(1, 1, 1, .6); c.save(); c.translate(-30, -556); c.rotate(-.6); c.scale(40, 14); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill(); c.restore()
def mground(c, y=1560):
    c.move_to(-100, y + 20); c.curve_to(300, y - 40, 760, y - 30, W + 100, y + 30); c.line_to(W + 100, 2100); c.line_to(-100, 2100); c.close_path(); c.set_source(lin(y, H, (0, "#efe3b8"), (1, "#c9ba85"))); c.fill(); c.set_source_rgba(.6, .54, .36, .5)
    for x, yy, r in ((140, 1700, 70), (620, 1850, 90), (930, 1680, 56), (380, 1640, 34)): c.save(); c.translate(x, yy); c.scale(r, r * .34); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
def mirror_(c, x, y, s, lt, beam=False):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); A.limb([(-60, 0), (-30, -60)], 14, H_("#8a8f99")); A.limb([(70, 0), (40, -60)], 14, H_("#8a8f99")); c.rotate(-.28); A.poly([(-120, -220), (120, -220), (120, -50), (-120, -50)], H_("#8a8f99"), smooth=False)
    for i in range(5):
        for j in range(3): q = .5 + .5 * math.sin(lt * 4 + i + j * 2); A.ell(-88 + i * 44, -192 + j * 56, 17, 17, (.62 + .38 * q, .85 + .15 * q, 1), ol=True)
    c.restore()
def S_mirror(c, lt, k):                  # We know because astronauts left mirrors up there.
    space(c, .8); earth(c, 820, 860, 120, lt, 12, False); mground(c); naut(c, 320, 1760, 1.0, lt); mirror_(c, 760, 1740, 1.45, lt); sparkles(c, 760, 1560, lt, 7, 220, 1.2, 3) if lt > 1.2 else None; tag(c, "MIRRORS", 540, 660, 140, lt - 1.3, "#1d1b33", "#ffd23f")
def beam(c, x0, y0, x1, y1, q0, q1, col=(.3, 1, .45)):
    a, b = (x0 + (x1 - x0) * q0, y0 + (y1 - y0) * q0), (x0 + (x1 - x0) * q1, y0 + (y1 - y0) * q1); c.set_line_cap(1)
    for w_, al in ((44, .18), (24, .4), (10, 1)): c.move_to(*a); c.line_to(*b); c.set_source_rgba(*(col if w_ > 10 else (.85, 1, .88)), al); c.set_line_width(w_); c.stroke()
def obs(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.poly([(-170, -150), (170, -150), (170, 60), (-170, 60)], H_("#e9eef5"), smooth=False); A.shape(lambda q: (q.move_to(-190, -140), q.curve_to(-190, -400, 190, -400, 190, -140), q.close_path()), H_("#b8c4d6")); c.save(); c.rotate(.42); A.poly([(-34, -400), (34, -400), (40, -230), (-40, -230)], H_("#5c6782"), smooth=False); c.restore(); A.poly([(-36, -60), (36, -60), (36, 60), (-36, 60)], H_("#5c6782"), smooth=False); c.restore()
def S_laser(c, lt, k):                   # Scientists still fire lasers at them today,
    hill(c, lt, 1600); moon(c, 850, 830, 130); q = cl((lt - .75) / .3); 
    if q > 0: beam(c, 475, 1330, 850, 830, 0, q)
    obs(c, 330, 1680, 1.05); njake(c, 860, 1800, .8, lt, "happy", mul=(.9, .82, .8), **UP) if False else None; SC_ = dress_as(guy(62), "scientist", "man"); lit(c, lambda g: A_(g, "man", SC_, 830, 1820, .85, lt, "happy", UP if lt > .8 else P0, 3), (.92, .86, .84)); tag(c, "LASERS", 540, 660, 150, lt - 1.1, "#ffffff", "#2f8f4f")
def S_time(c, lt, k):                    # and time how long the light takes to come back
    space(c, .6); earth(c, 250, 1480, 250, lt, 12, False); moon(c, 850, 900, 120); p = (max(0, lt - .1) / 1.5); x0, y0, x1, y1 = 420, 1310, 790, 985
    if p < .5: beam(c, x0, y0, x1, y1, max(0, p * 2 - .35), min(1, p * 2))
    elif p < 1: beam(c, x1, y1, x0, y0, max(0, p * 2 - 1.35), min(1, p * 2 - 1))
    v = 2.5 * min(1, p); tag(c, f"{v:.1f} SECONDS", 540, 690, 128, 1, "#1d1b33", "#ffd23f")
def cake(c, x, y, s, n, t):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC); A.ell(0, 4, 190, 34, (1, 1, 1)); A.poly([(-140, -120), (140, -120), (140, 0), (-140, 0)], H_("#ff8fc4"), smooth=False); A.shape(lambda k: (k.move_to(-146, -124), k.line_to(146, -124), k.line_to(146, -84), k.curve_to(110, -50, 90, -100, 60, -70), k.curve_to(30, -40, 0, -100, -30, -70), k.curve_to(-60, -40, -100, -100, -146, -70), k.close_path()), (1, 1, 1))
    for i in range(n): xx = (i - (n - 1) / 2) * 46; A.poly([(xx - 8, -190), (xx + 8, -190), (xx + 8, -124), (xx - 8, -124)], H_(("#3fa7ff", "#ffd23f", "#35a36a")[i % 3]), smooth=False); A.ell(xx, -212 + 2 * math.sin(t * 14 + i), 10, 17, H_("#ffb43f"))
    c.restore()
def S_bday(c, lt, k):                    # Every birthday, it's a little further away.
    hill(c, lt, 1500); n = 1 + min(4, int(lt / .46)); r = 150 - 22 * (n - 1); moon(c, 700 + 34 * n, 900 - 18 * n, r); person_(c, 330, 1750, lt, "happy" if n < 4 else "unsure", HIP, 1.0); A = Art(c, 8, OLC); A.poly([(330 - 62, 1130), (330 + 70, 1130), (342, 985)], H_("#ff5a9f"), smooth=False); A.ell(342, 980, 18, 18, H_("#ffd23f")); A.poly([(540, 1640), (1010, 1640), (1030, 1690), (520, 1690)], H_("#d9a066"), smooth=False); [A.limb([(x, 1690), (x, 1900)], 28, H_("#b07a45")) for x in (570, 980)]; cake(c, 775, 1640, 1.15, n, lt)
def S_small(c, lt, k):                   # one day, it'll look too small to cover the sun
    q = ease(cl((lt - .9) / 1.6)); sky(c, (0, "#0b1030"), (1, "#4a3a6a"), y1=1600); stars(c, .4 * (1 - q), 0); g = cairo.RadialGradient(540, 1080, 150, 540, 1080, 620); g.add_color_stop_rgba(0, 1, .85, .4, .75); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.paint(); A = Art(c, 9, OLC); A.ell(540, 1080, 262, 262, H_("#ffcf3f")); A.ell(540, 1080, 268 - 78 * q, 268 - 78 * q, H_("#2a2f4e")); r = 268 - 78 * q
    for dx, dy, z in ((-.45, -.4, .2), (.42, -.52, .13), (.58, .3, .17), (-.5, .52, .13)): A.ell(540 + dx * r, 1080 + dy * r, z * r, z * r, H_("#222742"), ol=False)
    tag(c, "TOO SMALL", 540, 690, 140, lt - 1.35, "#ffffff", "#d8232f"); 
def S_nomore(c, lt, k):                  # No more total eclipses. Ever.
    S_small(c, 2.6, 0) if False else None; sky(c, (0, "#3a5aa8"), (1, "#f0c48a"), y1=1600); g = cairo.RadialGradient(540, 960, 100, 540, 960, 560); g.add_color_stop_rgba(0, 1, .9, .5, .8); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.paint(); A = Art(c, 8, OLC); A.ell(540, 1000, 170, 170, H_("#ffcf3f")); A.ell(540, 1000, 124, 124, H_("#2a2f4e")); c.rectangle(-200, 1600, W + 400, 600); c.set_source_rgb(*H_("#4c7a52")); c.fill()
    for x, st, sd in ((200, K1, 3), (540, ME, 1), (880, K3, 7)): A_(c, "kid", st, x, 1870, .92, lt, "sad", P0, sd)
    tag(c, "NO MORE ECLIPSES" if lt < 1.4 else "EVER", 540, 690, 92 if lt < 1.4 else 160, lt - .15 if lt < 1.4 else lt - 1.4, "#ffffff", "#d8232f")
def S_panic(c, lt, k):                   # Don't panic. That's hundreds of millions of years away.
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1560); sun(c, 180, 900, 95); P.tree(c, 950, 1580, 1.4); c.rectangle(-200, 1560, W + 400, 600); c.set_source(lin(1560, H, (0, "#8acb6a"), (1, "#63a44b"))); c.fill(); jake(c, 500, 1800, 1.1, lt, "happy", **HIP); shades(c, "kid", 500 + 4 * math.sin((lt + 1) * .9), 1800, 1.1)
    if lt < .95: tag(c, "DON'T PANIC", 540, 690, 130, lt, "#ffffff", "#2f8f4f")
    else: tag(c, "100s OF MILLIONS", 540, 660, 104, lt - .95, "#1d1b33", "#ffd23f"); tag(c, "OF YEARS AWAY", 540, 815, 92, lt - 1.5, "#1d1b33", "#ffd23f")
def S_text(c, lt, k):                    # if you could text the moon one thing, what would you say?
    hill(c, lt, 1700); A = Art(c, 14, OLC); rrect(c, 190, 820, 890, 1960, 80); c.set_source_rgb(*H_("#20222e")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(12); c.stroke(); rrect(c, 222, 856, 858, 2000, 56); c.set_source_rgb(*H_("#eef3ff")); c.fill(); rrect(c, 222, 856, 858, 1000, 56); c.set_source_rgb(1, 1, 1); c.fill(); moon(c, 320, 930, 44, 1, 0); text(c, "The Moon", 530, 952, 60, OLC)
    def msg(s, y, t0, me, col, tc):
        q = cl((lt - t0) / .2)
        if q <= 0: return
        c.select_font_face("Poppins", 0, 1); c.set_font_size(58); w = c.text_extents(s)[2] + 70; x0 = 830 - w if me else 250; c.save(); c.translate(x0 + w / 2, y); c.scale(back(q), back(q)); rrect(c, -w / 2, -56, w / 2, 56, 50); c.set_source_rgb(*H_(col)); c.fill(); text(c, s, 0, 20, 58, H_(tc)); c.restore()
    msg("you're leaving??", 1110, .25, True, "#3fa7ff", "#ffffff"); msg("seen 4:21 PM", 1235, .8, True, "#eef3ff", "#8a93a8")
    if lt > 1.3: rrect(c, 250, 1320, 440, 1430, 52); c.set_source_rgb(1, 1, 1); c.fill(); [(c.arc(300 + i * 45, 1375 - 10 * max(0, math.sin(lt * 8 - i)), 13, 0, 6.3), c.set_source_rgb(*H_("#8a93a8")), c.fill()) for i in range(3)]
    outline_text(c, "TEXT THE MOON", 540, 610, 118, "#ffffff", 24); outline_text(c, "1 THING", 540, 745, 138, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (1.39, S_now, "pull"), (2.19, S_bye, "push"), (4.43, S_inch, "hold"), (7.43, S_nail, "push"), (9.48, S_mirror, "pull"), (11.97, S_laser, "push"), (14.46, S_time, "hold"), (16.56, S_bday, "push"), (19.08, S_small, "push"), (22.08, S_nomore, "pull"), (24.11, S_panic, "push"), (27.14, S_text, "pull")]
WORDS = json.load(open(OUT + "/words.json")); CAP = run.caps(WORDS, 5); SKIP = {5, 80, 81}
FX = dict(pop=(2.75, 5.5, 6.6, 8.3, 10.85, 13.1, 17.05, 17.5, 17.95, 18.4, 20.5, 25.1, 25.65, 27.4, 28.0, 28.5), thud=(1.45, 23.5), ding=(12.75, 16.0))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
