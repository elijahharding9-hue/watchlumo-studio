"""House, cast and props for the Christmas loop (wide)."""
import wide as WD
from wide import OY
from xmas import *
import mind as MI, offswitch as OF, quicksand as QS, reactions as RE
from animals import dog as _dog
from quicksand import shoe
from reactions import trail
lit = WD.lit
# ---------- cast ----------
def v_(b, **k): return MI.v_(b, **k)
MOM = v_(MUM, top="#2f9e62"); DAD = v_(guy(14, moutfit="jumper"), top="#b5432f", top2="#f4ead8", hair="#4a3020"); UNC = v_(guy(47, moutfit="jumper"), top="#7b4fd0", top2="#ffd23f", hair="#8a8f99"); COU = v_(K2, top="#3fa7ff"); GR = MI.GRAN
JB = ME
def p(c, who, x, exp="idle", pose=P0, fy=1810, sc=1.0, lt=0, seed=None, legs=None, **kw):
    kind, st, sd = {"J": ("kid", JB, 1), "M": ("mom", MOM, 5), "D": ("man", DAD, 3), "U": ("man", UNC, 7), "C": ("kid", COU, 4), "G": ("mom", GR, 6)}[who]
    sc = sc * (1 if kind == "kid" else .95); ps = dict(pose); ps.update(dict(legs=legs) if legs else {}); actor(c, kind, st, x, fy, sc, [(0, dict(exp=exp, pose=ps, **kw))], lt, sd if seed is None else seed)
HOLD = dict(L=(35, -83, True), R=(35, -83, True)); OUT_ = dict(L=(95, 80, False), R=(95, 80, False)); RU = dict(L=(20, 10, False), R=(128, 150, False)); RF = dict(L=(20, 10, False), R=(95, 100, False)); LF = dict(L=(95, 100, False), R=(20, 10, False)); TALK = dict(L=(42, -55, False), R=(95, 80, False))
# ---------- props ----------
def clock_(c, x, y, s, txt="6:04", blink=False, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC)
    for sg in (-1, 1): A.poly([(sg * 110, 70), (sg * 150, 100), (sg * 90, 100)], H_("#22232b"), smooth=False)
    A.shape(lambda q: rrect(q, -190, -90, 190, 84, 30), H_("#2c2f3e")); rrect(c, -162, -64, 162, 58, 14); c.set_source_rgb(.06, .02, .04); c.fill(); c.select_font_face("DejaVu Sans Mono", 0, 1); c.set_font_size(112); e = c.text_extents(txt); c.move_to(-e[2] / 2 - e[0], 38); c.set_source_rgba(1, .22, .25, .35 if blink and (t * 2 % 1) > .6 else 1); c.show_text(txt); c.restore()
def smoke(c, x, y, t, n=7, s=1.0, a=.55):
    for i in range(n): z = (t * .45 + i / n) % 1; c.new_path(); c.arc(x + 36 * s * math.sin(z * 5 + i * 2), y - 330 * s * z, (20 + 52 * z) * s, 0, 6.3); c.set_source_rgba(.35, .35, .4, a * (1 - z)); c.fill()
def bacon(c, x, y, s, burnt=True, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for w_, col in ((44, OLC), (32, H_("#4a2018" if burnt else "#c9432f")), (9, H_("#7a4a34" if burnt else "#ffd9c4"))):
        c.new_path(); [c.line_to(-110 + j * 11, 12 * math.sin(j * .8)) for j in range(21)]; c.set_line_cap(1); c.set_source_rgb(*col); c.set_line_width(w_); c.stroke()
    c.restore()
def pan(c, x, y, s, t, burnt=True):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.limb([(110, 0), (270, -16)], 24, H_("#22232b")); A.poly([(-130, -24), (130, -24), (106, 36), (-106, 36)], H_("#3a3f4a"), smooth=False); bacon(c, -30, -34, .62, burnt); bacon(c, 20, -48, .62, burnt, .1); c.restore()
    if burnt: smoke(c, x, y - 50 * s, t, 8, 1.1 * s)
def notes(c, x, y, t, n=5):
    for i in range(n):
        z = (t * .5 + i / n) % 1; xx, yy = x + (60 + 70 * (i % 4)) * (.3 + z) + 24 * math.sin(i * 2 + t * 3), y + 40 - 260 * z; al = 1 - z; c.save(); c.translate(xx, yy); c.set_source_rgba(1, .82, .25, al); c.new_path(); c.save(); c.scale(20, 15); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill(); c.set_line_width(7); c.move_to(17, 0); c.line_to(17, -58); c.line_to(40, -44); c.stroke(); c.restore()
def radio(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.limb([(70, -150), (130, -260)], 9, H_("#b9c2d0")); A.shape(lambda q: rrect(q, -150, -160, 150, 0, 26), H_("#e8703a")); A.ell(-70, -78, 54, 54, H_("#3a3f4a")); A.ell(-70, -78, 22, 22, H_("#8a8f99")); A.poly([(10, -130), (124, -130), (124, -84), (10, -84)], H_("#fff3d0"), smooth=False); [A.ell(40 + i * 54, -42, 17, 17, H_("#ffd23f")) for i in (0, 1)]; c.restore()
def box(c, x, y, s, col="#e23b3b", rib="#ffd23f", open_=0, tag_=False):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); A.poly([(-90, -120), (90, -120), (90, 0), (-90, 0)], H_(col), smooth=False); A.poly([(-14, -120), (14, -120), (14, 0), (-14, 0)], H_(rib), smooth=False)
    c.save(); c.translate(0, -120 - 120 * open_); c.rotate(.5 * open_); A.poly([(-102, -32), (102, -32), (102, 0), (-102, 0)], H_(col), smooth=False); A.ell(-28, -50, 30, 19, H_(rib)); A.ell(28, -50, 30, 19, H_(rib)); c.restore()
    if tag_: c.save(); c.translate(70, -96); c.rotate(.3); A.poly([(0, 0), (70, -22), (120, 0), (120, 44), (0, 44)], H_("#fff8e6"), smooth=False); c.restore()
    c.restore()
def lbox(c, x, y, s, open_=0, tag_=True): box(c, x, y, s, "#2b7fd0", "#ffffff", open_, tag_)          # THE little present
def socks(c, x, y, s): sock(c, x - 62 * s, y, s, "#ff8a1f"); sock(c, x + 62 * s, y, s, "#ff8a1f")
def tin(c, x, y, s, full=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.ell(0, -90, 190, 52, H_("#5b2d8c")); A.ell(0, -90, 160, 38, H_("#2a1540")); n = int(round(14 * full)); C_ = ("#e23b3b", "#ffd23f", "#35a36a", "#3fa7ff", "#ff8fc4")
    for i in range(n): xx = -118 + (i % 7) * 39; yy = -92 - (i // 7) * 26 + (i % 2) * 8; A.poly([(xx - 34, yy - 10), (xx - 20, yy), (xx - 34, yy + 10)], H_(C_[i % 5]), smooth=False); A.poly([(xx + 34, yy - 10), (xx + 20, yy), (xx + 34, yy + 10)], H_(C_[i % 5]), smooth=False); A.ell(xx, yy, 23, 17, H_(C_[i % 5]))
    A.shape(lambda q: (q.move_to(-190, -86), q.curve_to(-180, -20, 180, -20, 190, -86), q.line_to(184, 20), q.curve_to(120, 60, -120, 60, -184, 20), q.close_path()), H_("#7b3fc0")); outline_text(c, "CHOCS", 0, 6, 62, "#ffd23f", 12); c.restore()
def turkey(c, x, y, s, a=1):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.ell(0, 10, 250, 44, (1, 1, 1))
    if a > .5: A.ell(0, -80, 170, 92, H_("#c77b3a")); A.limb([(120, -60), (200, -120)], 46, H_("#b5692c")); A.ell(214, -132, 22, 18, (1, 1, 1)); A.limb([(-110, -50), (-180, -90)], 44, H_("#b5692c")); A.ell(-192, -98, 20, 17, (1, 1, 1)); c.set_source_rgba(1, 1, 1, .25); c.save(); c.translate(-40, -120); c.scale(60, 18); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    else: [A.limb([(-60 + i * 60, 0), (-30 + i * 60, -14)], 12, H_("#f4ead8")) for i in range(3)]
    c.restore()
def glass(c, x, y, s, rot=0, full=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC); A.poly([(-38, -120), (38, -120), (30, 0), (-30, 0)], H_("#dff1fb"), smooth=False)
    if full: A.poly([(-35, -84), (35, -84), (30, -4), (-30, -4)], H_("#ff9f4a"), smooth=False, ol=False)
    c.restore()
def plate_(c, x, y, s, rot=0, broken=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    if broken: [A.poly([(dx - 46, dy), (dx + 10, dy - 34), (dx + 48, dy + 6), (dx, dy + 24)], (1, 1, 1), smooth=False) for dx, dy in ((-110, 6), (-20, -16), (70, 10), (140, -6))]
    else: A.ell(0, 0, 96, 92, (1, 1, 1)); A.ell(0, 0, 60, 57, H_("#e9eef5"))
    c.restore()
def candle(c, x, y, s, rot=0, t=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC); A.ell(0, 0, 66, 18, H_("#ffd23f")); A.poly([(-18, -150), (18, -150), (18, -4), (-18, -4)], H_("#e23b3b"), smooth=False); A.ell(0, -184 + 3 * math.sin(t * 14), 15, 28, H_("#ffb43f")); c.restore()
def phone(c, x, y, s, big="DEC 25", small="Friday", rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 11, OLC); A.shape(lambda q: rrect(q, -180, -330, 180, 330, 44), H_("#20222e")); rrect(c, -158, -300, 158, 300, 30); c.set_source(lin(-300, 300, (0, "#2b4190"), (1, "#7aa0f0"))); c.fill(); text(c, small, 0, -150, 46); text(c, big, 0, -40, 84, H_("#ffd23f")); c.restore()
def chess(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); A.poly([(-200, -60), (200, -60), (260, 40), (-260, 40)], H_("#e9d3a4"), smooth=False)
    for i in range(6):
        for j in range(2):
            if (i + j) % 2: a0 = -200 + i * 66.6; c.move_to(a0 - 30 * j, -60 + 50 * j); c.line_to(a0 + 66 - 30 * j + 8 * j, -60 + 50 * j); c.line_to(a0 + 56 - 24 * j + 8 * (j + 1), -10 + 50 * j); c.line_to(a0 - 30 * (j + 1), -10 + 50 * j); c.close_path(); c.set_source_rgb(*H_("#8a5a3a")); c.fill()
    for xx, yy, col in ((-130, -20, "#ffffff"), (-40, -34, "#ffffff"), (60, -14, "#2c2f3a"), (150, -30, "#2c2f3a")): A.ell(xx, yy, 24, 9, H_(col)); A.poly([(xx - 17, yy), (xx + 17, yy), (xx + 8, yy - 50), (xx - 8, yy - 50)], H_(col), smooth=False); A.ell(xx, yy - 60, 16, 16, H_(col))
    c.restore()
def hound(c, x, y, s, t, flip=1, mode="idle"): shadow(c, x, y, 110 * s); c.save(); c.translate(x, y - 3 * math.sin(t * 5)); c.scale(s * flip, s); _dog(c, dict(coat="#c98544", patch="#f7e9d0", collar="#e23b3b", size=1.0), (0, 0), "happy"); c.restore()
# ---------- rooms ----------
def wallf(c, a, b, floor="#8a5a3a", y=1600): c.set_source(lin(840, y, (0, a), (1, b))); c.rectangle(-200, 600, 2400, 1400); c.fill(); c.set_source_rgb(*H_(floor)); c.rectangle(-200, y, 2400, 500); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(-200, y - 22, 2400, 24); c.fill()
def fairy(c, t, y=880):
    for i in range(40): x = -20 + i * 52; yy = y + 40 * math.sin(i * math.pi / 8) ** 2; on = math.sin(t * 5 + i * 2.1) > -.2; c.new_path(); c.arc(x, yy, 12, 0, 6.3); c.set_source_rgb(*H_(("#ffd23f", "#7fd3ff", "#7be08a", "#ff9f4a")[i % 4]) if on else (.45, .22, .25)); c.fill()
def living(c, t, wrapped=True, paper=False, little=True, dark_=False, sofa=True):
    def d(k):
        wallf(k, "#a8434b", "#c9656a"); fairy(k, t); N.win(k, 1560, 1130, 260, 300, "night" if dark_ else "dusk", 1)
        if sofa: P.sofa(k, 1010, 1680, 1.55, "#3a7fb5")
        xtree(k, 300, 1690, 1.72, t)
        if wrapped: box(k, 150, 1800, 1.15, "#35a36a", "#ffffff"); box(k, 480, 1790, 1.3, "#8f6bff", "#ffd23f"); box(k, 340, 1830, .95, "#e23b3b", "#ffd23f")
        if paper: [QS.Art(k, 6, OLC).poly([(x - 60, y), (x - 14, y - 34), (x + 52, y - 12), (x + 30, y + 26)], H_(cc), smooth=True) for x, y, cc in ((130, 1800, "#35a36a"), (330, 1850, "#e23b3b"), (560, 1790, "#8f6bff"), (820, 1860, "#ffd23f"), (1180, 1830, "#35a36a"), (1420, 1870, "#e23b3b"), (1650, 1800, "#8f6bff"), (990, 1800, "#3fa7ff"))]
        if little: lbox(k, 610, 1850, .62)
    lit(c, d, (.62, .46, .48)) if dark_ else d(c)
def kitchen(c, t, burnt=True, pan_=True):
    wallf(c, "#ffe3b0", "#ffd08f", "#c98f5e"); fairy(c, t); P.window(c, 420, 1100, 1.25); P.fridge(c, 1700, 1640, 1.55); P.kitchen_unit(c, 820, 1640, 1.6, "#2bb5a5", width=1180, sink=False, hob=False); A = Art(c, 9, OLC); A.poly([(960, 1330), (1180, 1330), (1180, 1630), (960, 1630)], H_("#3a3f4a"), smooth=False); A.poly([(985, 1400), (1155, 1400), (1155, 1560), (985, 1560)], H_("#ffb54a"), smooth=False)
    if pan_: pan(c, 1070, 1285, .95, t, burnt)
def hall(c, t, door=True):
    wallf(c, "#8fb7d9", "#c3dcee", "#a9774c"); P.stairs(c, 700, 1800, 1.55, steps=9, rail=False)
    if door: P.door(c, 300, 1800, 1.5, "#b5432f")
    P.picture(c, 620, 1080, .85)
def rail(c): P.banister(c, 700, 1800, 1.55, 9)
def gchair(c, x=1290):
    """Grandma's empty chair: there at every dinner, nobody mentions it until day 50."""
    A = Art(c, 10, OLC); [A.poly([(q, 1290), (q + 34, 1290), (q + 34, 1700), (q, 1700)], H_("#8a5a3a"), smooth=False) for q in (x - 120, x + 86)]; [A.poly([(x - 130, y), (x + 130, y), (x + 130, y + 46), (x - 130, y + 46)], H_("#b07a45"), smooth=False) for y in (1270, 1370, 1470)]
def dining(c, t, nice=True, chair=False):
    wallf(c, "#3f7a5c", "#5fa07c"); fairy(c, t); P.window(c, 960, 1080, 1.3)
    if chair: gchair(c)
def tabl(c, food=1, cloth="#d8232f"):
    A = Art(c, 10, OLC); A.poly([(170, 1560), (1750, 1560), (1860, 1660), (60, 1660)], H_(cloth), smooth=False); A.poly([(60, 1660), (1860, 1660), (1860, 2100), (60, 2100)], dark(H_(cloth), .82), smooth=False)
    for x in (360, 660, 1260, 1560): A.ell(x, 1612, 88, 22, (1, 1, 1)); 
    if food: turkey(c, 960, 1590, .95, food); candle(c, 800, 1590, .7); candle(c, 1130, 1590, .7)
def bedr(c, lt, exp, clk="6:04", night=True, day=False, blink=True, x=820, clks=1.25, smoke_=False):
    def d(k):
        k.set_source(lin(800, 1500, (0, "#7f95e6"), (1, "#a5b6f3"))); k.rectangle(-200, 600, 2400, 1000); k.fill(); k.set_source_rgb(*H_("#b98a5e")); k.rectangle(-200, 1560, 2400, 500); k.fill(); k.set_source_rgb(1, 1, 1); k.rectangle(-200, 1538, 2400, 24); k.fill(); N.win(k, 260, 1120, 270, 290, "night" if night else "dusk", 1); A = Art(k, 8, OLC); A.poly([(1560, 960), (1780, 960), (1780, 1240), (1560, 1240)], H_("#ffd23f"), smooth=False); outline_text(k, "DEC", 1670, 1030, 62, "#ffffff", 12); outline_text(k, "26" if day else "25", 1670, 1150, 110, "#e23b3b", 12)
        P.drawers(k, 1440, 1860, 1.5)
    lit(c, d, (.62, .46, .46)) if night else d(c); OF.inbed(c, lt, exp, night, x=x, y=1540, s=1.3); g = cairo.RadialGradient(1440, 1500, 20, 1440, 1500, 340); g.add_color_stop_rgba(0, 1, .2, .25, .35 if night else .12); g.add_color_stop_rgba(1, 1, .2, .25, 0); c.set_source(g); c.paint(); clock_(c, 1440, 1480, clks, clk, blink, lt)
    if smoke_: smoke(c, 1720, 1900, lt, 8, 1.3, .4)
def outside(c, t, night=False, y=1600):
    sky(c, (0, "#0b1440" if night else "#9cc9ee"), (1, "#41569f" if night else "#eef6ff"), y1=y)
    if night: stars(c, .5, 0)
    c.rectangle(-200, y, 2400, 600); c.set_source_rgb(*H_("#b9c9ee" if night else "#f4f8ff")); c.fill()
def snow(c, t, n=60): snowfall(c, t, n, 4, .8, 1)
def split(c, l, r):
    for i, f in enumerate((l, r)): c.save(); c.rectangle(960 * i, 700, 960, 1300); c.clip(); c.translate(-480 + 960 * i, 0); f(c); c.restore()
    c.rectangle(951, 700, 18, 1300); c.set_source_rgb(1, 1, 1); c.fill()
def glow(c, x, y, r, col=(1, .8, .45), a=.4): g = cairo.RadialGradient(x, y, 20, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()
def grey(c, a=.35): c.rectangle(-200, 600, 2400, 1500); c.set_source_rgba(.35, .40, .55, a); c.fill()
OVL = []                                # big cards are drawn after the camera move, so a zoom never crops them
def tg(c, s, k, y=950, size=96, col="#1d1b33", bgc="#ffd23f", x=960): OVL.append((s, x, max(y, 950), size, k, col, bgc))
